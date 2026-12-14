# Theory-to-Code Mapping — `dismantled-mindset-sim`

Maps conceptual constructs from Dismantled Mindset Theory and *The Dismantled Mindset in the Age of Artificial Intelligence* (Zenodo `10.5281/zenodo.20466800`; SSRN `5040267` and `5824582`) to implementation variables in `src/model.py`.

- **Node Fragmentation ($f_i$) & Coherence ($1 - f_i$):** Bounded state variables in $[0, 1]$ tracking agent-level fragmentation and cohesion over time.
- **Directed Influence & Amplification ($A$, $\alpha$, $p_i$):** Coupling across directed edges weighted by node power $p_i$ and scaling parameter `alpha`.
- **Intervention & Reconstruction ($I$, $\beta$, $\gamma$):** Uniform or targeted intervention (`intervention_value` / `intervention_vector`) scaled by `beta`, alongside power redistribution toward mean power governed by `gamma`.
- **Model Simplifications:** Uniform random initialization and linear/clipped updates represent explicit modeling choices rather than direct empirical measurements.
