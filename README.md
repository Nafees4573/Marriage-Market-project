# Marriage-market aggregate trend forecast (2026)

This repository contains a small, reproducible statistical prototype for **aggregate demographic trend analysis**. It forecasts the number of unmarried adults in a region/age group from historical, aggregated annual counts and reports a 95% prediction interval and a test of the historical linear trend.

## Important interpretation

- This is a statistical baseline, **not an AI system that chooses or ranks people**.
- It is for population-level research only. It must not be used to score, rank, exclude, or make decisions about individuals or couples.
- The included dataset is entirely **synthetic demonstration data**, not a real-world estimate.
- A non-significant trend is not proof that the market is stable. A significant trend does not establish cause, predict relationship outcomes, or mean the change is important.
- A straight-line model is a simple baseline. Real forecasts require representative data, appropriate demographic assumptions, validation against held-out years, and uncertainty analysis. Results may change substantially with migration, policy, economic conditions, or data definitions.

## Requirements

Python 3.10+ recommended.

```bash
python -m pip install -r requirements.txt
```

## Input data

CSV columns required:

| Column | Meaning |
|---|---|
| `year` | Observation year (integer) |
| `region` | Region label |
| `age_group` | Age-band label |
| `unmarried_adults` | Aggregated count, non-negative integer |

Use consistent definitions across years, and do not provide names, contact details, or person-level records. The included sample has five synthetic annual observations per group.

## Run the forecast

```bash
python scripts/forecast.py --input data/sample_aggregate_counts.csv --year 2026 --output forecasts_2026.csv
```

Replace the sample file with a properly sourced aggregate dataset. The output contains the point forecast, 95% prediction interval, estimated yearly trend, p-value for the trend, and a cautious rule-based summary. The 5% material-change threshold is configurable using `--change-threshold` and is a demonstration choice, not a universal definition of stability.

## What “stable” means here

The script only reports whether it found a statistically detectable linear trend and whether the point forecast differs from the latest observed count by at least the chosen threshold. It labels all other cases “no clear material change detected”; **that is not evidence that the underlying population or social conditions are truly stable**. Inspect the prediction interval and validate the model before drawing conclusions.

## Responsible use

Use lawful, representative, appropriately aggregated data; document its source and limitations; check privacy and subgroup impacts; and have domain experts review interpretations. Do not infer an individual's desirability, compatibility, or future behavior from demographic aggregates.
