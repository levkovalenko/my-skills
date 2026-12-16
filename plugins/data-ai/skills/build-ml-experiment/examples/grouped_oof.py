# /// script
# requires-python = ">=3.10"
# dependencies = ["numpy>=1.26,<3", "scikit-learn>=1.4,<2"]
# ///
"""Сравнение на новых объектах. Метрика взвешивает строки одинаково."""
import unittest
from dataclasses import dataclass

import numpy as np
from numpy.typing import NDArray
from sklearn.dummy import DummyRegressor
from sklearn.linear_model import Ridge
from sklearn.metrics import mean_absolute_error
from sklearn.model_selection import GroupKFold, cross_val_predict
from sklearn.pipeline import make_pipeline
from sklearn.preprocessing import StandardScaler

FloatArray = NDArray[np.float64]


@dataclass(frozen=True)
class Predictions:
    fold: NDArray[np.int64]
    baseline: FloatArray
    candidate: FloatArray


def evaluate(
    x: FloatArray, y: FloatArray, group: NDArray[np.int64], folds: int = 3
) -> Predictions:
    if group.ndim != 1 or x.ndim != 2 or y.shape != group.shape or len(x) != len(y):
        raise ValueError("Expected features, target and group for the same rows")
    if not 2 <= folds <= np.unique(group).size:
        raise ValueError("Need at least one group per validation fold")

    splits = list(GroupKFold(n_splits=folds).split(x, y, groups=group))
    fold_id = np.full(len(y), -1, dtype=np.int64)
    for index, (_, valid) in enumerate(splits):
        fold_id[valid] = index

    model = make_pipeline(StandardScaler(), Ridge(alpha=1.0))
    baseline = cross_val_predict(DummyRegressor(strategy="mean"), x, y, cv=splits)
    candidate = cross_val_predict(model, x, y, cv=splits)
    return Predictions(fold_id, baseline, candidate)


class GroupTests(unittest.TestCase):
    def setUp(self) -> None:
        self.group = np.repeat(np.arange(6, dtype=np.int64), 2)
        self.x = np.arange(12, dtype=np.float64).reshape(-1, 1)
        self.y = 2 * self.x[:, 0] + 3

    def test_group_integrity_and_baseline(self) -> None:
        result = evaluate(self.x, self.y, self.group)
        self.assertEqual(set(result.fold), {0, 1, 2})
        for group_id in np.unique(self.group):
            self.assertEqual(len(set(result.fold[self.group == group_id])), 1)
        for fold in range(3):
            valid = result.fold == fold
            np.testing.assert_allclose(result.baseline[valid], self.y[~valid].mean())
        self.assertLess(
            mean_absolute_error(self.y, result.candidate),
            mean_absolute_error(self.y, result.baseline),
        )

    def test_holdout_cannot_change_training(self) -> None:
        original = evaluate(self.x, self.y, self.group)
        same_fold = original.fold == original.fold[0]
        x, y = self.x.copy(), self.y.copy()
        y[same_fold] += 1_000
        x[0, 0] += 1_000
        rerun = evaluate(x, y, self.group)
        same_fold[0] = False  # Исключаем строку с изменённым входом модели.
        np.testing.assert_allclose(rerun.candidate[same_fold], original.candidate[same_fold])

    def test_too_few_groups(self) -> None:
        with self.assertRaises(ValueError):
            evaluate(self.x, self.y, self.group, folds=7)


if __name__ == "__main__":
    unittest.main()
