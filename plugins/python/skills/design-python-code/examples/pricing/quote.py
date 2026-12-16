"""Сценарий задаёт контракт чтения одной редакции прейскуранта."""
from collections.abc import Callable
from typing import Protocol

from prices import Quote, line_total, parse_units


class PriceList(Protocol):
    @property
    def revision(self) -> str: ...

    def price_kopecks(self, sku: str) -> int | None: ...


def quote(
    sku: str,
    raw_units: object,
    load_prices: Callable[[], PriceList],
) -> Quote:
    units = parse_units(raw_units)
    prices = load_prices()
    price = prices.price_kopecks(sku)
    if price is None:
        raise LookupError(sku)
    return Quote(prices.revision, line_total(price, units))
