"""Расчёт в копейках. Число единиц в заказе всегда целое."""
from dataclasses import dataclass


@dataclass(frozen=True)
class Quote:
    revision: str
    total_kopecks: int


def parse_units(value: object) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or value <= 0:
        raise ValueError("Expected a positive whole number of units")
    return value


def line_total(unit_price_kopecks: int, units: int) -> int:
    if unit_price_kopecks < 0 or units <= 0:
        raise ValueError("Invalid price or quantity")
    return unit_price_kopecks * units
