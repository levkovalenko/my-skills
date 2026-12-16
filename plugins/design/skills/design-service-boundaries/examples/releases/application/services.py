"""Одна прикладная операция для HTTP и обработчика сообщений."""
from dataclasses import dataclass

from application.ports import LoadEvaluation, Models
from domain import Model, Version


class Changed(Exception):
    """Команда устарела. Нельзя автоматически применить её к новой версии."""


class Missing(Exception):
    """Модели нет в реестре."""


@dataclass(frozen=True)
class PublishModel:
    target: Version


def publish_model(
    command: PublishModel, *, models: Models, load_evaluation: LoadEvaluation
) -> Model:
    target = command.target
    current = models.get(target.model_id)
    if current is None:
        raise Missing(target.model_id)
    if current.version != target:
        raise Changed(target)
    if not current.needs_publication():
        return current

    report = load_evaluation(target)
    published = current.publish(report)
    if models.save_if_current(current, published):
        return published

    # Параллельная публикация той же версии уже дала желаемый результат.
    winner = models.get(target.model_id)
    if winner == published:
        return winner
    raise Changed(target)
