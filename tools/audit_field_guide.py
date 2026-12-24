"""Check TFC field guide links, page anchors and recipes for this pack (Python 3.10+).

Pass the mods directory and a JSON array of recipe IDs exported from a loaded
world. Only English-defined entries are active. A localized page falls back
to the English entry when unavailable. Use --resources for a different set
of required resource packs. The in-game check is authoritative for pack order.
"""
from __future__ import annotations

import argparse
import collections
import json
from pathlib import Path
import re
import zipfile

ROOT = Path(__file__).resolve().parents[1]
LANGS = ("zh_cn", "en_us", "ru_ru", "es_es")
BASE = "assets/tfc/patchouli_books/field_guide/"
ENTRY = re.compile(r"(zh_cn|en_us|ru_ru|es_es)/entries/([\w./-]+)\.json$")
LINK = re.compile(r"\$\(l:(?:tfc:)?([\w./-]+)(?:#([\w.-]+))?\)")
DISABLED_FLAGS = {"!mod:firmalifehardcore"}


def collect(mods, resources):
    docs = {}

    def put(key, data):
        if key.startswith(BASE) and (match := ENTRY.fullmatch(key[len(BASE):])):
            docs[match[1], match[2]] = json.loads(data.decode("utf-8-sig"))

    for folder, glob in [(mods, "*.jar"), (resources, "*.zip")]:
        for path in sorted(folder.glob(glob)):
            with zipfile.ZipFile(path) as zf:
                for name in zf.namelist():
                    if name.startswith(BASE) and name.endswith(".json"):
                        put(name, zf.read(name))
    for path in (ROOT / "kubejs" / BASE).rglob("*.json"):
        put(path.relative_to(ROOT / "kubejs").as_posix(), path.read_bytes())
    return docs


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("mods", type=Path)
    parser.add_argument("recipes", type=Path)
    parser.add_argument("--resources", type=Path, default=ROOT / "global_packs/required_resources")
    args = parser.parse_args()
    if not args.mods.is_dir() or not list(args.mods.glob("TerraFirmaCraft*.jar")):
        parser.error("Provide a mods folder with TerraFirmaCraft installed")
    recipes = set(json.loads(args.recipes.read_text("utf-8-sig")))
    script = (ROOT / "kubejs/client_scripts/field_guide_links.js").read_text("utf-8-sig")
    moves, _ = json.JSONDecoder().raw_decode(script.split("const redirects = ", 1)[1])
    docs = collect(args.mods, args.resources)
    base = {path: d for (lang, path), d in docs.items() if lang == "en_us"}
    problems = set()
    print(f"{len(base)} entries, {len(moves)} redirect rules")
    for lang in LANGS:
        live = {key: docs.get((lang, key), d) for key, d in base.items()}
        pages = {name: [p for p in e.get("pages", []) if isinstance(p, dict)
                        and p.get("flag") not in DISABLED_FLAGS] for name, e in live.items()}
        counts = collections.Counter()
        for key, items in pages.items():
            for page in items:
                counts["pages"] += 1
                for field, value in page.items():
                    if field.startswith("recipe") and isinstance(value, str) and ":" in value:
                        counts["recipes"] += 1
                        if value not in recipes:
                            problems.add(f"{lang}/{key} missing recipe {value}")
                # Patchouli treats the slash as a dollar-sign escape, leaving
                # a visible "(br)" in paths ending just before a line break.
                if "/$(br" in json.dumps(page):
                    problems.add(f"{lang}/{key} escaped line break")
                for target, anchor in LINK.findall(json.dumps(page)):
                    counts["links"] += 1
                    original = target + ("#" + anchor if anchor else "")
                    moved = moves.get(original, moves.get(target, target) + ("#" + anchor if anchor else ""))
                    dest, _, part = moved.partition("#")
                    counts["redirects"] += int(moved != original)
                    if dest not in pages or (part and not any(p.get("anchor") == part for p in pages[dest])):
                        problems.add(f"{lang}/{key} broken link {original} -> {moved}")
        print(lang, dict(counts))
    for issue in sorted(problems)[:50]:
        print(issue)
    print(f"{len(problems)} findings")
    return int(bool(problems))


if __name__ == "__main__":
    raise SystemExit(main())
