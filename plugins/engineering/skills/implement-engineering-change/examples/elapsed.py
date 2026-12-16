"""Воспроизведение ошибки после суток и проверка исправленного условия."""
import unittest
from datetime import datetime, timedelta, timezone


def expired(started_at: datetime, now: datetime, timeout: timedelta) -> bool:
    return now - started_at >= timeout


class ExpiryTests(unittest.TestCase):
    def setUp(self) -> None:
        self.start = datetime(2026, 1, 1, tzinfo=timezone.utc)

    def test_day_component_is_preserved(self) -> None:
        elapsed = timedelta(days=1, seconds=5)
        timeout = timedelta(hours=1)
        self.assertFalse(elapsed.seconds >= timeout.total_seconds())  # Старое условие.
        self.assertTrue(expired(self.start, self.start + elapsed, timeout))

    def test_exact_boundary_and_fractional_seconds(self) -> None:
        timeout = timedelta(milliseconds=250)
        deadline = self.start + timeout
        self.assertFalse(expired(self.start, deadline - timedelta(microseconds=1), timeout))
        self.assertTrue(expired(self.start, deadline, timeout))

    def test_future_start_is_not_expired(self) -> None:
        self.assertFalse(expired(self.start, self.start - timedelta(seconds=1), timedelta(hours=1)))


if __name__ == "__main__":
    unittest.main()
