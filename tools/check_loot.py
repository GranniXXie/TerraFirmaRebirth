"""Check concrete item rewards in the pack's own 1.21 loot tables.

Use the JSON item registry from check_guides.py. Pass --absent for each
confirmed absent mod whose top-level neoforge:mod_loaded gate should be
respected. Other conditions are conservatively treated as possible. Does
not simulate drops, check tags/functions, or scan resources inside jars.
"""
from __future__ import annotations

import argparse
import json
from pathlib import Path

DATA = Path(__file__).resolve().parents[1] / "kubejs/data"


def rewards(node):
    if isinstance(node, dict):
        if node.get("type") in ("item", "minecraft:item"):
            yield node.get("name")
        for value in node.values():
            yield from rewards(value)
    elif isinstance(node, list):
        for item in node:
            yield from rewards(item)


def check(data: Path, items: set[str], absent: set[str]):
    failures = []
    active = skipped = count = 0
    for path in sorted(data.glob("*/loot_table/**/*.json")):
        table = json.loads(path.read_text(encoding="utf-8-sig"))
        gates = table.get("neoforge:conditions", [])
        if any(gate.get("type") == "neoforge:mod_loaded" and gate.get("modid") in absent
               for gate in gates):
            skipped += 1
            continue
        active += 1
        for item in rewards(table):
            count += 1
            if isinstance(item, str) and ":" not in item:
                item = "minecraft:" + item
            if not isinstance(item, str) or item not in items:
                failures.append(f"{path.relative_to(data)} - unresolved item {item!r}")
    if not active or not count:
        failures.append("No active loot tables with concrete item entries found")
    return active, skipped, count, failures


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("registry", type=Path)
    parser.add_argument("--absent", action="append", default=[], metavar="MOD_ID")
    args = parser.parse_args()
    values = json.loads(args.registry.read_text(encoding="utf-8-sig"))["items"]
    if not isinstance(values, list) or not values or not all(isinstance(i, str) for i in values):
        parser.error("Expected a nonempty array of item IDs under items")
    active, skipped, count, errors = check(DATA, set(values), set(args.absent))
    print(f"{active} active tables, {skipped} gated, {count} item entries, {len(errors)} findings")
    for error in errors:
        print(error)
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
