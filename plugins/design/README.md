# Проектирование

Отдельный плагин для Domain-Driven Design. Оба скилла работают самостоятельно. Примеры написаны заново на синтетических данных. Для запуска достаточно Python 3.10+ и SQLite.

| Задача | Скилл | Где посмотреть решение |
|---|---|---|
| Что означает «данные готовы», кто владеет состоянием и какие изменения запрещены | [design-domain-model](skills/design-domain-model/SKILL.md) | [Модель пакета](skills/design-domain-model/examples/package.py) и [разделение контекстов](skills/design-domain-model/references/contexts.md) |
| Что вынести из роутера, как разделить домен, прикладной сервис, адаптеры и воркер | [design-service-boundaries](skills/design-service-boundaries/SKILL.md) | [Прикладная операция публикации](skills/design-service-boundaries/examples/releases/application/services.py) и [варианты структуры проекта](skills/design-service-boundaries/references/layouts.md) |

## Установить в Codex

Если Git-маркетплейс `lev-skills` уже подключён, выполни в терминале обе команды.

```bash
codex plugin marketplace upgrade lev-skills
codex plugin add design@lev-skills
```

Для первой установки вместо первой команды используй `codex plugin marketplace add levkovalenko/my-skills`. Открой новую сессию. Другие плагины и глобальный файл инструкций не требуются.

## Проверить на своём проекте

> Проследи создание задачи от HTTP и от сообщения в очереди до записи в БД. Где два входа могут принять разные решения? Покажи владельца правила, минимальное изменение и тест. Пока не меняй код.

Пример ожидаемого разбора. HTTP проверяет допустимость версии до отправки задания, а воркер читает последнюю версию. Если между этими моментами версия изменилась, проверка теряет смысл. Передай идентификатор проверенной версии с командой и сверь его при фиксации результата. Смоделируй смену версии между чтением и записью.

Из папки плагина запусти оба примера.

```bash
python -B skills/design-domain-model/examples/test_package.py
python -B skills/design-service-boundaries/examples/releases/test_release.py
```
