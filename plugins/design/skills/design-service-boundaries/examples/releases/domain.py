"""Язык реестра моделей. Номер версии в рамках одной модели не переиспользуется."""
from dataclasses import dataclass, replace
from enum import Enum


class Rejected(Exception):
    """Публикация нарушает правило реестра."""


class State(str, Enum):
    CANDIDATE = "candidate"
    PUBLISHED = "published"
    WITHDRAWN = "withdrawn"


@dataclass(frozen=True)
class Version:
    model_id: str
    number: int

    def __post_init__(self) -> None:
        if not self.model_id.strip() or self.number < 1:
            raise ValueError("Invalid model version")


@dataclass(frozen=True)
class Evaluation:
    version: Version
    errors: int
    total: int

    def __post_init__(self) -> None:
        if self.total <= 0 or not 0 <= self.errors <= self.total:
            raise ValueError("Invalid evaluation counts")


@dataclass(frozen=True)
class Model:
    version: Version
    state: State

    def needs_publication(self) -> bool:
        if self.state == State.WITHDRAWN:
            raise Rejected("Model was withdrawn")
        return self.state == State.CANDIDATE

    def publish(self, report: Evaluation) -> "Model":
        if not self.needs_publication():
            return self
        check_release_policy(self.version, report)
        return replace(self, state=State.PUBLISHED)


def check_release_policy(version: Version, report: Evaluation) -> None:
    """Условие этого примера — на фиксированной выборке допустимо до 2% ошибок."""
    if report.version != version:
        raise Rejected("Report belongs to another model version")
    if report.errors * 100 > report.total * 2:
        raise Rejected("Error rate exceeds 2%")
