from collections.abc import Callable
from typing import Protocol

from domain import Evaluation, Model, Version

LoadEvaluation = Callable[[Version], Evaluation]


class Models(Protocol):
    def get(self, model_id: str) -> Model | None: ...

    def save_if_current(self, before: Model, after: Model) -> bool:
        """Сохрани переход атомарно, если версия и состояние совпадают с before."""
        ...
