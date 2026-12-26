"""Construct a private, offline candidate in a new directory using approved local inputs.

Reads only listed files, verifies each digest before copying, and adds no launcher,
profile, server properties, game data, diagnostic mods or EULA. Does not publish.
"""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
import json
from pathlib import Path, PurePosixPath
import re
import shutil

ROOT = Path(__file__).resolve().parents[1]
LOCKS = ROOT / "docs/codex/2026-12-27"


def safe_checker(path: Path) -> None:
    """Allow just the pack's local rules. CSC also creates private runtime files here."""
    import tomllib
    text = path.read_text(encoding="utf-8-sig")
    config = tomllib.loads(text)
    rules = config.get("core", {})
    if (re.search(r"(?i)uuid|token|endpoint|https?://|password|[a-f0-9]{28}", text)
            or config.get("online", {}).get("report") is not False
            or rules.get("Enable") is not True or rules.get("WhiteListModEnable") is not True
            or not rules.get("WhiteListModList") or not rules.get("BanBlock")):
        raise ValueError("CSC needs local validation rules without identifiers or sample uploads")


def read_set(path: Path) -> dict[str, str]:
    out = {}
    seen = set()
    for line in path.read_text(encoding="utf-8-sig").splitlines():
        m = re.fullmatch(r"([a-f0-9]{64})  ([^\\:\x00-\x1f]+)", line)
        if not m:
            raise ValueError(f"Invalid line in {path.name}")
        name = m[2]
        file = PurePosixPath(name)
        if (file.is_absolute() or ".." in file.parts or file.as_posix() != name
                or name.casefold() in seen or any(n.endswith((" ", ".")) for n in file.parts)):
            raise ValueError(f"Duplicate or unsafe entry in {path.name}")
        seen.add(name.casefold())
        out[name] = m[1]
    if not out:
        raise ValueError(f"Empty file list {path.name}")
    return out


def digest(path: Path) -> str:
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


# Git may check text out with CRLF. Candidate bytes and settings locks use LF
# on every platform. Never change a pixel, structure, resource archive or JAR.
TEXT = {".json", ".js", ".snbt", ".toml", ".xml", ".txt", ".properties", ".local", ".mcmeta", ".ini", ".cfg"}


def text_bytes(path: Path) -> bytes:
    return path.read_bytes().replace(b"\r\n", b"\n")


def setting_digest(path: Path) -> str:
    return hashlib.sha256(text_bytes(path)).hexdigest() if path.suffix.lower() in TEXT else digest(path)


def verify_manifest() -> dict[str, str]:
    client = read_set(LOCKS / "client.sha256")
    server = read_set(LOCKS / "server.sha256")
    if not server.items() <= client.items() or any(not p.startswith("mods/") for p in server):
        raise ValueError("The dedicated server must be a byte-identical subset of client mods")
    manifest = json.loads((ROOT / "manifest.json").read_text(encoding="utf-8"))
    sources = json.loads((LOCKS / "sources.json").read_text(encoding="utf-8"))
    if (manifest["minecraft"]["version"] != "1.21.1"
            or manifest["minecraft"]["modLoaders"] != [{"id": "neoforge-21.1.268", "primary": True}]):
        raise ValueError("Expected Minecraft 1.21.1 with NeoForge 21.1.268")
    rows = manifest["files"]
    ids = {(r["projectID"], r["fileID"]) for r in rows if r.get("required") is True}
    if len(ids) != len(rows) or len({item[0] for item in ids}) != len(rows):
        raise ValueError("Duplicate or optional CurseForge entry")
    if ids != {(s["project"], s["id"]) for s in sources if s["origin"] == "curseforge"}:
        raise ValueError("Manifest does not match approved file IDs")
    names = ["mods/" + s["name"] for s in sources]
    if len(set(names)) != len(names) or set(names) != {p for p in client if p.startswith("mods/")}:
        raise ValueError("Sources must account for every JAR once")
    for s, name in zip(sources, names):
        if s["shared"] != (name in server) or s["sha256"] != client[name]:
            raise ValueError(f"Side or digest mismatch for {name}")
    print("Local inventory", dict(Counter(row["origin"] for row in sources)))
    return {"mods/" + s["name"]: "mods/" + s.get("downloadName", s["name"]) for s in sources}


def plan(origin: Path, server: bool) -> list[tuple[Path, str, str]]:
    origin = origin.resolve(strict=True)
    alias = verify_manifest()
    side = "server" if server else "client"
    binaries = read_set(LOCKS / f"{side}.sha256")
    settings = read_set(LOCKS / f"{side}-settings.sha256")
    if server and not settings.items() <= read_set(LOCKS / "client-settings.sha256").items():
        raise ValueError("Server settings differ from common settings")
    todo = []
    for name, expected in binaries.items():
        if not re.fullmatch(r"mods/[^/]+\.jar|shaderpacks/[^/]+\.zip", name):
            raise ValueError(f"Unexpected binary {name}")
        source = origin / name
        if not source.is_file() and name in alias:
            source = origin / alias[name]
        if not source.resolve().is_relative_to(origin) or not source.is_file() or digest(source) != expected:
            raise ValueError(f"Missing or wrong local file {name}")
        todo.append((source, name, expected))
    for name, expected in settings.items():
        if not name.startswith(("config/", "defaultconfigs/", "global_packs/required_resources/",
                                "kubejs/", "tools/presets/")):
            raise ValueError(f"Unexpected path {name}")
        if re.search(r"(?i)(?:\.bak|\.db|\.jar|\.log|\.disabled)$|login_need|fingerprint|username-cache|player-volumes|/CSC/(?!config[.]toml$)|/debug\.js", name):
            raise ValueError(f"Private, backup or debug entry {name}")
        source = ROOT / name
        if not source.resolve().is_relative_to(ROOT) or not source.is_file() or setting_digest(source) != expected:
            raise ValueError(f"Missing or changed pack file {name}")
        if name == "config/CSC/config.toml":
            safe_checker(source)
        target = name.replace("tools/presets/", "shaderpacks/", 1) if name.startswith("tools/presets/") else name
        todo.append((source, target, expected))
    if len({n.casefold() for _, n, _ in todo}) != len(todo):
        raise ValueError("Output collision")
    return todo


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("inputs", type=Path, help="local approved mods/ and shaderpacks/ parent")
    parser.add_argument("--server", action="store_true")
    parser.add_argument("--out", type=Path, help="new destination, omit to verify inputs only")
    args = parser.parse_args()
    todo = plan(args.inputs, args.server)
    if args.out is None:
        print("Verified", len(todo), "inputs")
        return
    output = args.out.resolve()
    if output.exists() or output.is_relative_to(args.inputs.resolve()) or output.is_relative_to(ROOT):
        parser.error("Use a new directory outside the source trees")
    output.mkdir(parents=True, exist_ok=False)
    for source, name, expected in todo:
        dest = output / name
        dest.parent.mkdir(exist_ok=True, parents=True)
        with dest.open("xb") as dst:
            if source.suffix.lower() in TEXT:
                dst.write(text_bytes(source))
            else:
                with source.open("rb") as src:
                    shutil.copyfileobj(src, dst)
        if digest(dest) != expected:
            raise ValueError(f"Copy failed verification at {name}")
    print("Verified", len(todo), "private candidate files")


if __name__ == "__main__":
    main()
