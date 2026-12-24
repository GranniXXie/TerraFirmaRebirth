"""Add TFCR material IDs to user-supplied 1.21.1 shaders, in a separate output folder.

    python tools/shader_patch.py path/to/shaderpacks path/to/output
Distribute the patch and ID list separately from the original shader packs.
"""
from __future__ import annotations

import argparse
import copy
import hashlib
import io
import json
from pathlib import Path
import re
import zipfile

DATA = Path(__file__).with_name("shader_materials.json")
SIGN = "# TFCR 1.1.0 - registered materials v1"
BSL = "TFCR-BSL_v10.1.3 + Clrwl_1.0.5.zip"
BLISS = "TFCR-Bliss (Chocapic13' Shaders edit).zip"
PHOTON = "TFCR-photon-voxy-support.zip"

# Hash only the original block map so re-zipping or changing a personal preset is harmless.
MAPPINGS = {
    BSL: ("9903571c3c2f75200cccda1f4ffcd862c9a800d91b8d37e62ff7d1ae7b075586", {
        20000: "water", 10000: "grass sea", 10100: "flower", 10200: "low",
        10300: "high", 10400: "crop", 10500: "leaves", 10600: "vine",
        10700: "reed shrub", 10800: "lily", 10900: "sapling", 15039: "torch", 20270: "ice",
    }),
    BLISS: ("eaa69ca0036e07460cb82bee7f5c68f559614af291bd36ae7133bd9933c76000", {
        8: "water", 12: "grass", 13: "low", 14: "high", 15: "sapling", 16: "vine",
        54: "crop flower reed sea shrub lily", 56: "leaves", 247: "torch", 319: "ice",
    }),
    PHOTON: ("c652b96e88aea3aa5bf145195d604f632d5a38a8284e5730f46c3bba7bdf6123", {
        10001: "water", 10002: "grass crop flower sapling sea", 10003: "low",
        10004: "high", 10005: "leaves", 10008: "ice", 10014: "vine reed shrub",
        10036: "torch",
    }),
}


def add_ids(name: str, original: bytes, groups: dict[str, list[str]]) -> tuple[bytes, int]:
    expected, mapping = MAPPINGS[name]
    text = original.decode("utf-8")
    if SIGN in text.splitlines():
        return original, 0
    if hashlib.sha256(original).hexdigest() != expected:
        raise ValueError(f"{name} block.properties changed. Review upstream material IDs.")
    newline = "\r\n" if "\r\n" in text else "\n"
    ids = set(re.findall(r"(?<![\w/])(?:afc|tfc|firmalife|untamedwilds|beneath):[\w/.-]+(?::part=\w+)?", text))
    added = 0
    for number, names in mapping.items():
        tokens = sorted({t for group in names.split() for t in groups[group]} - ids)
        if not tokens:
            continue
        if not all(re.fullmatch(r"[a-z0-9_]+:[a-z0-9_./-]+(?::part=[a-z]+)?", t) for t in tokens):
            raise ValueError(f"Invalid material in {names}")
        prefix = re.compile(rf"(?m)^([ \t]*block\.{number}[ \t]*=[ \t]*)")
        # Only the first declaration belongs to the 1.13+ branch in BSL.
        text, count = prefix.subn(lambda x: x[1] + " ".join(tokens) + " ", text, count=1)
        if count != 1:
            raise ValueError(f"Missing material {number} in {name}")
        ids.update(tokens)
        added += len(tokens)
    return (text.rstrip("\r\n") + newline + SIGN + newline).encode("utf-8"), added


def patch(source: Path, output: Path) -> None:
    if output.resolve() == source.resolve():
        raise ValueError("Choose a separate destination.")
    groups = json.loads(DATA.read_text(encoding="utf-8"))
    output.mkdir(parents=True, exist_ok=True)
    found = 0
    for name in MAPPINGS:
        src = source / name
        if not src.is_file():
            continue
        found += 1
        dest = output / name
        if dest.exists():
            raise FileExistsError(dest)
        buf = io.BytesIO()
        with zipfile.ZipFile(src) as original:
            maps = [n for n in original.namelist() if n == "shaders/block.properties" or n.endswith("/shaders/block.properties")]
            if len(maps) != 1:
                raise ValueError(f"Expected one shader block map in {name}")
            member = maps[0]
            result, added = add_ids(name, original.read(member), groups)
            if not added:
                print(f"{name} already patched")
                continue
            with zipfile.ZipFile(buf, "w") as out:
                out.comment = original.comment
                for info in original.infolist():
                    payload = result if info.filename == member else original.read(info)
                    out.writestr(copy.copy(info), payload)
            with zipfile.ZipFile(buf) as check:
                if check.testzip() or check.namelist() != original.namelist():
                    raise ValueError(f"Archive failed verification for {name}")
                for info in original.infolist():
                    if info.filename != member and check.read(info.filename) != original.read(info):
                        raise ValueError(f"Unexpected change to {info.filename}")
                if add_ids(name, check.read(member), groups) != (result, 0):
                    raise ValueError("Repeat application would change the archive.")
        with dest.open("xb") as handle:
            handle.write(buf.getvalue())
        print(f"{name} added {added} material selectors")
    if not found:
        raise FileNotFoundError("None of the supported local shader archives are present.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    patch(args.source, args.output)
