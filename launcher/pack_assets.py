"""Build ER optional packs from the game data directory (Python standard library)."""
import argparse
import hashlib
import json
from pathlib import Path
import re
import struct
import zlib

EDITION = "er-3.9.2"
RELEASE = "https://github.com/Egraynn/Eternal-Recurrence/releases/download"
PACKS = (
    ("translation-fr", "translation", "fr", "FR", "Traduction francaise"),
    ("translation-es", "translation", "es", "ES", "Traduccion al espanol"),
    ("voices-en", "voices", "en", "GB", "English voices"),
    ("voices-fr", "voices", "fr", "FR", "Voix francaises"),
)


def members(data, kind, lang):
    if kind == "translation":
        root = data / "languages" / "Eternal Recurrence"
        directory = root / lang
        paths = [*root.glob(f"*.{lang}"), *directory.glob("*.txt"), directory / "language.ini"]
        fonts = directory / "fonts"
        if fonts.is_dir():
            paths.extend(path for path in fonts.iterdir()
                         if path.suffix in {".dds", ".metrics"}
                         and re.fullmatch(r"[A-Za-z0-9_-]+", path.stem))
    else:
        root = data / "acting" / lang
        paths = [path for path in root.rglob("*") if path.suffix.lower() in {".voice", ".wav"}]
    result = []
    for path in sorted(paths, key=lambda p: p.relative_to(data).as_posix().casefold()):
        if path.is_file() and not path.is_symlink() and ".git" not in path.relative_to(data).parts:
            result.append((path.relative_to(data).as_posix(), path))
    assert result and len({name.casefold() for name, _ in result}) == len(result), kind
    return result


def pack(data, output, version, tag, editions, pack_id, kind, lang, flag, label):
    files = members(data, kind, lang)
    asset = output / f"ER-{pack_id}-{version}.erpack"
    sha = hashlib.sha256()
    with asset.open("wb") as stream:
        def write(chunk):
            stream.write(chunk)
            sha.update(chunk)

        write(struct.pack("<4sI", b"ERP1", len(files)))
        for name, source in files:
            path = name.encode("utf-8")
            payload = source.read_bytes()
            assert 0 < len(path) <= 1024 and len(payload) <= 32 * 1024 * 1024, name
            packed = zlib.compress(payload, 3) if payload else b""
            if len(packed) >= len(payload):
                packed = payload
            write(struct.pack("<III", len(path), len(packed), len(payload)))
            write(path)
            write(packed)
    record = {
        "id": pack_id, "version": version, "kind": kind, "language": lang,
        "flag": flag, "label": label, "compatibleEditions": editions,
        "asset": {"url": f"{RELEASE}/{tag}/{asset.name}", "size": asset.stat().st_size, "sha256": sha.hexdigest()},
    }
    if pack_id == "voices-fr":
        record["requires"] = ["translation-fr"]
    print(f"{asset.name}: {len(files)} files, {asset.stat().st_size:,} bytes")
    return record


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--data", required=True, type=Path)
    parser.add_argument("--output", required=True, type=Path)
    parser.add_argument("--catalog", required=True, type=Path)
    parser.add_argument("--version", default="1.0.0")
    parser.add_argument("--tag", default="launcher-packs-v1")
    parser.add_argument("--edition", action="append")
    parser.add_argument("--pack", action="append", choices=[entry[0] for entry in PACKS])
    args = parser.parse_args()
    if not re.fullmatch(r"[0-9]+\.[0-9]+\.[0-9]+", args.version) or not re.fullmatch(r"[A-Za-z0-9][A-Za-z0-9_.-]*", args.tag):
        parser.error("Use a numeric major.minor.patch pack version and a simple release tag.")
    args.output.mkdir(parents=True, exist_ok=True)
    catalog = json.loads(args.catalog.read_text(encoding="utf-8-sig"))
    editions = args.edition or [EDITION]
    if not set(editions) <= {entry["id"] for entry in catalog["editions"]}:
        parser.error("Each compatible edition must appear in the catalog.")
    selected = set(args.pack or (entry[0] for entry in PACKS))
    if args.pack:
        records = {record["id"]: record for record in catalog["packs"]}
    else:
        records = {}
    for entry in PACKS:
        if entry[0] in selected:
            records[entry[0]] = pack(args.data, args.output, args.version, args.tag, editions, *entry)
    catalog["packs"] = list(records.values())
    (args.output / "catalog.json").write_text(json.dumps(catalog, indent=2) + "\n", encoding="ascii")


if __name__ == "__main__":
    main()
