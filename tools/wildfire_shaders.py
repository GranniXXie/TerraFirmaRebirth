"""Build private Iris archives from a local copy of the Wildfire overrides.

python tools/wildfire_shaders.py PATH_TO_SHADERPACKS EMPTY_OUTPUT_DIRECTORY
The upstream GLSL, textures and notices are supplied by the user. This
repository contains reproducible material, Colorwheel and preset changes.
"""
from __future__ import annotations

import argparse
from hashlib import sha256
import json
from pathlib import Path
import re
import zipfile

if __package__:
    from .colorwheel_passes import install as adapt_kinetics
else:
    from colorwheel_passes import install as adapt_kinetics

HERE = Path(__file__).resolve().parent
LITE = "TFCR-Wildfire-MakeUp-9.3e.zip"
UNBOUND = "TFCR-Wildfire-Unbound-5.2.2-EP1.3.2.zip"
SOURCES = {
    LITE: ("[低配用]MakeUp-UltraFast-9.3e",
           "6687351ec789e95d0329629f6ac4184a616e9d6dcd539b76952e396460176ff3", 10008),
    UNBOUND: ("[好用！]ComplementaryUnbound_r5.2.2 + EuphoriaPatches_1.3.2",
              "f6a22a91079d3a2fb870f7aaf1fc07e30f1083624e938600df4d7b741891c3c6", 32000),
}


def read_tree(root: Path, expected: str) -> dict[str, bytes]:
    files = {}
    manifest = sha256()
    paths = (p for p in root.rglob("*") if p.is_file())
    for f in sorted(paths, key=lambda p: tuple(v.casefold() for v in p.relative_to(root).parts)):
        if not f.resolve().is_relative_to(root.resolve()) or f.is_symlink():
            raise ValueError("Unexpected link in source")
        name = f.relative_to(root).as_posix()
        content = f.read_bytes()
        files[name] = content
        manifest.update(f"{sha256(content).hexdigest()}  {name}\n".encode())
    if manifest.hexdigest() != expected:
        raise ValueError(f"Wrong or modified Wildfire source: {root.name}")
    return files


def selectors(text: str, name: str, groups: dict[str, list[str]]) -> str:
    """Resolve legacy property names against the block states in TFC 4.2.16."""
    # The source is pinned. Only mend the continuations reported by Iris,
    # without joining separate groups or touching conditional directives.
    lines = text.split("\n")
    breaks = {46: "tfc:plant/beachgrass"} if name == LITE else {
        175: "tfc:crop/jute:half=lower", 458: "evilcraft:undead_leaves",
        494: "vinery:jungle_grape_bush_red", 526: "tfc:crop/jute:half=upper",
        1317: "burnt:burnt_book_shelf", 1748: "geode_plus:budding_blackstone_gold_nugget"
    }
    for i, tail in breaks.items():
        if not lines[i].rstrip().endswith(tail):
            raise ValueError(f"Unexpected continuation at {i + 1}")
        lines[i] = lines[i].rstrip() + " \\"
    text = "\n".join(line.rstrip() for line in lines)
    text = text.replace("betterendforge::", "betterendforge:")
    text = text.replace("block:tfc:wood/", "tfc:wood/")
    # Rice panicles are their own upper block, with age but no half state.
    text = text.replace("farmersdelight:rice_panicles:half=upper", "farmersdelight:rice_panicles")
    text = text.replace("tfc:gril:lit=true", "tfc:grill:lit=true")
    text = text.replace("tfc:gril=false", "tfc:grill:lit=false")
    for key in ("firepit", "pot"):
        text = text.replace("tfc:" + key + ":fire=false", "tfc:" + key + ":lit=false")
    two_part = {x.split(":part=")[0]: x for x in groups["low"] if ":part=" in x}

    def half(match: re.Match) -> str:
        block, half_name = match.group(1), match.group(2).lower()
        if block in {"tfc:plant/laminaria", "tfc:plant/sword_fern"}:
            return block if half_name == "lower" else ""
        value = half_name
        if block.startswith(("tfc:crop/", "tfc:wild_crop/")):
            value = "bottom" if half_name == "lower" else "top"
        new = block + ":part=" + value
        if block in two_part and new in text.split():
            return ""
        return new

    return re.sub(r"(?<!\S)(tfc:(?:plant|crop|wild_crop)/[a-z0-9_]+):half=(upper|lower)(?=\s|$)",
                  half, text, flags=re.I)


def materials(name: str, original: bytes) -> bytes:
    groups = json.loads((HERE / "shader_materials.json").read_text("utf-8"))
    text = original.decode("utf-8").replace("\r\n", "\n")
    text = selectors(text, name, groups)
    if name == LITE:
        # Limit edits to the modern material table. Two legacy selectors
        # incorrectly had both "block:" and the TFC namespace.
        first, sep, last = text.partition("#else")
        if not sep:
            raise ValueError("Missing version guard")
        first = first.replace("block:tfc:wood/", "tfc:wood/")
        # The 1.21.1 IE block separates height from age. Its top may
        # use any age in a saved world, so match the whole upper half.
        first, count = re.subn(r"immersiveengineering:hemp:growth=bottom([0-3])(?=\s)",
                               lambda m: "immersiveengineering:hemp:half=lower:age=" + m[1], first)
        if count != 4:
            raise ValueError("Unrecognized Wildfire hemp mapping")
        for slot, selector in ((10175, "half=lower:age=4"), (10176, "half=upper")):
            first = re.sub(rf"(?m)^([ \t]*block\.{slot}[ \t]*=[ \t]*)",
                           lambda m: m[1] + "immersiveengineering:hemp:" + selector + " ", first, count=1)
        halves = {t.partition(":part=")[0] for t in groups["low"] if ":part=" in t}
        first = re.sub(r"(?<!\S)(?:tfc|afc|firmalife|beneath):[a-z0-9_/.-]+(?=\s)",
                       lambda m: "" if m[0] in halves else m[0], first)
        tokens = set(first.replace("\\\n", " ").split())
        for slot, kinds in {
            10031: ("grass", "sea", "flower", "sapling", "lily", "shrub"),
            10059: ("crop",), 10175: ("low",), 10176: ("high",),
            10018: ("leaves",), 10032: ("reed", "vine"), 10079: ("ice",)
        }.items():
            add = sorted({x for k in kinds for x in groups[k]} - tokens)
            if not add:
                continue
            if not all(re.fullmatch(r"[a-z0-9_]+:[a-z0-9_./-]+(?::part=[a-z]+)?", x) for x in add):
                raise ValueError(f"Invalid selector in {kinds}")
            first, n = re.subn(rf"(?m)^([ \t]*block\.{slot}[ \t]*=[ \t]*)",
                               lambda m: m[1] + " ".join(add) + " ", first, count=1)
            if n != 1:
                raise ValueError(f"Missing material {slot}")
            tokens.update(add)
        text = first + sep + last
    slot = SOURCES[name][2]
    row = re.search(rf"(?m)^[ \t]*block\.{slot}[ \t]*=(.*)$", text.replace("\\\n", " "))
    if not row or not set(groups["water"]).issubset(row[1].split()):
        raise ValueError(f"Missing river, spring or salt water in {name}")
    return text.encode("utf-8")


def build(source: Path, output: Path) -> None:
    if output.exists() and any(output.iterdir()):
        raise FileExistsError("Choose an empty output directory")
    output.mkdir(parents=True, exist_ok=True)
    archives = {}
    for name, (folder, digest, _) in SOURCES.items():
        files = read_tree(source / folder, digest)
        path = "shaders/block.properties"
        files[path] = materials(name, files[path])
        adapt_kinetics(files, name == UNBOUND)
        preset = (HERE / "presets" / (name + ".txt")).read_bytes().replace(b"\r\n", b"\n")
        archives[name] = files, preset
    for name, (files, preset) in archives.items():
        dest = output / name
        with zipfile.ZipFile(dest, "x") as z:
            for key, data in sorted(files.items()):
                info = zipfile.ZipInfo(key, (2026, 12, 26, 0, 0, 0))
                info.create_system = 3
                info.external_attr = 0o100644 << 16
                # Stored entries also reproduce across different zlib releases.
                z.writestr(info, data)
        with dest.with_name(name + ".txt").open("xb") as f:
            f.write(preset)
        print(sha256(dest.read_bytes()).hexdigest(), name)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    build(args.source, args.output)
