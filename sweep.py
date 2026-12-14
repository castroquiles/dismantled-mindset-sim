#!/usr/bin/env python3
import csv, os, sys
import numpy as np
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "src"))
from model import SimulationConfig, DismantledMindsetSimulation

def main():
    seeds = [42, 43, 44]
    gammas = [0.1, 0.3, 0.6]
    interventions = [0.0, 0.1, 0.2]
    out_dir = Path("results")
    out_dir.mkdir(parents=True, exist_ok=True)
    summary_path = out_dir / "sweep_summary.csv"
    agg_path = out_dir / "sweep_aggregated.csv"
    rows = []
    grouped = {}
    for seed in seeds:
        for gamma in gammas:
            for iv in interventions:
                cfg = SimulationConfig(n_nodes=10, n_steps=50, alpha=0.1, beta=0.05, gamma=gamma, intervention_value=iv, seed=seed)
                sim = DismantledMindsetSimulation(cfg).run()
                f_traj = np.asarray(sim.metrics["avg_fragmentation"])
                c_traj = np.asarray(sim.metrics["avg_coherence"])
                f_final = float(f_traj[-1])
                c_final = float(c_traj[-1])
                rows.append({"seed": seed, "gamma": gamma, "intervention_value": iv, "final_avg_fragmentation": round(f_final, 6), "final_avg_coherence": round(c_final, 6), "hit_upper_clip": bool(np.any(sim.fragmentation_matrix >= 1.0)), "hit_lower_clip": bool(np.any(sim.fragmentation_matrix <= 0.0))})
                grouped.setdefault((gamma, iv), []).append((f_final, c_final))
    with summary_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(rows[0].keys()))
        w.writeheader()
        w.writerows(rows)
    agg_rows = []
    for (gamma, iv), pairs in sorted(grouped.items()):
        f_vals = np.array([p[0] for p in pairs], dtype=float)
        c_vals = np.array([p[1] for p in pairs], dtype=float)
        ddof = 1 if len(pairs) > 1 else 0
        agg_rows.append({"gamma": gamma, "intervention_value": iv, "n_seeds": len(pairs), "mean_final_fragmentation": round(float(np.mean(f_vals)), 6), "std_final_fragmentation": round(float(np.std(f_vals, ddof=ddof)), 6), "mean_final_coherence": round(float(np.mean(c_vals)), 6), "std_final_coherence": round(float(np.std(c_vals, ddof=ddof)), 6)})
    with agg_path.open("w", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(agg_rows[0].keys()))
        w.writeheader()
        w.writerows(agg_rows)
    print(f"Wrote {len(rows)} rows to {summary_path} and {len(agg_rows)} rows to {agg_path}")

if __name__ == "__main__":
    main()
