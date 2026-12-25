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


def add_preset(target: Path) -> None:
    if target.name == BSL:
        settings = Path(__file__).resolve().parent / "presets" / (target.name + ".txt")
        profile = target.with_name(target.name + ".txt")
        if not profile.exists():
            with profile.open("xb") as output_settings:
                output_settings.write(settings.read_bytes())


def bsl_uniforms(original: bytes) -> bytes:
    # BSL guards the shader expression behind MC_VERSION >= 12109, but
    # the Voxy declaration asks Iris 1.21.1 for this uniform unconditionally.
    digest = hashlib.sha256(original).hexdigest()
    if digest == "b3f4ce22d20570b22e95e05c46e192f69a63c8bbf11d09b9472e04f08dcd4b58":
        return original
    if digest != "6ddfc15933c10a91c025343afd9d179fc293f7d93d58c6370aa827c9819507a6":
        raise ValueError("Review upstream BSL Voxy declarations before patching.")
    return re.sub(rb'(?m)^[ \t]*"endFlashIntensity",\r?\n', b"", original)


def bsl_oit(original: bytes) -> bytes:
    # Colorwheel 1.3.3 falls back to RGBA8 on the invalid RGBA86 enum.
    # Name that format explicitly. Do not change the final BSL light target.
    digest = hashlib.sha256(original).hexdigest()
    if digest == "78b54262f91f221771d39bfc6f6232c12fbe5864bb5b2bc6660759ca113148f9":
        return original
    if digest != "3692258ba21087b87a50dcfac9e1dcf56e41817cfeccb3612f71ecb8b194154c":
        raise ValueError("Review upstream BSL OIT declarations before patching.")
    return original.replace(b"RGBA86", b"RGBA8")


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
            changed = {member: result} if added else {}
            if name == BSL:
                uniforms = "shaders/program/voxy.json"
                raw = original.read(uniforms)
                cleaned = bsl_uniforms(raw)
                if cleaned != raw:
                    changed[uniforms] = cleaned
                oit = "shaders/colorwheel.properties"
                raw = original.read(oit)
                cleaned = bsl_oit(raw)
                if cleaned != raw:
                    changed[oit] = cleaned
            if not changed:
                add_preset(dest)
                print(f"{name} already patched. Keep the input archive.")
                continue
            with zipfile.ZipFile(buf, "w") as out:
                out.comment = original.comment
                for info in original.infolist():
                    payload = changed[info.filename] if info.filename in changed else original.read(info)
                    out.writestr(copy.copy(info), payload)
            with zipfile.ZipFile(buf) as check:
                if check.testzip() or check.namelist() != original.namelist():
                    raise ValueError(f"Archive failed verification for {name}")
                for info in original.infolist():
                    if check.read(info.filename) != changed.get(info.filename, original.read(info)):
                        raise ValueError(f"Unexpected change to {info.filename}")
                if add_ids(name, check.read(member), groups) != (result, 0):
                    raise ValueError("Repeat application would change the archive.")
        with dest.open("xb") as handle:
            handle.write(buf.getvalue())
        add_preset(dest)
        print(f"{name} added {added} material selectors. Updated {list(changed)}")
    if not found:
        raise FileNotFoundError("None of the supported local shader archives are present.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("source", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    patch(args.source, args.output)
