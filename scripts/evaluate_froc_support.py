"""Replay the four paired candidate-support arms at the original FROC budgets."""

import argparse
import hashlib
from itertools import product
from pathlib import Path

import numpy as np

from src.analyze_external_failure import retained, same_predictions, select_indices
from src.evaluate_vindr_external import deserialize, read_gzip
from src.stats.run_statistics import load_coco_targets
from src.stats.run_vindr_statistics import read_json, read_yaml, require, write_csv
from src.stats.transportability import aligned_records, build_froc_cache


def checked(entry, data_root):
    path = Path(entry["path"])
    if path.parts[0] == "data":
        path = data_root.joinpath(*path.parts[1:])
    with path.open("rb") as stream:
        require(
            hashlib.file_digest(stream, "sha256").hexdigest() == entry["sha256"],
            f"Changed input: {path}",
        )
    return path


def full_cohort_upper_bounds(cache, full_images, full_references, budgets):
    """Grant the paired subset the complete cohort's integer FP allowance.

    All positive images are in the subset. Each possible cutoff therefore
    has the same TP count and at most as many FPs here as in the entire
    cohort. Unknown FPs on the remaining negatives can only reduce the
    achievable recall. Dropping FP-only score levels leaves its supremum
    unchanged. Compare integer counts to avoid FP/image rounding.
    """
    require(len(cache.image_ids) <= full_images, "Invalid full cohort size")
    require(full_references == int(cache.target_counts.sum()) > 0, "Missing reference objects")
    tp = np.r_[0, np.cumsum(cache.matched)[cache.score_ends]]
    fp = np.r_[0, np.cumsum(~cache.matched)[cache.score_ends]]
    allowed = np.floor(np.asarray(budgets) * full_images).astype(np.int64)
    return tp[np.searchsorted(fp, allowed, side="right") - 1] / full_references


def run(config_path, data_root):
    config = read_yaml(config_path)
    evidence = {item["path"]: item for item in read_json(config["diagnostic_summary"])["inputs"]}
    diagnostic = read_yaml(checked(evidence[config["diagnostic_config"]], data_root))
    protocol = read_yaml(checked(evidence[diagnostic["external_config"]], data_root))
    external = read_json(checked(evidence[config["external_runs"]], data_root))
    original_paths = {
        (r["metadata"]["detector"], r["metadata"]["seed"]): r["artifacts"][0]["path"]
        for r in external["runs"]
    }
    receipt = read_json(checked(evidence[config["collection"]], data_root))
    require(receipt["status"] == "complete", "Incomplete paired collection")
    targets, _ = load_coco_targets(
        checked(evidence[protocol["outputs"]["local_annotations"]], data_root)
    )
    selected = [targets[i] for i in select_indices(targets, diagnostic["selection"])]
    prepared = Path(diagnostic["outputs"]["private_root"], "prepared.json").as_posix()
    require(
        [t.image_id for t in selected]
        == read_json(checked(evidence[prepared], data_root))["image_ids"],
        "Diagnostic sample differs",
    )
    evaluation = protocol["evaluation"]
    budgets = evaluation["froc"]["fp_per_image_budgets"]
    detectors = protocol["models"]["detectors"]
    seeds = protocol["models"]["seeds"]
    arms = config["arms"]
    keys = [(r["detector"], r["seed"]) for r in receipt["runs"]]
    require(sorted(keys) == sorted(product(detectors, seeds)), "Incomplete checkpoint grid")
    require(
        len(original_paths) == len(external["runs"]) and set(original_paths) == set(keys),
        "Original checkpoint grid differs",
    )
    weights = np.ones(len(selected), dtype=np.int64)
    references = sum(len(t.labels) for t in selected)
    full_references = sum(len(t.labels) for t in targets)
    rows = []
    for checkpoint in receipt["runs"]:
        entry = checkpoint["artifact"]
        require(
            checkpoint["baseline_exact_replay"] and checkpoint["nested_retention_exact_replay"],
            "Baseline or nesting replay missing",
        )
        require(
            entry == evidence[entry["path"]], "Collection and diagnostic artifact receipts differ"
        )
        bundle = read_gzip(checked(entry, data_root))
        key = (checkpoint["detector"], checkpoint["seed"])
        original = deserialize(
            read_gzip(checked(evidence[original_paths[key]], data_root))["predictions"]
        )
        original, _ = aligned_records(original, targets)
        originals_by_id = {p.image_id: p for p in original}
        widest = deserialize(bundle["arms"]["expanded"])
        for arm in arms:
            settings = diagnostic["arms"][arm]
            predictions = deserialize(bundle["arms"][arm])
            for prediction, wide, target in zip(predictions, widest, selected, strict=True):
                require(prediction.image_id == target.image_id, "Arm membership or order differs")
                require(
                    same_predictions(
                        prediction, retained(wide, settings["floor"], settings["cap"])
                    ),
                    "Widest-arm reduction differs",
                )
                if arm == "baseline":
                    require(
                        same_predictions(prediction, originals_by_id[target.image_id]),
                        "Original baseline replay differs",
                    )
            cache = build_froc_cache(
                predictions,
                selected,
                class_ids=tuple(protocol["ontology"]["canonical_classes"]),
                floor=settings["floor"],
                cap=settings["cap"],
                iou=evaluation["matching_iou_threshold"],
            )
            recall, limited = cache.budgets(
                weights, budgets, evaluation["froc"]["numeric_tolerance"]
            )
            upper = full_cohort_upper_bounds(cache, len(targets), full_references, budgets)
            for b, value, flag, bound in zip(budgets, recall, limited, upper, strict=True):
                rows.append(
                    dict(
                        detector=checkpoint["detector"],
                        seed=checkpoint["seed"],
                        arm=arm,
                        floor=settings["floor"],
                        cap=settings["cap"],
                        budget=b,
                        images=len(selected),
                        references=references,
                        matched=round(value * references),
                        recall=value,
                        floor_limited=bool(flag),
                        full_cohort_upper=bound,
                    )
                )
    aggregates = []
    for detector, arm, budget in product(detectors, arms, budgets):
        group = [
            r for r in rows if (r["detector"], r["arm"], r["budget"]) == (detector, arm, budget)
        ]
        aggregates.append(
            dict(
                detector=detector,
                arm=arm,
                budget=budget,
                runs=len(group),
                images=len(selected),
                references=references,
                mean_matched=np.mean([r["matched"] for r in group]),
                mean_recall=np.mean([r["recall"] for r in group]),
                floor_limited_runs=sum(r["floor_limited"] for r in group),
                mean_full_cohort_upper=np.mean([r["full_cohort_upper"] for r in group]),
            )
        )
    output = Path(config["public_output"])
    output.mkdir(exist_ok=True, parents=True)
    write_csv(output / "per_run.csv", rows)
    write_csv(output / "summary.csv", aggregates)
    print(
        f"Verified {len(keys)} checkpoints, {len(selected)} images and {references} boxes. "
        f"Wrote {len(rows)} endpoints."
    )


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--config", type=Path, required=True)
    parser.add_argument(
        "--data-root", type=Path, default=Path("data"), help="Directory containing processed/"
    )
    args = parser.parse_args()
    run(args.config, args.data_root)
