#!/usr/bin/env python3
"""Check that local asset paths in the Chibi 3D Studio manifest exist."""
import json
from pathlib import Path
import sys

ROOT = Path(__file__).resolve().parents[1]
MANIFEST = ROOT / "assets/00_manifest/chibi_assets_manifest.json"


def main() -> int:
    data = json.loads(MANIFEST.read_text(encoding="utf-8"))
    missing = []
    checked = 0

    def check_entry(entry, label):
        nonlocal checked
        if not isinstance(entry, dict):
            return
        path = entry.get("path")
        if not path or path.startswith(("http://", "https://")):
            return
        checked += 1
        relative = path.removeprefix("./")
        target = (ROOT / relative).resolve()
        if ROOT.resolve() not in target.parents and target != ROOT.resolve():
            missing.append((label, path, "path escapes repository root"))
        elif not target.is_file():
            missing.append((label, path, "file not found"))

    models = data.get("models", {})
    check_entry(models.get("baseBody"), "models.baseBody")
    for i, entry in enumerate(models.get("variants", [])):
        check_entry(entry, f"models.variants[{i}]")

    modular = data.get("modularAssets", {})
    for category in ("hair", "shoes", "texturesPBR", "animations", "accessories"):
        for i, entry in enumerate(modular.get(category, [])):
            check_entry(entry, f"modularAssets.{category}[{i}]")
    outfits = modular.get("outfits", {})
    for category in ("tops", "bottoms"):
        for i, entry in enumerate(outfits.get(category, [])):
            check_entry(entry, f"modularAssets.outfits.{category}[{i}]")

    if missing:
        print("FAILED — missing or invalid asset paths:")
        for label, path, reason in missing:
            print(f" - {label}: {path} ({reason})")
        return 1
    print(f"OK — manifest valid; {checked} local asset path(s) checked.")
    return 0


if __name__ == "__main__":
    sys.exit(main())
