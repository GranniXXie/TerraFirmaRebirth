"""Check the conventions of this pack's FTB Quests SNBT and embedded illustrations.

Run with Python 3.10+ from the checkout. This is a structural test. Always open
the actual book in game as well. Optional --registry points at a local JSON
object with arrays named items and fluids. No files are written.
"""
from __future__ import annotations

import argparse
import collections
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
Q = ROOT / "config/ftbquests/quests"
ASSETS = ROOT / "kubejs/assets"
LANGS = ("zh_cn", "en_us", "ru_ru", "es_es")


def read(path: Path) -> str:
    return path.read_text(encoding="utf-8-sig")


def comparable(path: str, lang: str) -> str:
    """Leave shared photos untouched. UI photos can show the local game language."""
    if path.startswith("textures/quests/atlas/ui_") and path.endswith(f"_{lang}.png"):
        return path.removesuffix(f"_{lang}.png") + "_{locale}.png"
    rod = f"textures/quests/atlas/tfcr_ui_sm_rod_rule_{lang}_for_8_15.png"
    if path == rod:
        return rod.replace(f"_{lang}_", "_{locale}_")
    return path


def book_layout(lang, s, graph, errors):
    """Check the book per objective. An image count alone can hide swapped diagrams."""
    row = re.compile(r'(?m)^\tquest\.([0-9A-F]+)\.quest_desc: (\[.*\]|\[\n(?:\t\t.*\n)*\t\])$')
    image_line = re.compile(
        r"\{image:kubejs:([a-z0-9_/.-]+\.png) width:([1-9]\d*) height:([1-9]\d*) align:(?:center|1)(?: fit:true)?\}"
    )
    result = {}
    for n, line in enumerate(s.splitlines(), 1):
        # A bare ampersand followed by a space renders FTB's entire line as "Invalid formatting!".
        # URLs and &6, &r, etc. remain valid.
        if re.search(r"(?<!\\)&\s", line):
            errors.append(f"{lang} line {n} bare ampersand before a space")
        if "invalid formatting!" in line.lower() or "\ufffd" in line:
            errors.append(f"{lang} line {n} damaged text")
    for qid, raw in row.findall(s):
        parts = [json.loads(x) for x in re.findall(r'"(?:\\.|[^"\\])*"', raw) if x != '""']
        if not any(line.strip() and not line.startswith("{image:") for line in parts):
            errors.append(f"{lang} {qid} no instructions")
        images = []
        for line in parts:
            if "{image:" not in line:
                continue
            hit = image_line.fullmatch(line)
            if not hit or ".." in hit[1] or not hit[1].startswith("textures/"):
                errors.append(f"{lang} {qid} invalid image directive {line[:100]}")
                continue
            name = hit[1]
            if name.startswith("textures/quests/atlas/ui_") and not name.endswith(f"_{lang}.png"):
                errors.append(f"{lang} {qid} wrong screen language {name}")
            images.append(line.replace(name, comparable(name, lang)))
            if lang != LANGS[0] and name == comparable(name, lang):
                continue
            p = ASSETS / "kubejs" / hit[1]
            if not p.is_file():
                continue
            with p.open("rb") as stream:
                head = stream.read(24)
            width = int.from_bytes(head[16:20], "big")
            height = int.from_bytes(head[20:24], "big")
            if head[:8] != b"\x89PNG\r\n\x1a\n" or width * height == 0:
                errors.append(f"{lang} {qid} not a usable PNG {p.name}")
            elif ("/workshop/" in name or "/atlas/" in name) and abs(width * int(hit[3]) / (height * int(hit[2])) - 1) > 0.03:
                errors.append(f"{lang} {qid} distorted illustration {p.name}")
        # The original Chinese paragraph describes surface rocks first.
        # The three translations start underground. Keep each photo with its paragraph.
        if qid == "1AA27925AD62B190":
            order = ["extrusive", "intrusive"]
            if lang != "zh_cn":
                order.reverse()
            if len(images) != 2 or any(f"/atlas/{rock}.png " not in img for rock, img in zip(order, images)):
                errors.append(f"{lang} {qid} geology photos do not match the paragraph order")
            if lang != "zh_cn":
                images.reverse()
        result[qid] = images
    for qid in sorted(set(graph) ^ set(result)):
        errors.append(f"{lang} {qid} no matching objective/description")
    return result


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path)
    args = parser.parse_args()
    errors = []
    registry = None
    if args.registry:
        data = json.loads(read(args.registry))
        registry = set(data["items"]) | set(data["fluids"])
    counts = collections.Counter()
    required = set()
    graph = {}
    positions = {}
    chapter_files = sorted((Q / "chapters").glob("*.snbt"))
    for file in chapter_files:
        s = read(file)
        counts.update(re.findall(r'\bid: "([A-F0-9]{16})"', s))
        if registry is not None:
            for item in set(re.findall(r'\bid: "([a-z0-9_]+:[a-z0-9_./-]+)"', s)) - registry:
                errors.append(f"{file.name} missing item {item}")
        if not re.search(r'(?m)^\tquests: \[', s):
            errors.append(f"{file.name} expected a labelled quest list")
        for block in re.split(r'(?m)^\t\t\{$', s)[1:]:
            match = re.search(r'(?m)^\t\t\tid: "([A-F0-9]{16})"', block)
            if not match:
                continue
            qid = match[1]
            deps = re.search(r'dependencies: \[([^]]*)\]', block)
            graph[qid] = re.findall(r'"([A-F0-9]{16})"', deps[1]) if deps else []
            if qid.startswith("72AAB"):
                required.add(f"quest.{qid}.title")
                required.add(f"quest.{qid}.quest_desc")
            xy = re.findall(r'(?m)^\t\t\t([xy]): ([-\d.]+)d?$', block)
            if len(xy) == 2:
                pos = (file.name, *(float(v) for k, v in sorted(xy)))
                if pos in positions and (qid.startswith("72AAB") or positions[pos].startswith("72AAB")):
                    errors.append(f"{pos} overlap {positions[pos]} / {qid}")
                positions[pos] = qid
        for part in s.split('id: "ftbfiltersystem:smart_filter"')[:-1]:
            task = re.split(r'\btasks: \[|\n\t{4,5}\}\n\t{4,5}\{', part)[-1]
            if len(re.findall(r"(?m)^\t{4,5}icon: \{", task)) != 1:
                errors.append(f"{file.name} a smart filter needs one representative icon")

    for key, count in counts.items():
        if count > 1:
            errors.append(f"Duplicate ID {key} used {count} times")
    seen = set()
    path = set()

    def visit(node):
        if node in path:
            errors.append(f"Dependency cycle at {node}")
            return
        if node in seen:
            return
        seen.add(node)
        path.add(node)
        for dep in graph.get(node, ()):
            if dep not in counts:
                errors.append(f"Unknown dependency {node} -> {dep}")
            visit(dep)
        path.remove(node)

    for node in graph:
        visit(node)
    refkeys = None
    refimages = None
    first_layout = None
    for lang in LANGS:
        s = read(Q / f"lang/{lang}.snbt")
        keys = re.findall(r"(?m)^\t([a-zA-Z_]+\.\S+?): ", s)
        if len(keys) != len(set(keys)):
            errors.append(f"Duplicate keys in {lang}")
        if refkeys is None:
            refkeys = set(keys)
        for missing in sorted((refkeys ^ set(keys)) | (required - set(keys))):
            errors.append(f"{lang} key mismatch {missing}")
        layout = book_layout(lang, s, graph, errors)
        if first_layout is None:
            first_layout = layout
        for qid, lines in first_layout.items():
            if layout.get(qid) != lines:
                errors.append(f"{lang} {qid} different images, order or display size")
        images = re.findall(r"{image:kubejs:([^ }\n]+)", s)
        counts_by_scene = collections.Counter(comparable(name, lang) for name in images)
        if refimages is None:
            refimages = counts_by_scene
        if counts_by_scene != refimages:
            errors.append(f"Illustration mismatch in {lang}")
        for name in set(images):
            if not (ASSETS / "kubejs" / name).is_file():
                errors.append(f"Missing illustration {name}")
    # Tips 21.1 uses a typed codec. A legacy tip object silently loses every hint.
    tips = ASSETS / "tips"
    ids = set()
    for path in (tips / "tips").glob("*.json"):
        tip = json.loads(read(path))
        key = tip.get("text", {}).get("translate")
        if tip.get("type") != "tipsmod:simple" or not key or key in ids:
            errors.append(f"Invalid tip or duplicate translation key in {path.name}")
        elif key:
            ids.add(key)
    if not ids:
        errors.append("No pack tips found")
    for lang in LANGS:
        values = json.loads(read(tips / "lang" / f"{lang}.json"))
        if not ids.issubset(values) or any(not str(values.get(k, "")).strip() for k in ids):
            errors.append(f"Missing tip translation in {lang}")
    print(f"{len(ids)} translated loading tips")
    print(f"{len(chapter_files)} chapters, {len(graph)} quest nodes, {len(counts)} unique IDs, "
          f"{len(refkeys)} keys per locale, {sum(map(len, first_layout.values()))} images ({len(refimages)} unique)")
    if errors:
        print(f"{len(errors)} findings")
        print("\n".join(sorted(set(errors))[:25]))
    return int(bool(errors))


if __name__ == "__main__":
    raise SystemExit(main())
