# /// script
# requires-python = ">=3.10"
# dependencies = ["fastapi>=0.115,<1", "httpx>=0.27,<0.29"]
# ///
"""Проверки постановки задания. Клиент внешнего оркестратора заменён."""
import unittest
from collections.abc import Awaitable, Callable
from unittest.mock import AsyncMock
from uuid import UUID

from fastapi import FastAPI, HTTPException
from httpx import ASGITransport, AsyncClient

Start = Callable[[str], Awaitable[None]]
JOB_ID = UUID("35ddaa16-5a35-45e8-a449-b572a01437f1")


class StartUnconfirmed(Exception):
    """После таймаута процесс мог быть принят оркестратором."""


async def submit(job_id: UUID, start: Start) -> str:
    workflow_id = f"report-{job_id}"
    try:
        await start(workflow_id)
    except TimeoutError as error:
        raise StartUnconfirmed(workflow_id) from error
    return workflow_id


def create_app(start: Start) -> FastAPI:
    app = FastAPI()

    @app.post("/jobs/{job_id}", status_code=202)
    async def accept(job_id: UUID) -> dict[str, str]:
        try:
            return {"workflow_id": await submit(job_id, start)}
        except StartUnconfirmed as error:
            raise HTTPException(status_code=504, detail="Start unconfirmed") from error

    return app


class SubmitUnitTests(unittest.IsolatedAsyncioTestCase):
    async def test_timeout_preserves_cause_and_does_not_retry(self) -> None:
        start = AsyncMock(side_effect=TimeoutError)
        with self.assertRaises(StartUnconfirmed) as caught:
            await submit(JOB_ID, start)
        self.assertIsInstance(caught.exception.__cause__, TimeoutError)
        start.assert_awaited_once_with(f"report-{JOB_ID}")


class RouterIntegrationTests(unittest.IsolatedAsyncioTestCase):
    async def test_ack_only_after_confirmation(self) -> None:
        start = AsyncMock(return_value=None)
        transport = ASGITransport(app=create_app(start))
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            response = await client.post(f"/jobs/{JOB_ID}")
        self.assertEqual(response.status_code, 202)
        self.assertEqual(response.json(), {"workflow_id": f"report-{JOB_ID}"})
        start.assert_awaited_once_with(f"report-{JOB_ID}")

    async def test_timeout_is_not_reported_as_accepted(self) -> None:
        start = AsyncMock(side_effect=TimeoutError)
        transport = ASGITransport(app=create_app(start))
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            response = await client.post(f"/jobs/{JOB_ID}")
        self.assertEqual(response.status_code, 504)
        self.assertEqual(response.json(), {"detail": "Start unconfirmed"})

    async def test_bad_request_never_reaches_workflow(self) -> None:
        start = AsyncMock()
        transport = ASGITransport(app=create_app(start))
        async with AsyncClient(transport=transport, base_url="http://test") as client:
            response = await client.post("/jobs/invalid")
        self.assertEqual(response.status_code, 422)
        start.assert_not_awaited()


if __name__ == "__main__":
    unittest.main()
