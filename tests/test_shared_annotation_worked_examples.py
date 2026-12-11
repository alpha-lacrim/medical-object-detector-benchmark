"""Hand-calculated examples for the shared-reference FROC audit."""

import numpy as np

from src.meddet_benchmark.evaluation import ImagePrediction, ImageTarget, match_image
from src.stats.froc_annotation import (
    count_curve,
    deletion_endpoints,
    deletion_losses,
    deletion_sets,
)
from src.stats.transportability import build_froc_cache


def image_records(image_id, references, detections, scores):
    size = (100, 100)
    target = ImageTarget(image_id, size, references, np.zeros(len(references), dtype=int))
    prediction = ImagePrediction(
        image_id, size, detections, np.zeros(len(scores), dtype=int), scores
    )
    return prediction, target


def score_endpoints(predictions, targets, subsets, budgets):
    cache = build_froc_cache(predictions, targets, class_ids=(0,), floor=0, iou=0.5, cap=100)
    curve = count_curve(cache, np.ones(len(targets), dtype=int))
    trace = deletion_losses(predictions, targets, cache, floor=0, iou=0.5, cap=100, subsets=subsets)
    return deletion_endpoints(curve, trace, np.array(budgets))


def test_tied_score_and_iou_rematch_change_budget_feasibility():
    a, b, c = [0, 0, 10, 10], [4, 0, 14, 10], [40, 0, 50, 10]
    bridge = [2, 0, 12, 10]  # IoU 2/3 with both a and b
    prediction, target = image_records("one", [a, b, c], [bridge, b, c], [0.9, 0.9, 0.7])
    budgets = [0, 1, 2]
    before = match_image(prediction, target, score_threshold=0)
    assert [(m.prediction_index, m.target_index) for m in before.matches] == [
        (0, 0),
        (1, 1),
        (2, 2),
    ]
    _, without_a = image_records("one", [b, c], [bridge, b, c], [0.9, 0.9, 0.7])
    after = match_image(prediction, without_a, score_threshold=0)
    assert [(m.prediction_index, m.target_index) for m in after.matches] == [(0, 0), (2, 1)]
    # Rows are deletions of a, b, c. Each cell is the integer TP count.
    np.testing.assert_array_equal(
        score_endpoints([prediction], [target], deletion_sets(3, 1), budgets),
        [[0, 2, 2], [0, 2, 2], [2, 2, 2]],
    )
    # Rows are (a,b), (a,c), (b,c). Each edited set has one remaining reference.
    np.testing.assert_array_equal(
        score_endpoints([prediction], [target], deletion_sets(3, 2), budgets),
        [[0, 0, 1], [0, 1, 1], [0, 1, 1]],
    )


def test_two_images_can_lose_two_tp_bits_in_the_same_score_group():
    a, b = [0, 0, 10, 10], [30, 0, 40, 10]
    predictions, targets = zip(
        *(image_records(image_id, [a, b], [a, b], [0.9, 0.7]) for image_id in ("one", "two")),
        strict=True,
    )
    # Remove the two 0.9 hits, one from each image. Two FPs must enter
    # together before either remaining reference can be recovered.
    counts = score_endpoints(list(predictions), list(targets), np.array([[0, 2]]), [0, 1, 2])
    np.testing.assert_array_equal(counts, [[0, 0, 2]])


def test_shared_single_and_pair_deletions_with_identical_marginal_curves():
    a, b, c = [0, 0, 10, 10], [20, 0, 30, 10], [40, 0, 50, 10]
    scores = [0.9, 0.8, 0.7]
    forward, target = image_records("one", [a, b, c], [a, b, c], scores)
    swapped, _ = image_records("one", [a, b, c], [b, a, c], scores)
    for q, expected in ((1, [-0.5, 0.5, 0]), (2, [0, -1, 1])):
        subsets = deletion_sets(3, q)
        first = score_endpoints([forward], [target], subsets, [0, 1])
        second = score_endpoints([swapped], [target], subsets, [0, 1])
        differences = (first - second) / (3 - q)
        np.testing.assert_array_equal(differences[:, 0], expected)
        np.testing.assert_array_equal(differences[:, 1], np.zeros(3))
