"""Install selected skills from a checkout or an unpacked archive. Python 3.10+."""

from __future__ import annotations

import argparse
import hashlib
import json
import re
import shutil
import sys
import tempfile
from pathlib import Path

ROOT = Path(__file__).resolve().parent


def read_catalog() -> tuple[dict[str, list[str]], dict[str, Path]]:
    catalog = json.loads((ROOT / "catalog.json").read_text(encoding="utf-8"))
    groups: dict[str, list[str]] = {}
    skills: dict[str, Path] = {}
    for plugin in catalog["plugins"]:
        group = plugin["name"]
        if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", group) or group in groups:
            raise ValueError(f"Bad plugin name: {group!r}")
        groups[group] = []
        for skill in plugin["skills"]:
            name = skill["name"]
            if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name) or name in skills:
                raise ValueError(f"Bad skill name: {name!r}")
            directory = ROOT / "plugins" / group / "skills" / name
            if directory.resolve() != directory or skill["path"] != directory.relative_to(ROOT).as_posix():
                raise ValueError(f"Unexpected skill path: {name}")
            actual = {}
            for file in directory.rglob("*"):
                if file.is_symlink():
                    raise ValueError(f"Unexpected link: {file}")
                if file.is_file() and "__pycache__" not in file.relative_to(directory).parts:
                    actual[file.relative_to(directory).as_posix()] = hashlib.sha256(file.read_bytes()).hexdigest()
            if "SKILL.md" not in actual or actual != skill["files"]:
                raise ValueError(f"Incomplete or changed files for {name}. Check the archive or regenerate the catalog.")
            groups[group].append(name)
            skills[name] = directory
    if groups.keys() & skills.keys():
        raise ValueError("A plugin and a skill have the same name")
    return groups, skills


def copy_selected(copies: list[tuple[Path, Path]], dry_run: bool) -> None:
    pending = []
    for source, target in copies:
        if target.is_symlink() or target.exists():
            if target.is_symlink():
                raise ValueError(f"Refusing to overwrite a link: {target}")
            if source.is_file() and target.is_file() and source.read_bytes() == target.read_bytes():
                print(f"Unchanged: {target}")
                continue
            if source.is_dir() and target.is_dir():
                files = [f for f in source.rglob("*") if "__pycache__" not in f.relative_to(source).parts]
                if not any(f.is_symlink() for f in target.rglob("*")) and all(
                    (target / f.relative_to(source)).is_file()
                    and (target / f.relative_to(source)).read_bytes() == f.read_bytes()
                    for f in files if f.is_file()
                ):
                    print(f"Unchanged: {target}")
                    continue
            raise ValueError(f"Already exists with other contents: {target}. Choose a new directory or merge manually.")
        pending.append((source, target))

    for source, target in pending:
        if dry_run:
            print(f"Would copy: {target}")
            continue
        target.parent.mkdir(parents=True, exist_ok=True)
        if source.is_dir():
            with tempfile.TemporaryDirectory(dir=target.parent) as temp:
                staged = shutil.copytree(
                    source, Path(temp) / source.name, ignore=shutil.ignore_patterns("__pycache__")
                )
                staged.rename(target)
        else:
            with target.open("xb") as stream:
                stream.write(source.read_bytes())
        print(f"Installed: {target}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("names", nargs="*", help="Skill or plugin names, separated by spaces")
    parser.add_argument("--list", action="store_true", help="List plugins and their skills")
    parser.add_argument("--all", action="store_true", help="Select every skill")
    parser.add_argument("--dest", type=Path, help="Parent directory for installed skills")
    parser.add_argument("--agents-dir", type=Path, help="Optional directory for AGENTS.md")
    parser.add_argument("--dry-run", action="store_true", help="Show planned copies without writing")
    args = parser.parse_args()
    groups, skills = read_catalog()
    if args.list:
        for name, members in groups.items():
            print(f"{name}\n  " + "\n  ".join(members))
        return
    if args.all and args.names:
        parser.error("Use --all or select names")
    selected = set(skills) if args.all else set()
    for name in args.names:
        if name in groups:
            selected.update(groups[name])
        elif name in skills:
            selected.add(name)
        else:
            parser.error(f"Unknown name {name!r}. Run --list.")
    if selected and not args.dest:
        parser.error("Specify --dest for the skills")
    if not selected and not args.agents_dir:
        parser.error("Select names, --all, --agents-dir or --list")
    copies = [(skills[name], args.dest.expanduser() / name) for name in sorted(selected)]
    if args.agents_dir:
        copies.append((ROOT / "AGENTS.md", args.agents_dir.expanduser() / "AGENTS.md"))
    copy_selected(copies, args.dry_run)


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as exc:
        sys.exit(f"Install failed: {exc}")
