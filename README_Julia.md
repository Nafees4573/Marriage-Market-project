# Marriage-Market Matching Equilibrium Demo — Julia

## Purpose

`matching_equilibrium_demo.jl` is a standalone Julia counterpart to the Python aggregate matching scenario script. It is a **teaching toy**, not a calibrated model or empirical 2026 forecast.

The Julia script:

- accepts hypothetical aggregate supplies for two sides;
- applies a capped Poisson-style matching function;
- compares baseline and hypothetical AI-search-access scenarios;
- reports toy matches, unmatched counts, match rates, and assumed surplus;
- writes one CSV file with two scenario rows.

It does not implement preferences, bargaining, caste or income sorting, dowry, fertility dynamics, legal rules, a goods market, or a full general-equilibrium model.

## Run

```bash
julia scripts/matching_equilibrium_demo.jl \
  --side-a 100000 \
  --side-b 95000 \
  --search-efficiency 0.00002 \
  --ai-lift 0.15 \
  --surplus-per-match 1.0 \
  --output outputs/matching_equilibrium_scenarios_julia.csv
```

Display help:

```bash
julia scripts/matching_equilibrium_demo.jl --help
```

## Model

For hypothetical aggregate supplies `S_A` and `S_B`, smaller side `S_min`, and larger side `S_max`, the script calculates:

```text
M(a) = S_min × [1 − exp(−κ × (1 + λa) × S_max)]
```

where:

- `κ` is a user-specified search-efficiency parameter;
- `λ` is an assumed AI search-access lift;
- `a = 0` is the baseline scenario;
- `a = 1` is the hypothetical full-AI-access scenario.

The cap from `S_min` is imposed because one aggregate side cannot yield more matches than available participants. The model is entirely hypothetical.

## Interpretation

- `m(a)` is a mathematical scenario result, not an estimated match count.
- The difference between the AI and baseline rows is not a causal effect.
- Match counts and surplus units do not measure autonomy, consent, relationship quality, social welfare, or equality.
- For research use, replace the stylized function with a documented, validated model and representative privacy-protected aggregate data.
