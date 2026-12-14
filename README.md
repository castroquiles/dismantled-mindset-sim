# Dismantled Mindset Simulation (`dismantled-mindset-sim`)

Companion Python simulation repository for **Dismantled Mindset Theory** and *The Dismantled Mindset in the Age of Artificial Intelligence* (Zenodo DOI: `10.5281/zenodo.20466800`; SSRN working papers `5040267` and `5824582`).

> **Research Stance:** This repository provides a reproducible numerical testbed for formalizing and stress-testing model equations and parameter regimes—not standalone empirical proof of psychological, sociological, or algorithmic laws.

## Model Overview (`src/model.py` & `src/scenarios.py`)

- **State Variables:** Node fragmentation $f_i in [0, 1]$ (with coherence $1 - f_i$), node power $p_i$, and directed adjacency weights $A_{ij}$ ($N$ nodes, zero diagonal).
- **Core Parameters:** `alpha` (default `0.1`), `beta` (default `0.05`), `gamma` (default `0.3`), `intervention_value` (default `0.1`) or `intervention_vector`, `n_nodes` (default `10`), `n_steps` (default `50`), `seed` (default `42`).
- **Built-In Scenarios (`src/scenarios.py`):** Compares *No intervention*, *Baseline (paper default)*, *Strong uniform*, *Targeted (top-half)*, and *High redistribution* across average fragmentation and average coherence.

## Quickstart & Running Experiments

1. **Run tests:** `pytest`
2. **Run baseline & scenarios:** `python3 run_simulation.py --seed 42 --scenarios --out results`
3. **Contribute:** See `docs/experiment-protocol.md` and open an Issue or Pull Request with your exact CLI command, seed(s), hypothesis, falsification check, and summary metrics.
