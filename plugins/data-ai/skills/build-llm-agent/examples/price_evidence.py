# /// script
# requires-python = ">=3.10"
# dependencies = ["pydantic>=2.7,<3"]
# ///
"""Модель предлагает ссылку. Приложение независимо проверяет её и берёт цену."""
import unittest
from collections.abc import Sequence
from dataclasses import dataclass
from datetime import date

from pydantic import BaseModel, ConfigDict, Field, ValidationError


class Citation(BaseModel):
    model_config = ConfigDict(strict=True, extra="forbid", frozen=True)
    revision: str = Field(min_length=1)
    page: int = Field(ge=1)
    row: int = Field(ge=1)


@dataclass(frozen=True)
class PriceRow:
    source: Citation
    sku: str
    unit: str
    start: date
    end: date | None
    price_kopecks: int


@dataclass(frozen=True)
class Verified:
    source: Citation
    price_kopecks: int


class NeedsReview(Exception):
    """Решение нельзя подтвердить автоматически."""


def verify_price(
    response: str,
    rows: Sequence[PriceRow],
    *,
    sku: str,
    unit: str,
    on: date | None,
) -> Verified:
    """rows — разрешённые записи одной согласованной версии набора документов."""
    if on is None:
        raise NeedsReview("unknown date")
    try:
        proposed = Citation.model_validate_json(response)
    except ValidationError as error:
        raise NeedsReview("invalid citation") from error

    matches = [
        row for row in rows
        if row.sku == sku and row.unit == unit
        and row.start <= on and (row.end is None or on < row.end)
    ]
    if not matches:
        raise NeedsReview("no applicable price")
    if len(matches) > 1:
        raise NeedsReview("conflicting rows")
    selected = matches[0]
    if selected.source != proposed:
        raise NeedsReview("unsupported citation")
    return Verified(selected.source, selected.price_kopecks)


class EvidenceTests(unittest.TestCase):
    def setUp(self) -> None:
        self.switch = date(2026, 2, 1)
        self.old = PriceRow(Citation(revision="v1", page=2, row=3), "A", "pc",
                            date(2026, 1, 1), self.switch, 100)
        self.new = PriceRow(Citation(revision="v2", page=1, row=3), "A", "pc",
                            self.switch, None, 120)
        self.rows = [self.new, self.old]
        self.response = self.new.source.model_dump_json()

    def test_switch_day_includes_new_revision(self) -> None:
        result = verify_price(self.response, self.rows, sku="A", unit="pc", on=self.switch)
        self.assertEqual(result, Verified(self.new.source, 120))

    def test_valid_json_can_cite_the_wrong_revision(self) -> None:
        with self.assertRaisesRegex(NeedsReview, "unsupported citation"):
            verify_price(self.old.source.model_dump_json(), self.rows,
                         sku="A", unit="pc", on=self.switch)

    def test_model_cannot_supply_a_price(self) -> None:
        response = '{"revision":"v2","page":1,"row":3,"price_kopecks":1}'
        with self.assertRaisesRegex(NeedsReview, "invalid citation"):
            verify_price(response, self.rows, sku="A", unit="pc", on=self.switch)

    def test_ambiguous_or_missing_evidence(self) -> None:
        for unit, day, rows, reason in [
            ("kg", self.switch, self.rows, "no applicable price"),
            ("pc", None, self.rows, "unknown date"),
            ("pc", self.switch, [*self.rows, self.new], "conflicting rows"),
        ]:
            with self.subTest(reason=reason), self.assertRaisesRegex(NeedsReview, reason):
                verify_price(self.response, rows, sku="A", unit=unit, on=day)


if __name__ == "__main__":
    unittest.main()
