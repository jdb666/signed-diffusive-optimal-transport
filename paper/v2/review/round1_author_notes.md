# Round 1 — corrections made by the authors before the referee reports

Draft v2 written on 2026-09-25 from `Restructured.tex`, `AppGeodesicProof.tex`, `AppJKOProof.tex`,
`SpectralBottleneck.tex`, `NewtonKrylov.tex`, `Numerics.tex`, `AppGuide.tex`. Every number was checked
against the stored results in `~/BBD/antidiffusive-optimal-transport/PUBLIC/results`.

## Errors of the earlier drafts found while writing v2

1. **Sign of the plotted fields.** The code imposes `L m = Δν` with `L = −∂xx` (diffusive) and
   `L = ∂x` (W2), while the paper uses `∂xx` and `−∂x`. Values are unchanged; momenta and κ change sign.
   Checked on the stored flow `m = 16`: the stored κ correlates at +0.95 with `∂xx log ρ`, whereas the
   paper's κ is `−∂xx log ρ` for DLSS. The old text ("fronts of large positive κ", "κ negative on 70 %
   of the circle", range [−87.6, 298.2]) described the code's field. In the paper's convention: fronts
   of large negative κ, κ positive on 70 %, range [−298.2, 87.6]. The three field figures are redrawn
   from the stored runs by `v2/scripts/make_v2_figures.py` (`v2/figs/`). The redrawn geodesic fields are
   physically consistent: κ > 0 on the arc of the initial concentration (spreading), κ < 0 on the arc of
   the final one; the W2 velocity is negative at the peak that moves left through the seam.
2. **The splitting solves a relaxation.** In `F + ι_K` the nodes are constrained only through the
   midpoints `q^j = ν̄^j ≥ 0`; interior nodes may be negative. The old text said the splitting solves the
   grid problem. v2 §5.1 states the relaxation and that the reported splitting value is that of the
   projected feasible path (best of the checkpoints every 100 iterations).
3. **Stopping test of Table 1.** The stored run used `gtol = 1e-8` on the raw ∞-norm of the logit
   gradient (not on the mesh-normalized gradient, as the old caption said). v2 states
   `‖g‖∞ ≤ 1e-8`, i.e. `ε_g = 1e-8 NM`.
4. **No-Fourier bound value.** The old value 6.4e3 (peaked path, cushion 1e-2) is not reproducible from
   the stored path; the formula of Prop. 5.6 with the midpoint weights gives 2.47e3 at offset s = 25
   (`v2/scripts/no_fourier_bound.py`). The value 3.1e5 at cushion 1e-4 has no stored run and is dropped.
5. **Quasi-Newton comparison for the flows.** "Three to four times slower, disadvantage growing as the
   first step is made smaller" is not what `results/jko_solver/*.json` shows: 1.7–3.7 times slower at
   M = 128; with t0 = 1e-8 the time ratio is 1.95 but the L-BFGS median gap degrades to 1.5e-8; at
   M = 512 the times are equal. v2 states the M = 128 facts only.
6. **Refinement.** New tables from `time_convergence_v3` and `space_refine.json`; increments larger than
   the brackets are marked; only one ratio per case in time is resolved by the brackets, none in space.
7. **Proof gaps fixed.** Inverse of the weighted Gram operator: the old proof applied `C L = I` to a
   vector that is not of zero mean; fixed by `W 1 = 0`. Appendix A: `Ḣ²_ρ` embeds in `H²` (the norms are
   not equivalent without an upper bound on ρ). Existence of a scheme step: lower semicontinuity of the
   internal energy now by Dunford–Pettis. Strong duality for both certificates proved with Rockafellar,
   Corollary 28.2.2 (was: citation of the unpublished companion paper). Local convergence of the
   inexact Newton step proved directly (Prop. 6.4), with the effect of the forcing floor stated.
8. **Preconditioner.** The "mean density" of the old description is identically 1 (unit mass on the
   unit torus); the κ-term coefficient is the space–time mean of `ν̄κ²`, which equals `2J(ν)`. The floor
   is an added constant `1e-3 max λ⁰`, not a clipping. Acceptance ratio of an exact step is `1e-4`,
   not "positive".
9. **References.** Bauschke–Combettes: Theorem 25.6 (not Proposition). Dembo–Eisenstat–Steihaug:
   Theorem 2.3, Corollary 3.5. Mirebeau–Stampfli: second order for the dual variable of smooth solutions.
   Benamou–Brenier DOI 10.1007/s002110050002. Verification notes in the session scratchpad
   (`v2_references.md`).
