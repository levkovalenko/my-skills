"""Границы после аутентификации, авторизации и разбора входных данных."""
from collections.abc import Callable
from dataclasses import dataclass
from http import HTTPStatus

from application.services import Changed, Missing, PublishModel
from domain import Model, Rejected, Version

Publish = Callable[[PublishModel], Model]


@dataclass(frozen=True)
class ReleaseRequested:
    artifact: str
    build: int


def post_publish(model_id: str, revision: int, publish: Publish) -> HTTPStatus:
    try:
        publish(PublishModel(Version(model_id, revision)))
    except Missing:
        return HTTPStatus.NOT_FOUND
    except Changed:
        return HTTPStatus.CONFLICT
    except Rejected:
        return HTTPStatus.UNPROCESSABLE_ENTITY
    return HTTPStatus.NO_CONTENT


def on_release_requested(event: ReleaseRequested, publish: Publish) -> Model:
    return publish(PublishModel(Version(event.artifact, event.build)))
