"""Run the catalog's standalone examples in fresh processes. Use --uv for PEP 723."""
import argparse
import json
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--uv", action="store_true", help="Resolve inline dependencies with uv")
    args = parser.parse_args()
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    failures = []
    count = 0
    for plugin in catalog["plugins"]:
        for skill in plugin["skills"]:
            if "example" not in skill:
                continue
            folder = ROOT / skill["path"]
            entry = folder / skill["example"]
            if args.uv and entry.read_text(encoding="utf-8").startswith("# /// script"):
                cmd = ["uv", "run", "--script", str(entry)]
            else:
                cmd = [sys.executable, "-B", str(entry)]
            print(skill["name"], flush=True)
            count += 1
            if subprocess.run(cmd, cwd=folder).returncode:
                failures.append(skill["name"])
    if failures:
        raise SystemExit("Failed: " + ", ".join(failures))
    if not count:
        raise SystemExit("No examples registered")
    print(f"{count} examples passed")


if __name__ == "__main__":
    main()
