"""Две попытки могут посчитать результат. Опубликовать его может только текущая."""
import sqlite3
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Attempt:
    job_id: str
    number: int


def claim(db: sqlite3.Connection, job_id: str, now: int, ttl: int) -> Attempt | None:
    if ttl <= 0:
        raise ValueError("Lease must be positive")
    with db:
        row = db.execute(
            """
            UPDATE jobs SET attempt = attempt + 1, expires_at = ?
            WHERE id = ? AND result IS NULL AND expires_at <= ?
            RETURNING attempt
            """,
            (now + ttl, job_id, now),
        ).fetchone()
    return Attempt(job_id, row[0]) if row else None


def publish(db: sqlite3.Connection, ticket: Attempt, result: str, now: int) -> bool:
    with db:
        changed = db.execute(
            """
            UPDATE jobs SET result = ?
            WHERE id = ? AND attempt = ? AND expires_at > ? AND result IS NULL
            """,
            (result, ticket.job_id, ticket.number, now),
        ).rowcount
    return changed == 1


class WorkerTests(unittest.TestCase):
    def setUp(self) -> None:
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.executescript("""
            CREATE TABLE jobs(id TEXT PRIMARY KEY, attempt INTEGER NOT NULL DEFAULT 0,
                              expires_at INTEGER NOT NULL DEFAULT 0, result TEXT);
            INSERT INTO jobs(id) VALUES ('doc-v1'), ('doc-v2');
        """)

    def test_expired_worker_cannot_overwrite_a_retry(self) -> None:
        first = claim(self.db, "doc-v1", now=10, ttl=5)
        self.assertIsNone(claim(self.db, "doc-v1", now=14, ttl=5))
        second = claim(self.db, "doc-v1", now=15, ttl=5)
        if first is None or second is None:
            self.fail("Both attempts must acquire the job in turn")
        self.assertFalse(publish(self.db, first, "old", now=16))
        self.assertTrue(publish(self.db, second, "new", now=17))
        self.assertFalse(publish(self.db, second, "duplicate", now=18))
        self.assertIsNone(claim(self.db, "doc-v1", now=21, ttl=5))
        self.assertIsNotNone(claim(self.db, "doc-v2", now=21, ttl=5))
        row = self.db.execute("SELECT result FROM jobs WHERE id = 'doc-v1'").fetchone()
        self.assertEqual(row, ("new",))

    def test_expiry_alone_revokes_publication_rights(self) -> None:
        ticket = claim(self.db, "doc-v1", now=10, ttl=5)
        if ticket is None:
            self.fail("Expected an available job")
        self.assertFalse(publish(self.db, ticket, "late", now=15))


if __name__ == "__main__":
    unittest.main()
