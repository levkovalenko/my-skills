# /// script
# requires-python = ">=3.10"
# dependencies = ["pandas>=2.2,<4"]
# ///
"""Доля всех клиентов с хотя бы одним успешным событием за полный период."""
import unittest

import pandas as pd
from pandas.api.types import is_bool_dtype


def customer_share(customers: pd.DataFrame, events: pd.DataFrame) -> float | None:
    population = customers[["customer_id"]]
    if population["customer_id"].isna().any() or events["customer_id"].isna().any():
        raise ValueError("Missing customer id")
    if not is_bool_dtype(events["success"]) or events["success"].isna().any():
        raise ValueError("Expected known boolean outcomes")
    if not events["customer_id"].isin(population["customer_id"]).all():
        raise ValueError("Event outside the requested population")

    by_customer = events.groupby("customer_id", observed=True)["success"].any()
    joined = population.join(by_customer, on="customer_id", how="left", validate="1:1")
    if joined.empty:
        return None
    return float(joined["success"].eq(True).fillna(False).mean())


class ShareTests(unittest.TestCase):
    def setUp(self) -> None:
        self.customers = pd.DataFrame({"customer_id": ["A", "B"]}, index=[10, 4])
        self.events = pd.DataFrame({
            "customer_id": ["A", "A", "A", "B"],
            "success": [True, True, True, False],
        })

    def test_weight_each_customer_once(self) -> None:
        self.assertEqual(self.events["success"].mean(), 0.75)
        self.assertEqual(customer_share(self.customers, self.events.iloc[::-1]), 0.5)

    def test_no_events_is_zero_only_for_complete_log(self) -> None:
        self.assertEqual(customer_share(self.customers, self.events.iloc[:3]), 0.5)
        self.assertEqual(customer_share(self.customers, self.events.iloc[:0]), 0)
        self.assertIsNone(customer_share(self.customers.iloc[:0], self.events.iloc[:0]))

    def test_duplicated_population_is_an_error(self) -> None:
        with self.assertRaises(pd.errors.MergeError):
            customer_share(pd.concat([self.customers, self.customers]), self.events)

    def test_unknown_is_not_a_failure(self) -> None:
        events = self.events.astype({"success": "boolean"})
        events.loc[0, "success"] = pd.NA
        with self.assertRaises(ValueError):
            customer_share(self.customers, events)

    def test_orphan_event_is_an_error(self) -> None:
        with self.assertRaises(ValueError):
            customer_share(self.customers.iloc[:1], self.events)


if __name__ == "__main__":
    unittest.main()
