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







README.md
💍 Matrimonial Search Frictions & Causal Identification
This repository provides a unified structural and empirical treatment of South Asian marriage markets under Transferable Utility (TU) and Asymmetric Information, integrating classical game-theoretic matching models with robust causal inference pipelines.

🧬 Variable Registry
Variable Name	Data Type	Specification	Description
husband_id / wife_id	Integer	Entity Index	Unique identifiers for matched partners in the bipartite assignment matrix.
husband_capability / wife_capability	Float ( 𝑄 )	Latent Quality	Continuous, unobserved capability scores (academic merit, physical fitness, or intelligence).
caste_mismatch	Binary (0/1)	Traditional Hurdle	Social proxy signal bottleneck; equals  1  if matching across distinct caste groups,  0  otherwise.
dowry_required_inr	Float	Search Friction	Stated resource transfer requirement acting as a matching entry barrier.
has_younger_sister	Binary (0/1)	Sibling Drag	Exogenous competitor indicator inducing resource constraint dilution.
joint_payoff_surplus	Float ( 𝑌 )	Equilibrium Output	Realized matrimonial surplus value representing stable core utility.
ai_assistance_fidelity	Float ( 𝐹 )	Policy Treatment	Precision of platform recommendation filters (clearing Gumbel search noise).
🏛️ Econometric Specifications
1. Difference-in-Differences (DiD) Structural Break Model
Controls for unobserved time-invariant household heterogeneity ( 𝜇𝑖 ) to isolate the treatment effect of AI-assisted matching platforms:

𝑌𝑖𝑡=𝛼+𝛽1Treated𝑖+𝛽2Post𝑡+𝛿(Treated𝑖×Post𝑡)+𝐗′𝐢𝐭𝚯+𝜇𝑖+𝜖𝑖𝑡 

2. Probit Latent Utility of Match Consideration
Determines probability of considering proposals under traditional caste-signaling constraints:

𝑃(Consider𝑖𝑗=1)=Φ(𝛽0+𝛽1SameCaste𝑖𝑗+𝛽2Education𝑗+𝜖𝑖𝑗) 

3. Double Machine Learning (DML) Treatment Forecasting
Purges high-dimensional baseline confounders ( 𝑋 ) to estimate the heterogeneous treatment effect (CATE) of algorithmic sorting:

𝑌=𝜃0(𝑋)⋅𝑇+𝑔0(𝑋)+𝜖,where 𝔼[𝜖∣𝑇,𝑋]=0
