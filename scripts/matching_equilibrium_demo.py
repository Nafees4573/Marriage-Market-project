#!/usr/bin/env python3
"""Illustrative aggregate two-sided matching equilibrium scenarios.

This is a transparent teaching toy, NOT an empirically estimated forecast or a
structural model of India's marriage market. It uses no individual-level data.
Its assumptions are deliberately simple; see README in this script and the
companion HTML page for limitations.

Example:
  python scripts/matching_equilibrium_demo.py --side-a 100000 --side-b 95000 \
      --search-efficiency 0.00002 --ai-lift 0.15 --output outputs/matching_scenarios.csv
"""
from __future__ import annotations

import argparse
import csv
import math
from pathlib import Path


def matching_equilibrium(supply_a: float, supply_b: float, efficiency: float,
                         ai_access: float, ai_lift: float, surplus_per_match: float) -> dict:
    """Return a stylized equilibrium under a capped Poisson matching function.

    Raw matches = min(Sa,Sb) * (1 - exp(-efficiency * effective_access * max(Sa,Sb))).
    The min-side cap enforces market clearing: no side can match more people
    than its available aggregate supply. effective_access = 1 + ai_lift*ai_access.
    AI is a scenario parameter, not a causal estimate.
    """
    if supply_a < 0 or supply_b < 0:
        raise ValueError("Aggregate supplies cannot be negative")
    if efficiency < 0 or ai_lift < 0 or surplus_per_match < 0:
        raise ValueError("Efficiency, AI lift, and surplus must be non-negative")
    if not 0 <= ai_access <= 1:
        raise ValueError("AI access must be between 0 and 1")
    smaller, larger = min(supply_a, supply_b), max(supply_a, supply_b)
    effective_access = 1.0 + ai_lift * ai_access
    match_fraction_of_smaller_side = 1.0 - math.exp(-efficiency * effective_access * larger)
    matches = min(smaller, smaller * match_fraction_of_smaller_side)
    return {
        "supply_side_a": supply_a,
        "supply_side_b": supply_b,
        "ai_access_index": ai_access,
        "effective_search_access": effective_access,
        "equilibrium_matches_toy_model": matches,
        "unmatched_side_a": supply_a - matches,
        "unmatched_side_b": supply_b - matches,
        "match_rate_side_a": matches / supply_a if supply_a else 0.0,
        "match_rate_side_b": matches / supply_b if supply_b else 0.0,
        "assumed_surplus_per_match": surplus_per_match,
        "aggregate_surplus_toy_units": matches * surplus_per_match,
        "interpretation": "illustrative scenario only; not a forecast or causal AI effect",
    }


def main() -> int:
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument("--side-a", type=float, default=100_000, help="Hypothetical aggregate supply for side A")
    p.add_argument("--side-b", type=float, default=95_000, help="Hypothetical aggregate supply for side B")
    p.add_argument("--search-efficiency", type=float, default=0.00002, help="Toy matching-function parameter")
    p.add_argument("--ai-lift", type=float, default=0.15, help="Assumed search-access change if AI access index is 1")
    p.add_argument("--surplus-per-match", type=float, default=1.0, help="Arbitrary surplus units per match")
    p.add_argument("--output", type=Path, default=Path("matching_equilibrium_scenarios.csv"))
    args = p.parse_args()
    try:
        no_ai = matching_equilibrium(args.side_a, args.side_b, args.search_efficiency, 0, args.ai_lift, args.surplus_per_match)
        ai_scenario = matching_equilibrium(args.side_a, args.side_b, args.search_efficiency, 1, args.ai_lift, args.surplus_per_match)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        with args.output.open("w", newline="", encoding="utf-8") as f:
            writer = csv.DictWriter(f, fieldnames=["scenario", *no_ai.keys()])
            writer.writeheader()
            for name, row in [("baseline_no_ai_assumption", no_ai), ("hypothetical_ai_access_assumption", ai_scenario)]:
                writer.writerow({"scenario": name, **row})
    except (OSError, ValueError) as exc:
        p.error(str(exc))
    print(f"Wrote illustrative scenarios to {args.output}")
    print("Do not interpret the AI scenario difference as an estimated causal effect or a real 2026 forecast.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
