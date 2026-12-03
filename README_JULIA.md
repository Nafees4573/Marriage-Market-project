# Julia Marriage-Market Scenario Demo

A Julia implementation of the repository's illustrative aggregate two-sided matching-equilibrium scenario. It mirrors the Python toy model, but neither implementation is a calibrated forecast or causal estimate.

## Requirements

Julia 1.9 or newer is recommended. The script uses only Julia Base; no third-party packages are required.

## Quick start

```bash
julia scripts/matching_equilibrium_demo.jl --help
julia scripts/matching_equilibrium_demo.jl --side-a 100000 --side-b 95000 --search-efficiency 0.00002 --ai-lift 0.15 --output outputs/matching_equilibrium_scenarios_julia.csv
```

The script produces a CSV under `outputs/`.

## Files

- `scripts/matching_equilibrium_demo.jl` — scenario implementation
- `README_Julia.md` — Julia-specific instructions and assumptions
- `scripts/matching_equilibrium_demo.py` — Python counterpart
- `web/matching-equilibrium-demo.html` — browser counterpart

## Responsible use

This repository is for population-level teaching and research planning. It must not be used to score or recommend individuals, optimize dowry or marriage payments, or infer compatibility.
