"""Read TFCR's FTB Quests language files without unpacking a release or touching the game."""
import argparse
import difflib
import json
import re
import zipfile
from pathlib import Path

LINE = re.compile(r'^\s*quest\.([0-9A-Fa-f]{16})\.(title|quest_subtitle|quest_desc):\s*(.*)$')
QUOTED = re.compile(r'"(?:[^"\\]|\\.)*"')


def read(path):
    if not zipfile.is_zipfile(path):
        return path.read_text(encoding="utf-8-sig")
    with zipfile.ZipFile(path) as archive:
        matches = [n for n in archive.namelist() if n.endswith("config/ftbquests/quests/lang/zh_cn.snbt")]
        if len(matches) != 1:
            raise ValueError(f"{path} contains {len(matches)} matching Chinese quest files")
        return archive.read(matches[0]).decode("utf-8-sig")


def load(path):
    text = read(path)
    result = {}
    lines = iter(text.splitlines())
    for line in lines:
        match = LINE.match(line)
        if not match:
            continue
        key, field, value = match.groups()
        if value.strip() == "[":
            for line in lines:
                if line.strip() == "]":
                    break
                value += "\n" + line
            else:
                raise ValueError(f"Unterminated list at {key}")
        entry = result.setdefault(key.upper(), {})
        if field in entry:
            raise ValueError(f"Duplicate {key}.{field}")
        entry[field] = [json.loads(x) for x in QUOTED.findall(value)]
    if text.count(".quest_desc:") != sum("quest_desc" in r for r in result.values()):
        raise ValueError("Unknown quest language layout, inspect manually")
    return result


def words(entry, full=False):
    for field in ("title", "quest_subtitle", "quest_desc"):
        for s in entry.get(field, []):
            if full or s.strip() and not s.startswith(("{image:", "{link:", '{"')):
                yield f"{field}  {s}"


def chapter_openings(path, old, current):
    # TFCR's exported chapters indent quest IDs three tabs, child tasks one level deeper.
    ids = re.findall(r'^\t{3}id: "([A-F0-9]{16})"', read(path), re.MULTILINE)
    if not ids or len(set(ids)) != len(ids) or not set(ids) <= current.keys():
        raise ValueError(f"Check chapter layout and version for {path}")

    def opening(entry):
        for s in entry.get("quest_desc", []):
            if s.strip() and not s.lstrip().startswith("{"):
                return s.strip()
        return ""

    for key in ids:
        entry = current[key]
        title = " ".join(entry.get("title", []))
        first = opening(entry)
        was = opening(old.get(key, {}))
        print(key, title)
        if was and was != first:
            print("  旧稿", was)
        print("  原文" if was == first and was else "  当前", first or "（无文字首段）")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("old", type=Path)
    parser.add_argument("current", type=Path)
    parser.add_argument("--chapter", type=Path, help="Read first paragraphs in a TFCR chapter file's order")
    parser.add_argument("--id", default="", help="Task ID or prefix")
    parser.add_argument("--full", action="store_true", help="Include blank lines and rich content")
    args = parser.parse_args()
    a, b = load(args.old), load(args.current)
    if args.chapter:
        if args.id or args.full:
            parser.error("Use --chapter alone or --id for a detailed comparison")
        return chapter_openings(args.chapter, a, b)
    groups = {}
    for key in sorted(a.keys() | b.keys()):
        if not key.startswith(args.id.upper()):
            continue
        x, y = [list(words(d.get(key, {}), args.full)) for d in (a, b)]
        status = "新增" if key not in a else "旧版独有" if key not in b else "相同" if x == y else "有改动"
        groups[status] = groups.get(status, 0) + 1
        if not args.id and status == "相同":
            continue
        print(key, status, *b.get(key, a.get(key)).get("title", []))
        if args.id:
            print("\n".join(x if x == y else difflib.unified_diff(x, y, "旧版", "当前", lineterm="")))
    if not groups:
        parser.error("No matching quest ID")
    print(groups)


if __name__ == "__main__":
    main()
