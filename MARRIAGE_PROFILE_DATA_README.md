# Study of the supplied marriage-profile sample: safe analysis guide

## What the supplied table can and cannot tell us

The message contains 101 numbered profile rows (IDs 1–101) with fields such as gender, height, religion, caste, language, profession, location, country, and age at marriage. It appears to be a small profile sample, not a documented representative survey or population register. It therefore cannot establish marriage-market equilibrium, population-level trends, causal effects, statistical significance for India, or a 2026 forecast. It also contains missing fields, heterogeneous locations, and potentially sensitive attributes. The literal rows and IDs supplied in chat have **not** been copied into this repository.

Before substantive analysis, document the source, collection method, sampling frame, date, permission/consent, and whether `age_of_marriage` means actual age at first marriage, planned age, or a profile preference. Those meanings are not interchangeable. The table appears to combine places/countries and may include profiles rather than observed marriages; if so, it cannot be treated as realized match outcomes.

## Safe reproducible dataset and code

`data/synthetic_profile_demo.csv` is explicitly fictional demonstration data. It is not a cleaned copy or anonymized version of the supplied people. The script `scripts/analyze_marriage_profiles.py` accepts a local CSV with an `age_of_marriage` column and optional `gender` and `height` columns. It writes aggregate age summaries, missingness rates, and gender counts with small cells suppressed. It does not emit profile rows or analyze caste, religion, profession, language, or location associations.

Run from the repository root:

```bash
python -m pip install -r requirements.txt
python scripts/analyze_marriage_profiles.py --input data/synthetic_profile_demo.csv
```

To analyze a properly authorized source file locally (do not commit that file):

```bash
python scripts/analyze_marriage_profiles.py --input /private/path/profiles.csv --output outputs/private_summary.json
```

The tool writes only aggregate summaries. Check that the output itself cannot reveal a small group. Keep raw data out of GitHub unless you have documented permission, a lawful basis, informed consent where required, and a privacy review. Removing IDs alone does not anonymize detailed combinations of caste, religion, profession, height, and location.

## Descriptive analysis plan

1. Validate units, definitions, and missing values; do not silently interpret blanks or labels such as `others` as meaningful categories.
2. Describe the valid age-at-marriage distribution and missingness. State the denominator for every statistic.
3. If this is a non-probability profile sample, describe results only as characteristics of the submitted sample. Do not report population confidence intervals or claims about India.
4. Do not estimate individual match scores, rank people, infer compatibility, or optimize marriage payments.
5. For a population study, obtain a representative and ethically collected dataset, define the market/cohort and estimand, and use an identification strategy suitable to the question. A cross-sectional profile table alone cannot identify causal effects or equilibrium.

## File roles

- `data/synthetic_profile_demo.csv` — fictional dataset to exercise the code.
- `scripts/analyze_marriage_profiles.py` — local, aggregate-only descriptive analysis.
- `outputs/profile_summary.json` — generated aggregate output; not committed by default.
