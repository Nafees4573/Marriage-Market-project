#!/usr/bin/env python3
"""Privacy-conscious descriptive analysis for marriage-profile CSV files.

This script summarizes age at marriage and optional height, reports field
missingness, and emits gender counts only when each displayed group meets the
minimum cell size. It does NOT analyze or publish religion, caste, language,
profession, or location associations, score people, or predict matches.

Run on a local file (the personal records are not included in this repository):
  python scripts/analyze_marriage_profiles.py --input /path/to/your_profiles.csv \
      --output outputs/profile_summary.json

Run against the clearly synthetic example dataset:
  python scripts/analyze_marriage_profiles.py --input data/synthetic_profile_demo.csv
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

import pandas as pd

HEIGHT_RE = re.compile(r"^\s*(\d{1,2})\s*'\s*(\d{1,2})\s*(?:\"|in)?\s*$")
REQUIRED = {"age_of_marriage"}
SENSITIVE_FIELDS = {"religion", "caste", "mother_tongue", "location", "country", "profession"}


def parse_height(value: Any) -> float | None:
    """Convert values such as 5'4\" to inches; return None for blank/invalid."""
    if pd.isna(value) or not str(value).strip():
        return None
    match = HEIGHT_RE.match(str(value))
    if not match:
        return None
    feet, inches = map(int, match.groups())
    if inches >= 12 or feet > 8:
        return None
    return float(feet * 12 + inches)


def safe_counts(series: pd.Series, minimum: int) -> dict[str, int]:
    counts = series.dropna().astype(str).str.strip()
    counts = counts[counts.ne("")].value_counts()
    return {str(k): int(v) for k, v in sorted(counts.items()) if v >= minimum}


def build_summary(df: pd.DataFrame, min_cell: int) -> dict[str, Any]:
    missing = REQUIRED - set(df.columns)
    if missing:
        raise ValueError(f"Missing required column(s): {', '.join(sorted(missing))}")

    age = pd.to_numeric(df["age_of_marriage"], errors="coerce")
    age = age[age.between(18, 100)]
    if age.empty:
        raise ValueError("No valid age_of_marriage observations (expected numeric ages 18–100)")

    summary: dict[str, Any] = {
        "notice": "Descriptive statistics for a supplied profile sample only; not population estimates or forecasts.",
        "records_in_input": int(len(df)),
        "valid_age_observations": int(age.count()),
        "age_of_marriage_years": {
            "mean": round(float(age.mean()), 2),
            "median": round(float(age.median()), 2),
            "standard_deviation": round(float(age.std(ddof=1)), 2) if age.count() > 1 else None,
            "minimum": int(age.min()),
            "maximum": int(age.max()),
            "quantiles_25_75": [round(float(age.quantile(.25)), 2), round(float(age.quantile(.75)), 2)],
        },
        "missingness_percent": {
            str(column): round(float(df[column].isna().mean() * 100), 1)
            for column in df.columns if column not in {"id"}
        },
        "suppression_threshold": min_cell,
        "gender_counts_suppressed_below_threshold": {},
        "height_inches_overall": None,
        "sensitive_attributes": "Religion, caste, language, profession, and location are not used to rank, predict, or compare individuals.",
    }

    if "gender" in df.columns:
        observed = df["gender"].dropna().astype(str).str.strip()
        observed = observed[observed.ne("")]
        raw_counts = observed.value_counts()
        summary["gender_counts_suppressed_below_threshold"] = {
            str(k): int(v) for k, v in sorted(raw_counts.items()) if v >= min_cell
        }
        summary["gender_count_cells_suppressed"] = int((raw_counts < min_cell).sum())

    if "height" in df.columns:
        heights = pd.Series(df["height"].map(parse_height)).dropna()
        if not heights.empty:
            summary["height_inches_overall"] = {
                "valid_observations": int(heights.count()),
                "mean": round(float(heights.mean()), 2),
                "median": round(float(heights.median()), 2),
                "minimum": int(heights.min()),
                "maximum": int(heights.max()),
            }

    return summary


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--input", type=Path, required=True, help="Local CSV file; raw records are not uploaded")
    parser.add_argument("--output", type=Path, default=Path("outputs/profile_summary.json"))
    parser.add_argument("--min-cell", type=int, default=5, help="Suppress displayed gender groups smaller than this")
    args = parser.parse_args()
    if args.min_cell < 2:
        parser.error("--min-cell must be at least 2")
    try:
        df = pd.read_csv(args.input, dtype={"id": "string"})
        result = build_summary(df, args.min_cell)
        args.output.parent.mkdir(parents=True, exist_ok=True)
        args.output.write_text(json.dumps(result, indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
    except (OSError, pd.errors.ParserError, ValueError) as exc:
        print(f"Error: {exc}", file=sys.stderr)
        return 2
    print(json.dumps(result, indent=2, ensure_ascii=False))
    print("\nRaw profile rows were not written to the output. Review privacy and consent before using any real data.")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
