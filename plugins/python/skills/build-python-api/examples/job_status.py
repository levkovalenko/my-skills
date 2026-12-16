# /// script
# requires-python = ">=3.10"
# dependencies = ["fastapi>=0.115,<1", "httpx>=0.27,<0.29"]
# ///
"""Минимальный HTTP-срез со счётчиком в SQLite и подменой аутентификации."""
import sqlite3
import unittest
from collections.abc import Callable
from contextlib import closing
from dataclasses import dataclass
from pathlib import Path
from tempfile import TemporaryDirectory

from fastapi import Depends, FastAPI, HTTPException
from httpx import ASGITransport, AsyncClient
from pydantic import BaseModel


class Status(BaseModel):
    state: str
    iterations: int


@dataclass(frozen=True)
class Jobs:
    database: Path

    def status(self, owner_id: int, job_id: int) -> Status | None:
        query = """
            SELECT j.state,
                   (SELECT COUNT(*) FROM iterations AS i
                    WHERE i.owner_id = j.owner_id AND i.job_id = j.id
                      AND i.number >= 0)
            FROM jobs AS j
            WHERE j.owner_id = ? AND j.id = ?
        """
        with closing(sqlite3.connect(self.database)) as db:
            row = db.execute(query, (owner_id, job_id)).fetchone()
        if row is None:
            return None
        return Status(state=row[0], iterations=row[1])


def create_app(jobs: Jobs, current_owner: Callable[[], int]) -> FastAPI:
    app = FastAPI()

    @app.get("/jobs/{job_id}")
    def get_status(job_id: int, owner_id: int = Depends(current_owner)) -> Status:
        result = jobs.status(owner_id, job_id)
        if result is None:
            raise HTTPException(status_code=404, detail="Job not found")
        return result

    return app


class StatusTests(unittest.IsolatedAsyncioTestCase):
    def setUp(self) -> None:
        tmp = TemporaryDirectory()
        self.addCleanup(tmp.cleanup)
        database = Path(tmp.name) / "jobs.db"
        with closing(sqlite3.connect(database)) as db, db:
            db.executescript("""
                CREATE TABLE jobs(owner_id INTEGER, id INTEGER, state TEXT NOT NULL,
                                  PRIMARY KEY(owner_id, id));
                CREATE TABLE iterations(owner_id INTEGER, job_id INTEGER, number INTEGER,
                                        payload BLOB, PRIMARY KEY(owner_id, job_id, number));
                INSERT INTO jobs VALUES (1, 7, 'done'), (1, 8, 'new'),
                                        (2, 7, 'done'), (2, 9, 'new');
                INSERT INTO iterations VALUES (1, 7, -1, NULL), (1, 7, 0, zeroblob(1000)),
                                              (2, 7, 0, NULL), (2, 7, 1, NULL);
            """)
        app = create_app(Jobs(database), current_owner=lambda: 1)
        self.client = AsyncClient(transport=ASGITransport(app=app), base_url="http://test")
        self.addAsyncCleanup(self.client.aclose)

    async def test_count_is_scoped_even_if_ids_collide(self) -> None:
        response = await self.client.get("/jobs/7?owner_id=2")
        self.assertEqual(response.status_code, 200)
        self.assertEqual(response.json(), {"state": "done", "iterations": 1})

    async def test_new_job_has_zero_iterations(self) -> None:
        response = await self.client.get("/jobs/8")
        self.assertEqual(response.json(), {"state": "new", "iterations": 0})

    async def test_other_owners_job_looks_absent(self) -> None:
        for job_id in (9, 404):
            with self.subTest(job_id=job_id):
                response = await self.client.get(f"/jobs/{job_id}")
                self.assertEqual(response.status_code, 404)


if __name__ == "__main__":
    unittest.main()
