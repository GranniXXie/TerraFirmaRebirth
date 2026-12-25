"""Compare a TFCR2 1.1.0 client or dedicated server to the corresponding inventory.

This works offline. No JAR code is loaded. Additional shader packs are fine.
This command verifies the binary inventory. Review world and configuration changes separately.
"""
from __future__ import annotations

import argparse
import hashlib
import re
from pathlib import Path

INVENTORY = Path(__file__).resolve().parents[1] / "docs/codex"


def digest(file: Path) -> str:
    value = hashlib.sha256()
    with file.open("rb") as stream:
        for chunk in iter(lambda: stream.read(1 << 20), b""):
            value.update(chunk)
    return value.hexdigest()


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("instance", type=Path)
    parser.add_argument("--server", action="store_true", help="use the dedicated server inventory")
    parser.add_argument("--previous", action="store_true", help="check the earlier 2026-12-25 client")
    args = parser.parse_args()
    if args.server and args.previous:
        parser.error("The previous inventory is for clients only")
    folder = INVENTORY / ("2026-12-25" if args.previous else "2026-12-26")
    lock = folder / ("server.sha256" if args.server else "client.sha256")
    if not (args.instance / "mods").is_dir():
        parser.error("Choose an instance containing mods/")
    expected = {}
    for line in lock.read_text(encoding="utf-8-sig").splitlines():
        row = re.fullmatch(r"([0-9a-f]{64})  (mods/[^/\\:]+\.jar|shaderpacks/[^/\\:]+\.zip)", line)
        if not row or row[2] in expected or (args.server and not row[2].startswith("mods/")):
            parser.error("Malformed or duplicate inventory entry")
        expected[row[2]] = row[1]
    if not expected:
        parser.error("Empty inventory")
    failed = 0
    for name, value in expected.items():
        file = args.instance / name
        if not file.is_file():
            print("Missing", name)
        elif digest(file) != value:
            print("Different content", name)
        else:
            continue
        failed += 1
    for file in sorted((args.instance / "mods").iterdir()):
        name = "mods/" + file.name
        if file.is_file() and file.suffix.lower() == ".jar" and name not in expected:
            print("Extra jar", name)
            failed += 1
    print(f"{len(expected)} expected files, {failed} differences")
    return int(failed > 0)


if __name__ == "__main__":
    raise SystemExit(main())
