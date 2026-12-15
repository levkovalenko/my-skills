# Lev · Agent Skills

19 скиллов для разработки, анализа данных и работы с агентами. Каждый скилл можно прочитать, установить отдельно или забрать в составе одного из пяти пакетов.

[Каталог](#catalog) · [Скачать всё в ZIP](https://github.com/levkovalenko/my-skills/archive/refs/heads/master.zip) · [AGENTS.md](AGENTS.md) · [JSON для автоматизации](catalog.json)

## Быстрый старт

Выбери один способ установки. Для обычного Python-проекта начни с `engineering` и `python`. Для ML и LLM добавь `data-ai`. Пакет `engineering-alt` содержит другие версии процессов планирования, реализации и ревью. Если уже установлены одноимённые личные скиллы, избегай дублирования.

### Codex CLI

```bash
codex plugin marketplace add levkovalenko/my-skills
codex plugin list --available --marketplace lev-skills
codex plugin add engineering@lev-skills
codex plugin add python@lev-skills
```

Другие пакеты устанавливаются по тому же шаблону. Например, `codex plugin add data-ai@lev-skills`. Обновить источник можно командой `codex plugin marketplace upgrade lev-skills`.

### Claude Code

Выполни команды в интерактивной сессии.

```text
/plugin marketplace add levkovalenko/my-skills
/plugin install python@lev-skills
```

### По одному скиллу через Skills CLI

```bash
npx skills add levkovalenko/my-skills --list
npx skills add levkovalenko/my-skills --skill design-python-code -a codex
npx skills add levkovalenko/my-skills --skill review-engineering-change -a opencode
```

Для установки в профиль пользователя добавь `-g`. Для выбора всех скиллов одного клиента укажи `--skill '*'` и явный `-a`.

### В любую папку, без Node.js

Скачай ZIP и распакуй его или выполни `git clone https://github.com/levkovalenko/my-skills.git`. Открой каталог с `install.py`. Нужен Python 3.10+ без сторонних пакетов. В Linux и macOS команда может называться `python3`, в Windows — `py`.

```bash
python install.py --list
python install.py python build-llm-agent --dest ./export/skills --dry-run
python install.py --all --dest ./export/skills --agents-dir ./export
```

Вторая команда показывает, какие папки скопируются для одного пакета и одного дополнительного скилла. Убери `--dry-run` для записи. Третья создаёт полный комплект в `export/`. Вместо `./export/skills` можно задать любой каталог скиллов. Повторный запуск пропускает совпадающие файлы и останавливается при конфликте до начала копирования. Для обновления изменённой версии выбери новую папку и сравни содержимое.

**AGENTS.md подключается отдельно.** Для одного проекта положи файл в его корень, для личного профиля Codex — в `~/.codex/` или каталог `CODEX_HOME`. Если уже есть свои правила, объедини их вручную. Сам файл содержит основные предпочтения и выбор десяти профильных скиллов. Остальные девять доступны независимо.

<a id="catalog"></a>
## Каталог

Нажми на имя, чтобы открыть инструкцию. Для ручного переноса копируй всю папку скилла, включая `agents/`, `assets/` и `references/`, если она есть.

<!-- catalog:start -->
### Инженерный процесс · `engineering`

| Скилл | Задача |
|---|---|
| [`plan-engineering-change`](plugins/engineering/skills/plan-engineering-change/SKILL.md) | Выбрать архитектуру, спланировать миграцию и откат |
| [`implement-engineering-change`](plugins/engineering/skills/implement-engineering-change/SKILL.md) | Исправить ошибку или реализовать фичу с проверкой |
| [`review-engineering-change`](plugins/engineering/skills/review-engineering-change/SKILL.md) | Провести ревью и выделить блокирующие замечания |

### Python и backend · `python`

| Скилл | Задача |
|---|---|
| [`design-python-code`](plugins/python/skills/design-python-code/SKILL.md) | Упростить интерфейсы, типы и зависимости |
| [`build-python-api`](plugins/python/skills/build-python-api/SKILL.md) | Спроектировать API, CRUD и запросы к БД |
| [`orchestrate-python-work`](plugins/python/skills/orchestrate-python-work/SKILL.md) | Организовать работу очереди, повторы и восстановление |
| [`verify-python-code`](plugins/python/skills/verify-python-code/SKILL.md) | Подобрать тесты, границы моков, окружение и проверки CI |

### Данные, ML и LLM · `data-ai`

| Скилл | Задача |
|---|---|
| [`transform-tabular-data`](plugins/data-ai/skills/transform-tabular-data/SKILL.md) | Проверить смысл метрик, соединения и векторизацию |
| [`build-ml-experiment`](plugins/data-ai/skills/build-ml-experiment/SKILL.md) | Проверить разбиение данных, обучение и воспроизводимость |
| [`build-llm-agent`](plugins/data-ai/skills/build-llm-agent/SKILL.md) | Спроектировать инструменты агента и проверить его ответы |

### Работа с агентами · `agent-workflows`

| Скилл | Задача |
|---|---|
| [`configure-agent-workspace`](plugins/agent-workflows/skills/configure-agent-workspace/SKILL.md) | Подготовить окружение и инструменты агента |
| [`coordinate-long-task`](plugins/agent-workflows/skills/coordinate-long-task/SKILL.md) | Вести длинную задачу по этапам с сохранением состояния |
| [`validate-with-spikes`](plugins/agent-workflows/skills/validate-with-spikes/SKILL.md) | Проверить рискованное допущение небольшим экспериментом |
| [`review-and-resolve`](plugins/agent-workflows/skills/review-and-resolve/SKILL.md) | Проверить результат и устранить подтверждённые проблемы |
| [`learn-from-session`](plugins/agent-workflows/skills/learn-from-session/SKILL.md) | Превратить ошибки сессии в проверяемое улучшение процесса |
| [`run-personal-workflow`](plugins/agent-workflows/skills/run-personal-workflow/SKILL.md) | Выполнить личный сценарий с явными границами действий |

### Альтернативные процессы · `engineering-alt`

| Скилл | Задача |
|---|---|
| [`plan-complex-change`](plugins/engineering-alt/skills/plan-complex-change/SKILL.md) | Сравнить варианты сложного изменения и риски |
| [`implement-verified-change`](plugins/engineering-alt/skills/implement-verified-change/SKILL.md) | Воспроизвести проблему, внести правку и доказать результат |
| [`review-change`](plugins/engineering-alt/skills/review-change/SKILL.md) | Проверить изменение по требованиям и наблюдаемому поведению |
<!-- catalog:end -->

## Пример задачи

> Проверь MR с новым статусом расчёта. Убедись, что запрос не загружает все итерации и не смешивает данные разных клиентов. Покажи минимальный воспроизводимый пример для каждого блокирующего замечания.

Для этой задачи пригодятся `review-engineering-change` и `build-python-api`.

## Поддержка каталога

- Исходники лежат в `plugins/<пакет>/skills/<имя>/`. Одна директория соответствует одному скиллу. У каждого пакета есть манифесты для Codex и Claude Code.
- В [catalog.json](catalog.json) перечислены относительные пути и SHA-256 исходных файлов. Для воспроизводимой выгрузки зафиксируй ревизию и читай все пути из неё. Контрольные суммы помогают выявлять неполный экспорт.
- После добавления папки внеси имя и краткое описание в `GROUPS` в [tools/catalog.py](tools/catalog.py). При выпуске новой версии обнови `VERSION`. Запусти сборку и проверки из корня.

```bash
python tools/catalog.py
python tools/catalog.py --check
python -m unittest discover -s tests -v
```

[Codex](https://developers.openai.com/plugins/build/plugins) · [Claude Code](https://code.claude.com/docs/en/plugins/create-marketplace) · [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
