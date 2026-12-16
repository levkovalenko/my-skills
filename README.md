# Lev · Agent Skills

15 скиллов для разработки, анализа данных и работы с LLM. Каждый скилл можно прочитать, установить отдельно или забрать в составе одного из пяти пакетов.

[Каталог](#catalog) · [Скачать всё в ZIP](https://github.com/levkovalenko/my-skills/archive/refs/heads/master.zip) · [AGENTS.md](AGENTS.md) · [JSON для автоматизации](catalog.json)

## Быстрый старт

Выбери один способ установки. Для обычного Python-проекта начни с `engineering` и `python`. Для DDD и границ сервисов есть отдельный пакет [Проектирование](plugins/design/README.md) (`design`). Для ML и LLM добавь `data-ai`. Пакет `engineering-alt` содержит другие версии процессов планирования, реализации и ревью. Если уже установлены одноимённые личные скиллы, избегай дублирования.

### Codex CLI

```bash
codex plugin marketplace add levkovalenko/my-skills
codex plugin list --available --marketplace lev-skills
codex plugin add engineering@lev-skills
codex plugin add python@lev-skills
```

Для ML и LLM выполни `codex plugin add data-ai@lev-skills`.

#### Добавить «Проектирование» отдельно

Если `lev-skills` уже подключён через GitHub, обнови каталог и установи новый плагин.

```bash
codex plugin marketplace upgrade lev-skills
codex plugin add design@lev-skills
```

При первой установке замени первую команду на `codex plugin marketplace add levkovalenko/my-skills`. Плагин устанавливает только `design-domain-model` и `design-service-boundaries`. Существующие пакеты сохраняют свой состав.

#### Обновить установленные пакеты

Если добавлял каталог через GitHub, выполни в терминале и открой новую сессию Codex.

```bash
codex plugin marketplace upgrade lev-skills
codex plugin list --marketplace lev-skills
```

В каталоге `0.3.0` появился отдельный плагин `design` версии `0.1.0`. Обновление каталога само по себе не устанавливает новые пакеты. Команда обновляет Git-источник. Если добавлял каталог по локальному пути, обнови саму рабочую копию и повтори `codex plugin add python@lev-skills` для нужного пакета. Вручную скопированные папки и `AGENTS.md` обновляются отдельно.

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

Если ставил через Skills CLI, обнови один скилл командой `npx skills update design-python-code` или все установленные из этого источника через `npx skills update --source levkovalenko/my-skills`.

Для установки в профиль пользователя добавь `-g`. Для выбора всех скиллов одного клиента укажи `--skill '*'` и явный `-a`.

### В любую папку, без Node.js

Скачай ZIP и распакуй его или выполни `git clone https://github.com/levkovalenko/my-skills.git`. Открой каталог с `install.py`. Нужен Python 3.10+ без сторонних пакетов. В Linux и macOS команда может называться `python3`, в Windows — `py`.

```bash
python install.py --list
python install.py python build-llm-agent --dest ./export/skills --dry-run
python install.py --all --dest ./export/skills --agents-dir ./export
```

Вторая команда показывает, какие папки скопируются для одного пакета и одного дополнительного скилла. Убери `--dry-run` для записи. Третья создаёт полный комплект в `export/`. Вместо `./export/skills` можно задать любой каталог скиллов. Повторный запуск пропускает совпадающие файлы и останавливается при конфликте до начала копирования. Для обновления изменённой версии выбери новую папку и сравни содержимое.

**AGENTS.md подключается отдельно.** Для одного проекта положи файл в его корень, для личного профиля Codex — в `~/.codex/` или каталог `CODEX_HOME`. Если уже есть свои правила, объедини их вручную. Сам файл содержит основные предпочтения и выбор двенадцати профильных скиллов. Три альтернативных скилла доступны отдельно.

<a id="catalog"></a>
## Каталог

Нажми на имя, чтобы открыть инструкцию. Для ручного переноса копируй всю папку скилла вместе с вложенными папками `agents/`, `assets/`, `examples/` и `references/`, когда они есть.

<!-- catalog:start -->
### Проектирование · `design`

| Скилл | Задача | Пример |
|---|---|---|
| [`design-domain-model`](plugins/design/skills/design-domain-model/SKILL.md) | Выделить контексты, агрегаты, инварианты и доменные правила | [Готовность пакета данных](plugins/design/skills/design-domain-model/examples/test_package.py) |
| [`design-service-boundaries`](plugins/design/skills/design-service-boundaries/SKILL.md) | Разделить прикладные сервисы, API, воркеры и адаптеры | [Публикация модели из двух входов](plugins/design/skills/design-service-boundaries/examples/releases/test_release.py) |

### Инженерный процесс · `engineering`

| Скилл | Задача | Пример |
|---|---|---|
| [`plan-engineering-change`](plugins/engineering/skills/plan-engineering-change/SKILL.md) | Выбрать архитектуру, спланировать миграцию и откат | [Граница отката миграции](plugins/engineering/skills/plan-engineering-change/examples/timeout_migration.py) |
| [`implement-engineering-change`](plugins/engineering/skills/implement-engineering-change/SKILL.md) | Исправить ошибку или реализовать фичу с проверкой | [Таймаут дольше суток](plugins/engineering/skills/implement-engineering-change/examples/elapsed.py) |
| [`review-engineering-change`](plugins/engineering/skills/review-engineering-change/SKILL.md) | Провести ревью и выделить блокирующие замечания | [Два JOIN и неверный COUNT](plugins/engineering/skills/review-engineering-change/examples/join_count.py) |

### Python и backend · `python`

| Скилл | Задача | Пример |
|---|---|---|
| [`design-python-code`](plugins/python/skills/design-python-code/SKILL.md) | Упростить интерфейсы, типы и зависимости | [Функция, Protocol и композиция](plugins/python/skills/design-python-code/examples/pricing/test_quote.py) |
| [`build-python-api`](plugins/python/skills/build-python-api/SKILL.md) | Спроектировать API, CRUD и запросы к БД | [FastAPI и изоляция владельцев](plugins/python/skills/build-python-api/examples/job_status.py) |
| [`orchestrate-python-work`](plugins/python/skills/orchestrate-python-work/SKILL.md) | Организовать работу очереди, повторы и восстановление | [Повтор и запоздавший воркер](plugins/python/skills/orchestrate-python-work/examples/attempts.py) |
| [`verify-python-code`](plugins/python/skills/verify-python-code/SKILL.md) | Подобрать тесты, границы моков, окружение и проверки CI | [Граница подмены оркестратора](plugins/python/skills/verify-python-code/examples/start_job.py) |

### Данные, ML и LLM · `data-ai`

| Скилл | Задача | Пример |
|---|---|---|
| [`transform-tabular-data`](plugins/data-ai/skills/transform-tabular-data/SKILL.md) | Проверить смысл метрик, соединения и векторизацию | [Доля клиентов по событиям](plugins/data-ai/skills/transform-tabular-data/examples/customer_share.py) |
| [`build-ml-experiment`](plugins/data-ai/skills/build-ml-experiment/SKILL.md) | Проверить разбиение данных, обучение и воспроизводимость | [Утечка между фолдами](plugins/data-ai/skills/build-ml-experiment/examples/grouped_oof.py) |
| [`build-llm-agent`](plugins/data-ai/skills/build-llm-agent/SKILL.md) | Спроектировать инструменты агента и проверить его ответы | [Проверка редакции и цены](plugins/data-ai/skills/build-llm-agent/examples/price_evidence.py) |

### Альтернативные процессы · `engineering-alt`

| Скилл | Задача |
|---|---|
| [`plan-complex-change`](plugins/engineering-alt/skills/plan-complex-change/SKILL.md) | Сравнить варианты сложного изменения и риски |
| [`implement-verified-change`](plugins/engineering-alt/skills/implement-verified-change/SKILL.md) | Воспроизвести проблему, внести правку и доказать результат |
| [`review-change`](plugins/engineering-alt/skills/review-change/SKILL.md) | Проверить изменение по требованиям и наблюдаемому поведению |
<!-- catalog:end -->

## Как пользоваться примерами

В двенадцати основных скиллах есть разбор задачи, типичная ошибка, условия применимости и ссылка на исполняемый пример. Каждый пример запускается из папки своего скилла. Данные синтетические. Внешние сервисы, ключи и доступ к рабочей БД не требуются.

Начни с [расчёта цены](plugins/python/skills/design-python-code/SKILL.md). В нём отдельно показаны вычисление, чтение одной редакции прейскуранта и тест с меняющимся источником. Чтобы понять, когда запрос стоит вынести в репозиторий, посмотри [статус задания](plugins/python/skills/build-python-api/SKILL.md).

Из корня репозитория запусти все примеры на Python 3.10+ с SQLite 3.35+ и uv. При первом запуске uv может потребоваться доступ к реестру пакетов.

```bash
python tools/check_examples.py --uv
```

Если FastAPI, httpx, pandas, NumPy, scikit-learn и Pydantic 2 уже установлены, используй `python tools/check_examples.py`. Скрипты с внешними зависимостями указывают их в заголовке. Для оценки того, как примеры влияют на решения агента, используй [контрольные задачи](evals/README.md).

## Пример задачи

> Проверь MR с новым статусом расчёта. Убедись, что запрос не загружает все итерации и не смешивает данные разных клиентов. Покажи минимальный воспроизводимый пример для каждого блокирующего замечания.

Для этой задачи пригодятся `review-engineering-change` и `build-python-api`.

## Поддержка каталога

- Исходники лежат в `plugins/<пакет>/skills/<имя>/`. Одна директория соответствует одному скиллу. У каждого пакета есть манифесты для Codex и Claude Code.
- В [catalog.json](catalog.json) перечислены относительные пути и SHA-256 исходных файлов. Для воспроизводимой выгрузки зафиксируй ревизию и читай все пути из неё. Контрольные суммы помогают выявлять неполный экспорт.
- После добавления папки внеси имя и краткое описание в `GROUPS` в [tools/catalog.py](tools/catalog.py). Добавь точку запуска в `EXAMPLES` для пакета с примерами. При выпуске обнови `VERSION` каталога и версии изменённых пакетов в `PLUGIN_VERSIONS`. Запусти сборку и проверки из корня.

```bash
python tools/catalog.py
python tools/catalog.py --check
python -m unittest discover -s tests -v
```

[Codex](https://developers.openai.com/plugins/build/plugins) · [Claude Code](https://code.claude.com/docs/en/plugins/create-marketplace) · [Skills CLI](https://github.com/vercel-labs/skills/blob/main/docs/commands.md)
