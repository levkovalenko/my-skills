"""Матрица совместимости при переходе с целых секунд на миллисекунды."""
import unittest
from dataclasses import dataclass


@dataclass(frozen=True)
class Timeout:
    seconds: int | None
    milliseconds: int | None


def read_ms(row: Timeout) -> int:
    legacy_ms = None if row.seconds is None else row.seconds * 1000
    if row.milliseconds is None:
        if legacy_ms is None:
            raise ValueError("Missing timeout")
        return legacy_ms
    if legacy_ms is not None and legacy_ms != row.milliseconds:
        raise ValueError("Disagreeing representations")
    return row.milliseconds


def write_compatible(value_ms: int) -> Timeout:
    seconds, remainder = divmod(value_ms, 1000)
    if remainder:
        raise ValueError("Old readers require whole seconds")
    return Timeout(seconds, value_ms)


class CompatibilityTests(unittest.TestCase):
    def test_new_reader_accepts_legacy_and_new_records(self) -> None:
        self.assertEqual(read_ms(Timeout(2, None)), 2000)
        self.assertEqual(read_ms(Timeout(None, 250)), 250)

    def test_legacy_reader_can_still_use_dual_writes(self) -> None:
        for seconds in (0, 1, 120):
            row = write_compatible(seconds * 1000)
            self.assertEqual(row.seconds, seconds)
            self.assertEqual(read_ms(row), seconds * 1000)

    def test_rollback_boundary(self) -> None:
        with self.assertRaises(ValueError):
            write_compatible(250)

    def test_conflict_after_an_old_writer_must_be_visible(self) -> None:
        for row in (Timeout(3, 2000), Timeout(None, None)):
            with self.subTest(row=row), self.assertRaises(ValueError):
                read_ms(row)


if __name__ == "__main__":
    unittest.main()
