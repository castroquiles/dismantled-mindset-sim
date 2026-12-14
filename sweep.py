#!/usr/bin/env python3
import csv, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from model import SimulationConfig, DismantledMindsetSimulation

def main():
    seeds = [42, 43, 44]
    gammas = [0.1, 0.3, 0.6]
    interventions = [0.0, 0.1, 0.2]
    out_path = Path("results/sweep_summary.csv")
    out_path.parent.mkdir(parents=True, exist_ok=True)
    rows = []
    for seed in seeds:
        for gamma in gammas:
            for iv in interventions:
                cfg = SimulationConfig(n_nodes=10, n_steps=50, alpha=0.1, beta=0.05, gamma=gamma, intervention_value=iv, seed=seed)
                sim = DismantledMindsetSimulation(cfg).run()
                f_traj = np.asarray(sim.metrics["avg_fragmentation"])
                c_traj = np.asarray(sim.metrics["avg_coherence"])
                rows.append({"seed": seed, "gamma": gamma, "intervention_value": iv, "final_avg_fragmentation": round(float(f_traj[-1]), 6), "final_avg_coherence": round(float(c_traj[-1]), 6), "hit_upper_clip": bool(np.any(sim.fragmentation_matrix >= 1.0)), "hit_lower_clip": bool(np.any(sim.fragmentation_matrix <= 0.0))})
    with out_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    print(f"Wrote {len(rows)} sweep rows to {out_path}")

if __name__ == "__main__":
    main()
