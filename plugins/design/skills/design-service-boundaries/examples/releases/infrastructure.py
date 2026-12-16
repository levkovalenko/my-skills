"""Два адаптера. SQL и названия полей внешней системы остаются здесь."""
import sqlite3
from collections.abc import Mapping
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path

from domain import Evaluation, Model, State, Version


def from_quality_service(payload: Mapping[str, object]) -> Evaluation:
    def integer(key: str) -> int:
        value = payload.get(key)
        if isinstance(value, bool) or not isinstance(value, int):
            raise ValueError(f"Expected an integer in {key}")
        return value

    key = payload.get("artifact")
    if not isinstance(key, str):
        raise ValueError("Expected artifact identifier")
    # Идентификатор берём из ответа. Подстановка данных запроса скроет чужой отчёт.
    return Evaluation(
        Version(key, integer("build")),
        errors=integer("failed"),
        total=integer("checked"),
    )


@dataclass(frozen=True)
class SQLiteModels:
    database: Path

    def get(self, model_id: str) -> Model | None:
        with closing(sqlite3.connect(self.database)) as db:
            row = db.execute(
                "SELECT revision, state FROM models WHERE id = ?", (model_id,)
            ).fetchone()
        if row is None:
            return None
        return Model(Version(model_id, row[0]), State(row[1]))

    def save_if_current(self, before: Model, after: Model) -> bool:
        if after.version != before.version:
            raise ValueError("Transition must preserve version")
        with closing(sqlite3.connect(self.database)) as db, db:
            updated = db.execute(
                """UPDATE models SET state = ?
                   WHERE id = ? AND revision = ? AND state = ?""",
                (
                    after.state.value,
                    before.version.model_id,
                    before.version.number,
                    before.state.value,
                ),
            ).rowcount
        return updated == 1
