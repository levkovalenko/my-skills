"""Rebuild both marketplaces and the portable JSON index with the standard library."""
from __future__ import annotations

import argparse
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
VERSION = "0.1.0"
OWNER = "levkovalenko"
URL = f"https://github.com/{OWNER}/my-skills"
MARKET = "lev-skills"

GROUPS = {
    "engineering": (
        "Инженерный процесс",
        "Планирование, реализация и ревью изменений.",
        {
            "plan-engineering-change": "Выбрать архитектуру, спланировать миграцию и откат",
            "implement-engineering-change": "Исправить ошибку или реализовать фичу с проверкой",
            "review-engineering-change": "Провести ревью и выделить блокирующие замечания",
        },
    ),
    "python": (
        "Python и backend",
        "Контракты, FastAPI, БД, воркеры и проверка Python-кода.",
        {
            "design-python-code": "Упростить интерфейсы, типы и зависимости",
            "build-python-api": "Спроектировать API, CRUD и запросы к БД",
            "orchestrate-python-work": "Организовать работу очереди, повторы и восстановление",
            "verify-python-code": "Подобрать тесты, границы моков, окружение и проверки CI",
        },
    ),
    "data-ai": (
        "Данные, ML и LLM",
        "Обработка таблиц, эксперименты и оценка LLM-систем.",
        {
            "transform-tabular-data": "Проверить смысл метрик, соединения и векторизацию",
            "build-ml-experiment": "Проверить разбиение данных, обучение и воспроизводимость",
            "build-llm-agent": "Спроектировать инструменты агента и проверить его ответы",
        },
    ),
    "agent-workflows": (
        "Работа с агентами",
        "Окружение агента, длинные задачи, проверка идей и работа с результатом.",
        {
            "configure-agent-workspace": "Подготовить окружение и инструменты агента",
            "coordinate-long-task": "Вести длинную задачу по этапам с сохранением состояния",
            "validate-with-spikes": "Проверить рискованное допущение небольшим экспериментом",
            "review-and-resolve": "Проверить результат и устранить подтверждённые проблемы",
            "learn-from-session": "Превратить ошибки сессии в проверяемое улучшение процесса",
            "run-personal-workflow": "Выполнить личный сценарий с явными границами действий",
        },
    ),
    "engineering-alt": (
        "Альтернативные процессы",
        "Другой набор для планирования, разработки и независимого ревью.",
        {
            "plan-complex-change": "Сравнить варианты сложного изменения и риски",
            "implement-verified-change": "Воспроизвести проблему, внести правку и доказать результат",
            "review-change": "Проверить изменение по требованиям и наблюдаемому поведению",
        },
    ),
}


def collect(folder: Path) -> dict[str, str]:
    files = {}
    for path in sorted(folder.rglob("*")):
        if path.is_symlink():
            raise ValueError(f"Unexpected symlink: {path}")
        if path.is_file():
            files[path.relative_to(folder).as_posix()] = hashlib.sha256(path.read_bytes()).hexdigest()
    header = (folder / "SKILL.md").read_text(encoding="utf-8").split("---\n", 2)
    if len(header) != 3 or header[0] or f"name: {folder.name}" not in header[1].splitlines():
        raise ValueError(f"Check the name and front matter in {folder}")
    if not re.search(r"^description:\s+\S", header[1], re.M):
        raise ValueError(f"Missing description in {folder}")
    return files


def generate() -> dict[Path, str]:
    output = {}

    def add(path: str | Path, data: dict) -> None:
        output[ROOT / path] = json.dumps(data, ensure_ascii=False, indent=2) + "\n"

    author = {"name": OWNER}
    codex = {"name": MARKET, "interface": {"displayName": "Lev · Agent Skills"}, "plugins": []}
    claude = {"name": MARKET, "owner": author, "plugins": []}
    catalog = {"version": VERSION, "repository": URL, "guidance": "AGENTS.md", "plugins": []}
    names = set()
    rows = []
    containers = []
    for group, (title, desc, members) in GROUPS.items():
        source = f"./plugins/{group}"
        base = Path(source)
        containers.append(f"{source}/skills")
        common = {"name": group, "version": VERSION, "description": desc, "author": author, "homepage": URL}
        add(base / ".claude-plugin/plugin.json", common)
        add(base / ".codex-plugin/plugin.json", {
            **common, "skills": "./skills/",
            "interface": {"displayName": title, "shortDescription": desc,
                          "developerName": OWNER, "category": "Developer Tools"},
        })
        codex["plugins"].append({
            "name": group, "source": {"source": "local", "path": source},
            "policy": {"installation": "AVAILABLE", "authentication": "ON_INSTALL"},
            "category": "Developer Tools",
        })
        claude["plugins"].append({"name": group, "source": source, "description": desc})
        plugin = {"name": group, "title": title, "path": base.as_posix(), "skills": []}
        rows.extend([f"### {title} · `{group}`", "", "| Скилл | Задача |", "|---|---|"])
        for name, summary in members.items():
            if name in names or name in GROUPS or not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", name):
                raise ValueError(f"Invalid or duplicate name: {name}")
            names.add(name)
            folder = base / "skills" / name
            plugin["skills"].append({"name": name, "summary": summary, "path": folder.as_posix(),
                                     "files": collect(ROOT / folder)})
            rows.append(f"| [`{name}`]({folder.as_posix()}/SKILL.md) | {summary} |")
        catalog["plugins"].append(plugin)
        rows.append("")
    expected = {
        ROOT / skill["path"] / "SKILL.md"
        for plugin in catalog["plugins"]
        for skill in plugin["skills"]
    }
    if set((ROOT / "plugins").rglob("SKILL.md")) != expected:
        raise ValueError("Check GROUPS for missing or unlisted skill folders")
    add(".agents/plugins/marketplace.json", codex)
    add(".claude-plugin/marketplace.json", claude)
    add("skills.sh.json", {"$schema": "https://skills.sh/schemas/skills.sh.schema.json", "paths": containers})
    add("catalog.json", catalog)
    readme = ROOT / "README.md"
    start, end = "<!-- catalog:start -->", "<!-- catalog:end -->"
    before, rest = readme.read_text(encoding="utf-8").split(start)
    _, after = rest.split(end)
    output[readme] = before + start + "\n" + "\n".join(rows) + end + after
    return output


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Check generated files without writing")
    args = parser.parse_args()
    changed = []
    for path, content in generate().items():
        if path.is_file() and path.read_bytes() == content.encode("utf-8"):
            continue
        changed.append(path.relative_to(ROOT).as_posix())
        if not args.check:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(content.encode("utf-8"))
    if args.check and changed:
        raise SystemExit("Stale files: " + ", ".join(changed))
    print("Updated: " + ", ".join(changed) if changed else "Catalog OK")


if __name__ == "__main__":
    main()
