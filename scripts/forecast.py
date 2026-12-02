#!/usr/bin/env python3
"""Forecast aggregate unmarried-adult counts using a simple linear baseline.

This is an educational population-level analysis, not a person-matching or
individual decision system. See README.md for assumptions and limitations.
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

import pandas as pd
import statsmodels.api as sm

REQUIRED_COLUMNS = {"year", "region", "age_group", "unmarried_adults"}
GROUP_COLUMNS = ["region", "age_group"]


def parse_args() -> argparse.Namespace:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="CSV with aggregate yearly counts")
    parser.add_argument("--year", type=int, default=2026, help="Forecast year (default: 2026)")
    parser.add_argument("--output", type=Path, default=Path("forecast.csv"), help="Output CSV path")
    parser.add_argument(
        "--change-threshold",
        type=float,
        default=0.05,
        help="Relative point-forecast change from latest count for the material-change flag (default: 0.05)",
    )
    return parser.parse_args()


def load_data(path: Path) -> pd.DataFrame:
    data = pd.read_csv(path)
    missing = REQUIRED_COLUMNS - set(data.columns)
    if missing:
        raise ValueError(f"Missing required CSV column(s): {', '.join(sorted(missing))}")

    data = data[list(REQUIRED_COLUMNS)].copy()
    data["year"] = pd.to_numeric(data["year"], errors="coerce")
    data["unmarried_adults"] = pd.to_numeric(data["unmarried_adults"], errors="coerce")
    if data[["year", "unmarried_adults"]].isna().any().any():
        raise ValueError("year and unmarried_adults must contain numeric values")
    if (data["year"] % 1 != 0).any():
        raise ValueError("year values must be whole numbers")
    if (data["unmarried_adults"] < 0).any():
        raise ValueError("unmarried_adults counts cannot be negative")
    if data[GROUP_COLUMNS].isna().any().any():
        raise ValueError("region and age_group cannot be empty")
    if data.duplicated(GROUP_COLUMNS + ["year"]).any():
        raise ValueError("Each region/age_group/year combination must appear only once")

    data["year"] = data["year"].astype(int)
    return data.sort_values(GROUP_COLUMNS + ["year"])


def forecast_group(group: pd.DataFrame, forecast_year: int, threshold: float) -> dict:
    group = group.sort_values("year")
    if len(group) < 5:
        raise ValueError(
            f"At least 5 yearly observations are required for {group['region'].iloc[0]} / "
            f"{group['age_group'].iloc[0]} (found {len(group)})"
        )
    if forecast_year <= int(group["year"].max()):
        raise ValueError("Forecast year must be later than all observed years")

    x = group["year"].astype(float)
    y = group["unmarried_adults"].astype(float)
    model = sm.OLS(y, sm.add_constant(x)).fit()
    prediction = model.get_prediction(pd.DataFrame({"const": [1.0], "year": [float(forecast_year)]}))
    summary = prediction.summary_frame(alpha=0.05).iloc[0]

    latest_count = float(y.iloc[-1])
    point = float(summary["mean"])
    relative_change = (point - latest_count) / latest_count if latest_count else None
    p_value = float(model.pvalues["year"])
    has_material_trend = p_value < 0.05 and relative_change is not None and abs(relative_change) >= threshold

    return {
        "region": group["region"].iloc[0],
        "age_group": group["age_group"].iloc[0],
        "forecast_year": forecast_year,
        "observations": len(group),
        "latest_observation_year": int(group["year"].iloc[-1]),
        "latest_unmarried_adults": latest_count,
        "forecast_unmarried_adults": point,
        "prediction_interval_95_lower": float(summary["obs_ci_lower"]),
        "prediction_interval_95_upper": float(summary["obs_ci_upper"]),
        "estimated_change_from_latest_percent": None if relative_change is None else relative_change * 100,
        "estimated_linear_change_per_year": float(model.params["year"]),
        "trend_p_value": p_value,
        "trend_significant_at_0_05": p_value < 0.05,
        "material_change_threshold_percent": threshold * 100,
        "interpretation": (
            "trend_and_material_change_signal_detected"
            if has_material_trend
            else "no_clear_material_change_detected_not_proof_of_stability"
        ),
    }


def main() -> int:
    args = parse_args()
    if not 0 <= args.change_threshold <= 1:
        print("Error: --change-threshold must be between 0 and 1", file=sys.stderr)
        return 2

    try:
        data = load_data(args.input)
        rows = [
            forecast_group(group, args.year, args.change_threshold)
            for _, group in data.groupby(GROUP_COLUMNS, sort=True)
        ]
        result = pd.DataFrame(rows)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        result.to_csv(args.output, index=False)
    except (OSError, ValueError, KeyError) as error:
        print(f"Error: {error}", file=sys.stderr)
        return 2

    print(f"Wrote {len(result)} aggregate forecast(s) to {args.output}")
    print("Reminder: these are uncertain population-level estimates, not individual recommendations.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
