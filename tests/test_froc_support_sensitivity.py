"""The positive-image census bounds FROC with unobserved negative-image outputs."""

import numpy as np
import pytest

from scripts.evaluate_froc_support import full_cohort_upper_bounds
from src.stats.transportability import FrocCache


def test_positive_census_upper_bound_includes_whole_ties_and_reject_all():
    # One positive image has a leading FP, two tied detections (TP, FP), then
    # a TP. Give the subset the full four-image allowance at each budget.
    cache = FrocCache(
        ("positive", "negative"),
        np.array([2, 0]),
        np.array([0.9, 0.8, 0.8, 0.5]),
        np.zeros(4, dtype=int),
        np.array([False, True, False, True]),
        np.array([0, 2, 3]),
    )
    np.testing.assert_array_equal(full_cohort_upper_bounds(cache, 4, 2, [0, 0.25, 0.5]), [0, 0, 1])
    # One more leading FP on an omitted negative makes the 2-FP budget
    # insufficient for the tied group; the bound may be strictly optimistic.
    full = FrocCache(
        ("positive", "negative", "omitted1", "omitted2"),
        np.array([2, 0, 0, 0]),
        np.array([0.95, 0.9, 0.8, 0.8, 0.5]),
        np.array([2, 0, 0, 0, 0]),
        np.array([False, False, True, False, True]),
        np.array([0, 1, 3, 4]),
    )
    observed, _ = full.budgets(np.ones(4, dtype=int), [0, 0.25, 0.5], 0)
    np.testing.assert_array_equal(observed, [0, 0, 0])
    with pytest.raises(ValueError, match="Missing reference objects"):
        full_cohort_upper_bounds(cache, 4, 3, [0.25])
