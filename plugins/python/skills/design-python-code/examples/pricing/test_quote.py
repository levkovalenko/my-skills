import unittest
from collections.abc import Mapping
from dataclasses import dataclass

from prices import Quote, line_total
from quote import quote


@dataclass(frozen=True)
class LocalPrices:
    revision: str
    entries: Mapping[str, int]

    def price_kopecks(self, sku: str) -> int | None:
        return self.entries.get(sku)


class PricingTests(unittest.TestCase):
    def test_amount_does_not_need_a_reader(self) -> None:
        self.assertEqual(line_total(125, 3), 375)
        with self.assertRaises(ValueError):
            line_total(-1, 3)

    def test_amount_and_revision_come_from_one_snapshot(self) -> None:
        revisions = iter([LocalPrices("r1", {"A": 125}), LocalPrices("r2", {"A": 250})])
        self.assertEqual(quote("A", 3, lambda: next(revisions)), Quote("r1", 375))
        self.assertEqual(next(revisions).revision, "r2")

    def test_free_is_distinct_from_missing(self) -> None:
        prices = LocalPrices("r3", {"A": 0})
        self.assertEqual(quote("A", 2, lambda: prices), Quote("r3", 0))
        with self.assertRaises(LookupError):
            quote("B", 2, lambda: prices)

    def test_reject_invalid_units_before_io(self) -> None:
        def unexpected_load() -> LocalPrices:
            raise AssertionError("Invalid input should not reach the catalog")

        for value in (True, "2", 0, -1, 2.5, None):
            with self.subTest(value=value), self.assertRaises(ValueError):
                quote("A", value, unexpected_load)


if __name__ == "__main__":
    unittest.main()
