"""Запуск из каталога скилла: python -B examples/releases/test_release.py"""
import sqlite3
import unittest
from contextlib import closing
from functools import partial
from http import HTTPStatus
from pathlib import Path
from tempfile import TemporaryDirectory

from application.ports import LoadEvaluation
from application.services import Changed, publish_model
from domain import Evaluation, Model, Rejected, State, Version
from entrypoints import Publish, ReleaseRequested, on_release_requested, post_publish
from infrastructure import SQLiteModels, from_quality_service


def evaluate(version: Version) -> Evaluation:
    return Evaluation(version, errors=2, total=100)


class PolicyTests(unittest.TestCase):
    def test_limit_is_inclusive(self) -> None:
        version = Version("ranking", 7)
        candidate = Model(version, State.CANDIDATE)
        self.assertEqual(candidate.publish(evaluate(version)).state, State.PUBLISHED)
        with self.assertRaises(Rejected):
            candidate.publish(Evaluation(version, errors=2, total=99))
        self.assertEqual(candidate.state, State.CANDIDATE)

    def test_adapter_rejects_invalid_counts(self) -> None:
        for value in (True, "1", -1, 101):
            with self.subTest(value=value), self.assertRaises(ValueError):
                from_quality_service(
                    {"artifact": "ranking", "build": 7, "failed": value, "checked": 100}
                )


class ReleaseTests(unittest.TestCase):
    def setUp(self) -> None:
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        self.db = Path(tmp.name) / "registry.sqlite"
        self.models = SQLiteModels(self.db)
        self.event = ReleaseRequested("ranking", 7)
        with closing(sqlite3.connect(self.db)) as db, db:
            db.execute(
                """CREATE TABLE models (
                    id TEXT PRIMARY KEY, revision INTEGER NOT NULL, state TEXT NOT NULL
                )"""
            )
            db.execute("INSERT INTO models VALUES ('ranking', 7, 'candidate')")

    def bind(self, loader: LoadEvaluation) -> Publish:
        return partial(publish_model, models=self.models, load_evaluation=loader)

    def test_http_and_worker_share_one_transition(self) -> None:
        calls: list[Version] = []

        def load(version: Version) -> Evaluation:
            calls.append(version)
            return evaluate(version)

        publish = self.bind(load)
        self.assertEqual(post_publish("ranking", 7, publish), HTTPStatus.NO_CONTENT)
        self.assertEqual(on_release_requested(self.event, publish).state, State.PUBLISHED)
        self.assertEqual(calls, [Version("ranking", 7)])
        self.assertEqual(post_publish("ranking", 6, publish), HTTPStatus.CONFLICT)
        self.assertEqual(post_publish("absent", 1, publish), HTTPStatus.NOT_FOUND)

    def test_wrong_report_is_rejected_at_both_entrypoints(self) -> None:
        def wrong_report(_: Version) -> Evaluation:
            return from_quality_service(
                {"artifact": "other", "build": 7, "failed": 0, "checked": 100}
            )

        publish = self.bind(wrong_report)
        self.assertEqual(post_publish("ranking", 7, publish), HTTPStatus.UNPROCESSABLE_ENTITY)
        with self.assertRaises(Rejected):
            on_release_requested(self.event, publish)
        self.assertEqual(self.models.get("ranking"), Model(Version("ranking", 7), State.CANDIDATE))

    def test_new_build_arrives_while_loading_report(self) -> None:
        def supersede(version: Version) -> Evaluation:
            with closing(sqlite3.connect(self.db)) as other, other:
                other.execute("UPDATE models SET revision = 8 WHERE id = 'ranking'")
            return evaluate(version)

        with self.assertRaises(Changed):
            on_release_requested(self.event, self.bind(supersede))
        self.assertEqual(self.models.get("ranking"), Model(Version("ranking", 8), State.CANDIDATE))

    def test_concurrent_publication_of_same_version_is_success(self) -> None:
        def publish_elsewhere(version: Version) -> Evaluation:
            on_release_requested(self.event, self.bind(evaluate))
            return evaluate(version)

        self.assertEqual(post_publish("ranking", 7, self.bind(publish_elsewhere)), HTTPStatus.NO_CONTENT)

    def test_withdrawal_wins_over_pending_publication(self) -> None:
        def withdraw(version: Version) -> Evaluation:
            with closing(sqlite3.connect(self.db)) as other, other:
                other.execute("UPDATE models SET state = 'withdrawn' WHERE id = 'ranking'")
            return evaluate(version)

        self.assertEqual(post_publish("ranking", 7, self.bind(withdraw)), HTTPStatus.CONFLICT)
        self.assertEqual(post_publish("ranking", 7, self.bind(evaluate)), HTTPStatus.UNPROCESSABLE_ENTITY)
        self.assertEqual(self.models.get("ranking"), Model(Version("ranking", 7), State.WITHDRAWN))

    def test_timeout_keeps_candidate_available_for_retry(self) -> None:
        def unavailable(_: Version) -> Evaluation:
            raise TimeoutError

        with self.assertRaises(TimeoutError):
            on_release_requested(self.event, self.bind(unavailable))
        self.assertEqual(self.models.get("ranking"), Model(Version("ranking", 7), State.CANDIDATE))


if __name__ == "__main__":
    unittest.main()
