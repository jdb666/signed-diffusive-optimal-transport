Simulated referee report (AI model in the role of a referee with D. Matthes's expertise; not written by D. Matthes). Round 1.

# Report on "Signed Diffusive Optimal Transport: Discrete Geodesics and Gradient Flows" (Baradat, Benamou, Vialard), draft v2, Numerische Mathematik

Line numbers refer to `V2_round1.txt`. "I checked" means I recomputed the quantity from the stored files in `PUBLIC/results` (short numpy/json reads, no solver runs).

## Summary of the submission

The paper studies inf ∫A(µ_t, m_t) dt subject to ∂_t µ = L m on the circle, for Fourier multipliers L satisfying (H1)–(H3). The main case is L = ∂xx (diffusive transport); L = −∂x (W2) is used for comparison.
- **Theory.** Theorem 3.3 proves Γ-convergence of the midpoint time discretization of geodesics for arbitrary endpoints. Theorem 3.7 proves that a one-step minimizing movement, with the density frozen at the arrival time, converges to weak solutions of ∂_t ρ + div Div(ρ∇²ξ) = 0 (DLSS for the Boltzmann entropy). This assumes a positivity floor on the discrete solutions, uniform in the step.
- **Discretization and solver.** After a Fourier discretization in space, the momentum is eliminated and the Hessian is analysed at a constant path. The solver is a Newton–Krylov method in softmax coordinates, with a Fourier preconditioner and dual lower bounds.
- **Experiments.** A comparison with Douglas–Rachford, the sign structure of κ on diffusive geodesics, refinement studies, and DLSS flows from the data family of [Mat+25].

## Overall assessment and recommendation

**Recommendation: major revision.**

I checked the proof of Theorem 3.3 in detail and found it correct; the semigroup connectors that handle Dirac endpoints are a good device. Appendix A is sound under Assumption 3.6. The elimination of the momentum, the certificates and the softmax chart are useful tools.

Tables 1–4 and 6–11, the value 2.5·10³ of Section 5.4, and the Section 7.4 statements on the solver comparison, metric speed and arc length all reproduce from the stored results. The exceptions are listed below.

What prevents acceptance in the present form:

- **(i) Attribution.** The continuous torus theory is attributed to [MRS25], which works on the real line. It is in [Mat+25, Section 2], which Section 2.2 largely duplicates.
- **(ii) Theorem 3.7.** It rests on an assumption about the output of the scheme and recovers only half of the dissipation. The scheme is not placed within the literature on one-step (linearized) JKO schemes.
- **(iii) Spatial discretization.** Every computation uses it, and no convergence result is given.
- **(iv) Numerical claims.** Several are stated more strongly than the evidence allows:
  - "certified geodesics": only the values are certified;
  - the small-density structure of the paths: the solves do not resolve it;
  - the logarithmic time grid: Table 10 contradicts the claim;
  - the late-time flows: first-order time error dominates them;
  - the minimum principle;
  - Table 5: it has no source, and its caption contradicts Table 1.

## Major comments

**1. The continuous problem on the torus; relation to [MRS25] and [Mat+25].** (l. 9–18, 111–142; `prop:heat`, `hyp:semigroup`, `rem:w2`)

(a) **Attribution.** [MRS25] works on ℝ, with centred measures. There ∂_t ρ = ∂xx m conserves the barycentre, so only measures with equal barycentres can be connected. The circle version, with your normalization (D² = inf ∫∫|dm/dµ|² dµ ds = 2E_∂xx), is [Mat+25, Section 2, "Diffusive transport on the continuous torus"]. Two results there cover much of Section 2.2:
- **Proposition 2.** D is a metric, and P(S¹) is a complete geodesic space in which D metrizes weak convergence. Minimizers exist, and ‖µ0−µ1‖²_{(Ẇ^{2,∞})'} ≤ D² ≤ 2(−log‖µ1−µ0‖²_{Ḣ^{-2}})^{-1}.
- **Lemma 1.** The distance is finite for all pairs. The proof uses the same heat-flow connectors plus linear interpolation with the mean-zero double primitive as the proof of Prop. 2.5, and gives a quantitative bound.

Replace "the diffusive transport distance of [MRS25], written here on the torus" (l. 111–112) by a reference to [Mat+25, Sec. 2]. Credit Prop. 2.5, Lemma 2.7 and Prop. 2.8 (for ∂xx) accordingly, and say what is new: general L and the time discretization.

(b) **Say how the torus changes the geometry.**
- No barycentre is conserved; the peaked pair (a bump moved by ½) has no counterpart on ℝ.
- Every optimal κ has zero mean (Lemma 3.9, (40)), so every geodesic is anti-diffusive somewhere in every cell. The sign changes of Section 7.2 are therefore forced; only their number and location carry information. I checked the number: exactly two in each of the 64 cells of the three stored diffusive paths.
- The momentum constant (39) is fixed by a non-local mean weighted by 1/ω, a mechanism absent on ℝ.
- Example: on ℝ the heat flow is a formal unit-speed geodesic (κ ≡ 1, and φ = x²/2 − t/2 solves ∂_tφ + ½(∂xxφ)² = 0). On T its speed is (1 − (∫ρ_t⁻¹)⁻¹)^{1/2} < 1, by (39).

(c) **The class (H1)–(H3).** The only example is ∂xx, and −∂x violates (H3) (Remark 2.6). So the generality does not cover the reference case invoked at l. 21. Periodized stable semigroups −(−∂xx)^α seem to satisfy (13) with β = 1/(2α), hence only for α ∈ (1/2, 1]. If the class is kept, give and prove the examples; otherwise restrict to ∂xx. Also state that (2E_L)^{1/2} is a metric.

**2. The arrival-frozen scheme and Theorem 3.7.** (l. 170–196, 340–376, 911–1056; `eq:scheme`, `hyp:floor`, `thm:jko`, `rem:jko-scope`)

(a) **Positioning.** Since D²_fr(µ, ν) = ‖ν − µ‖²_{Ḣ^{-2}_ν}, the scheme (19) is a variational implicit Euler scheme whose metric is frozen at the new state.
- It is the diffusive analogue of the "implicit linearization of the Wasserstein distance expressed thanks to Benamou–Brenier" of Cancès–Gallouët–Todeschi (Numer. Math. 146 (2020)), who prove convergence for Fokker–Planck with positive data.
- Related one-step schemes: Li–Lu–Wang (JCP 2020), Carrillo–Craig–Wang–Wei (FoCM 2022). None is cited.
- By (33), the step is implicit Euler for DLSS plus an O(τ) correction of the potential.
- [Mat+25, p. 6] leave a "genuinely variational" time stepping in D for future work; the paper does this for the frozen cost only, and should say so.
- D²_fr(µ, ·) is convex, so every step has a unique minimizer; state it.

(b) **Assumption 3.6** constrains the output of the scheme and is used four times (Remark 3.10). For the same equation, two known results need no positivity assumption:
- [Mat+25, Theorem A] converges for every initial probability measure. Entropy production controls ∆^δ√ρ in L².
- [GST09] obtains nonnegative weak solutions from the W2 minimizing movement of the Fisher information, with a priori estimates from the entropy along the scheme. Matthes–McCann–Savaré (Comm. PDE 2009) turned this idea into the flow-interchange technique.

Check whether a flow-interchange-type perturbation of the minimizer along the heat flow (Lemma A.1 gives the first variation of D²_fr), or the functional L = −∫log ρ that [Mat+25] use for positivity, removes some of the four uses; otherwise explain why these routes fail. The assumption can be checked a posteriori through min_x ρ^τ_k; Table 11 shows it falling by up to 3.6 while staying ≥ 1.4·10⁻³.

(c) **Energy inequality.** l. 351 contains ½∫∫ρ|∇²ξ|², half the dissipation of smooth solutions. The limit is therefore not shown to satisfy the energy-dissipation inequality that characterizes the gradient flow. Say so, or prove the sharp version.

(d) **Uniqueness.** DLSS weak solutions are not unique in general [JM08]. J. Fischer (Comm. PDE 38 (2013)) proves uniqueness among regular solutions. Check whether your limit class (with the floor and ρ^{1/2}∂xx log ρ ∈ L²) is covered when d = 1. If so, the last sentence of Theorem 3.7 becomes unconditional.

**3. Spatial discretization: convergence, and what Tables 6–7 show.** (l. 378–426, 836–852, 900–902; `def:grid-problem`, `tab:time-refine`, `tab:space-refine`)

(a) **No convergence result** as M → ∞ (l. 425). A possible route:
- For a grid measure, the discrete Fourier coefficients with |k| ≤ K are exact. Hence Lm^j = ∆ν^j is equivalent to ∫φ d∆ν^j = ∫L*φ dm^j for every trigonometric polynomial φ of degree ≤ K.
- With the exact atomic action (l. 396), the grid problem is the time-discrete problem restricted to grid measures and tested on that space.
- The liminf then follows as in Theorem 3.3(ii). The recovery sequence is the work: smooth positive data first. Lemma 3.5 needs modification, because the truncated heat kernel on the grid is not positive for s ≲ ∆x².
- Compare Lavenant (Math. Comp. 90 (2021)) for W2, and Hraivoronska–Santambrogio (arXiv:2504.13513) for the fully discrete JKO scheme.
- The momentum elimination and Newton–Krylov also apply to the discrete metric of [Mat+25, Section 3] (second differences, concave three-point mobility). Computing both on your test pairs would be an independent check.

(b) **Observed order in space.** A spectral method should converge faster than any power of 1/M for smooth data; the ratios ≈ 4 (l. 848–852) do not support "second order in space".
- The "diffuse" datum (l. 805) is a non-periodized Gaussian with σ = 0.2. It has a derivative jump of ≈ 1.1 at x = 0, and its Fourier coefficients decay like 0.055·k⁻² (I checked k = 8 to 128). This alone produces algebraic errors.
- The peaked datum is different: its Fourier coefficients are 6·10⁻⁶ at k = 31 and at round-off from k = 63, so it is resolved for M ≥ 127. Yet the ratio of successive increments is still only 4.0 at M = 255. This points to near-vacuum discrete solutions or to solver error.

Use periodized data and discuss the rate.

(c) **Certified ratios are wider than stated.**
- Peaked, N = 32 → 64: the ratio is certified only in [3.9, 5.7].
- Diffuse, N = 8 → 16 ("4.1", l. 847): certified only in [2.6, 18.6], since the N = 16 increment (1.43·10⁻⁸) barely exceeds its bracket (1.10·10⁻⁸).
- The † rule of Table 6 holds for positive increments only; for a negative increment the bracket of the previous row decides.
- The peaked runs with N ≥ 64 stopped at the 500-iteration cap, with normalized gradients 7.6·10⁻⁶ to 4.1·10⁻⁵ against a target of 10⁻⁶.

Restrict l. 900–902 accordingly.

**4. What is certified, and how well small densities are resolved.** (l. 685–691, 791–794, 824–835; `prop:certificate`, `tab:signchange`, `tab:kapparefine`)

(a) **Values, not paths.** The gap bounds values only, and J is only convex, so "certified geodesics" (abstract, Section 7.1, l. 898) should read "certified values". For a flow step the entropy gives J(ν) − J* ≥ KL(ν‖ν*) ≥ ½‖ν − ν*‖²_{L¹}. Hence √(2(J_UB − D_LB)) certifies the computed step in L¹; report it.

(b) **The small densities are not resolved.** For the same problem (∂xx, M = 63, N = 64), different runs give very different minimum densities:

| pair | Table 1 path (used for Table 4 and Figs. 1–3) | Table 6 run | Table 5 |
|---|---|---|---|
| diffuse | 8.2·10⁻³ | 1.7·10⁻⁴ (value lower by 5.6·10⁻⁹) | 3·10⁻⁴ |
| peaked | 3.0·10⁻⁵ | 3.1·10⁻⁶ | — |

Better solves reach smaller densities, as (52) predicts. For the peaked pair at N = 4 and N = 8, `time_convergence.json` reports interior minima of 4.1·10⁻³⁹ and 2.1·10⁻⁹. So discrete minimizers probably contain vacuum, the case excluded by Remark 4.4 and Prop. 6.4. The "min ν" row of Table 5 (and "no monotone trend", l. 835) therefore measures solver accuracy. Recompute Table 4 and l. 830–833 on the best-converged paths.

(c) **Table 5 cannot be traced.** Its stated source, the refinement cell of `OT-GEODESIC.ipynb`, is switched off (`REFINE = False`), has no output, and no `refine_*.npz` exists. Its caption ("every run … below 10⁻³") contradicts Table 1: with the notebook settings, the (diffuse, M = 63) run is the Table 1 run, whose gap is 2.5·10⁻³. Table 7 reports gaps up to 3.7·10⁻² for the same problems.

**5. The Newton–Krylov method as run.** (l. 692–747; `alg:newton`, `prop:local`)

- **The local phase is barely used.** In `summary.json`, the exact-Hessian phase is taken 0–4 times per run; all other steps are global steps with H₊.
- **The inner solves hit the cap.** From k = 40 onwards, the notebook log shows the inner CG at its cap of 400 at every printed iteration (∂xx peaked, W2 peaked). That is 351 and 368 Hessian products per outer iteration.
- **Consequence.** Condition (54) is not met, so Prop. 6.4 does not describe the runs. The observed behaviour is that of truncated Gauss–Newton: for ∂xx peaked, the value excess is 1.1·10⁻⁷ at k = 20 and 6·10⁻¹⁰ at k = 100.
- **The dual side limits the gap.** For ∂xx peaked, J_UB − D_LB = 1.4·10⁻⁷ is larger than the whole primal progress after k = 20 (1.1·10⁻⁷). Separate the primal and dual errors.
- **What to report.** Exact steps, CG cap hits and convergence histories. Algorithm 1, line 1 claims initialization by interpolation, but for W2 peaked and creneau the code starts from rigid translations; say so.

**6. Test cases.** (l. 802–806, 824–826; `fig:density`)

(a) **W2 peaked is antipodal.** With the positive floor the minimizer is unique: averaging two minimizers strictly lowers the action where their densities overlap with different velocities. By the reflection x ↦ ½ − x it cannot be a translation. The stored path indeed splits the bump into two half-peaks moving in opposite directions:
- maxima at x ≈ 0.175 and 0.333 at t = 0.125, and at 0.00 and 0.49 at t = 0.5;
- each arc between ¼ and ¾ carries mass 0.50 ± 0.002;
- the translated initial guess has value 0.1049, against 0.0860.

The text never says this, and l. 825–826 suggests that W2 transports the peak. Describe the splitting, or use a non-antipodal displacement.

(b) **No test has a known answer.** Two cheap references: 2E(1, 1+εu) = ε²‖u‖²_{Ḣ^{-2}} + O(ε³), and the linearized DLSS rates (2πk)⁴ (comment 7).

**7. Time accuracy of the flows and the logarithmic grid.** (l. 853–876; `tab:jko`, `tab:timegrid`, `fig:jkotime`)

**The scheme is implicit Euler at late times.** In the linear regime a step reduces to implicit Euler for ∂_t u = −∂xxxx u. On the stored flow m = 16, the late entropy decay rates equal 2 log(1+(2π)⁴τ)/τ to three or four digits: 1493 at the last step, against the exact 3117. Over (2.1·10⁻³, 10⁻²] alone, this overestimates the mode-1 amplitude by a factor of about:
- 195 on the 48-step logarithmic grid;
- 5 on the uniform grid;
- 10 on the capped grid;
- 6 for the 400-step reference (log-spaced from 10⁻⁹; last step (2π)⁴τ = 0.62).

**Consequences.**
- F(ν(t₄₈)) ≈ 10⁻⁹ in Table 8 is a time-discretization artefact.
- The logarithmic grid's error at t = 10⁻² (6.2·10⁻⁵) is 97 % of its deviation sup|ν − 1| = 6.39·10⁻⁵.
- The last column of Table 10 compares first-order approximations with an unconverged reference.
- Table 10 itself contradicts l. 875–876 (4.2·10⁻⁷ uniform against 6.2·10⁻⁵ logarithmic).
- Its transient error 3.4·10⁻¹ contradicts "the transient resolved by the logarithmic grid" (l. 884–885).

**Requests.**
- Define in the text the capped grid (the notebook caps the step at 1/(2(2π)⁴)) and the reference run.
- Use a converged reference, or compare with the exact linear decay.
- Consider second-order steps (the θ = ½ one-cell cost, or the variational BDF2 of Gallouët–Natale–Todeschi, arXiv:2209.14622), or adaptive steps as in [Mat+25].

**Gaps at round-off.** Every "max gap" of Table 8 (up to 1.9·10⁻⁷) occurs at the last two steps, where the step value is 10⁻⁹–10⁻⁸. The absolute gaps there are about 10⁻¹⁶, i.e. round-off. Several late gaps are negative, and Fig. 4 silently clips them at 10⁻¹⁷. Report absolute gaps.

**8. The minimum-principle observation.** (l. 880–885, 904–905; `tab:minprinciple`, `fig:jkomin`)

(a) **The description is inaccurate.**
- For m = 4, 8 and 16 the datum is minimal on a plateau: 21 %, 40 % and 55 % of the circle lie within 1 % of min ν₀.
- The first decrease occurs at the foot of the bump. For m = 16: 6.30·10⁻³ at x = 0.742 after the first step, and 4.82·10⁻³ at x ≈ 0.66 at t = 5.8·10⁻⁶. The minimum reaches x = ½ only at t ≈ 2.3·10⁻⁵, when the two undershoots meet. Only for m = 2 is it at ½ throughout.
- "the minimum decreases where κ is negative" (l. 884) is not what the data show. After t = 4.1·10⁻⁵, κ(½) ≈ −350 while the minimum rises (3.9·10⁻³ → 1.0·10⁻² by t = 6.1·10⁻⁵). The sign of ∂xx(ρκ) decides, not the sign of κ.

(b) **The claim is not supported at the strength stated.**
- The first undershoot (−31 % for m = 16) is created by the single step from 0 to 10⁻⁶, where the transient error is largest.
- For a fourth-order equation the effect is expected: the linearization is the biharmonic heat equation, which has no comparison principle.
- Either support the claim (l. 904–905) with the minimum of the reference run, with runs at M = 256 and 512, and ideally with the scheme of [Mat+25], or restrict it to the computed flows.
- [Mat+25, Fig. 1] uses m ∈ {1, 2, 8, 16}; the paper uses {2, 4, 8, 16}.

(c) **A positive point to add.** I checked on `jko_m*.npz` that the flows dissipate, at every step, the discrete Fisher information (finite-difference and spectral versions) and L = −∫log ν. These are the Lyapunov functionals that the scheme of [Mat+25] preserves by construction. Report this, and discuss whether it can be proved for (19).

**9. The Douglas–Rachford comparison and the role of Section 5.** (abstract; l. 505–534, 609–640, 811–822; `tab:dr`, `tab:dr-rate`)

(a) **Abstract and body disagree.** The abstract says the spectrum "accounts for the slow convergence of proximal splitting"; l. 636–637 say "none of these statements bounds the number of iterations". Align the abstract.

(b) **Lemma 5.5 is narrow.** It covers one splitting with a single metric. Primal–dual methods allow different metrics on the two blocks (diagonal preconditioning of Pock–Chambolle), so qualify l. 639.

(c) **The relaxation is exact in the positive case.** The relaxation of l. 525–527 has the same value as the grid problem whenever the grid problem has a positive minimizer: J is convex on {ν̄ ≥ 0}, and the positivity constraints are then inactive. Say so, in view of comment 4(b).

(d) **Step sizes and extrapolation.**
- State how γ = 204.8 and 409.6 were chosen; they look like the best of a sweep 0.1·2ʲ.
- The extrapolated times in Table 3 (10 min, 38 h) extend a fitted power law 1.5 to 4 decades beyond the data; remove or flag them.
- An interior-point method [Fac+24] is the natural second-order competitor.

## Minor comments

1. l. 49–55: the related work omits the DLSS numerics literature: Jüngel–Pinnau (SINUM 2001), Bukal–Emmrich–Jüngel (Numer. Math. 127), Düring–Matthes–Milišić (2010), Maas–Matthes (Nonlinearity 2016), Matthes–Osberger (FoCM 2017).
2. l. 176 and l. 421–422: the factor 2 between (4) and (16) (𝒜 = 2A) is a trap; unify the normalization.
3. l. 390–391: the flows use M = 128, but Sections 4–5 are written for odd M. Say which statements hold for even M.
4. l. 566–568: give the numbers for the grid used. At M = 63, cond^{1/2} ≈ 1.3·10³ (−∂x) and 3.9·10⁴ (∂xx).
5. l. 632–634: I reproduce 2.47·10³ (j = 57, s = 25). In that cell max ν̄/min ν̄ ≈ 2.8·10⁴, so the bound captures little of the range of the weight.
6. Tables 1–2 (after l. 810 and l. 818): add the number of exact steps and the minimum density of each path. Table 2 could give the minimum Newton–Krylov node (3.0·10⁻⁵ for ∂xx) instead of "—".
7. l. 827–829: for the diffuse pair both concentrations are centred at ½, so "an arc containing the initial concentration" applies only to the peaked and creneau pairs.
8. l. 830–831: with M = 63 the rank resolution is 1.6 %, so 3.2 % is the third-smallest density of the cell. The 90th percentile for diffuse is 40.3 %, so "among the smallest" holds for the median only.
9. l. 834: "about three digits". Table 5 varies in the third significant digit (0.1043–0.1051).
10. l. 873–875: the cell actions are constant to 0.02 % for ∂xx peaked, but only to 0.16 % for ∂xx diffuse and 1.3 % for W2 creneau (I checked); give all the values.
11. Table 8 (after l. 865): max ν₀/min ν₀ = ((1+√ε)/√ε)² = 1064 for every m by construction; replace it by an informative quantity.
12. Table 11 (after l. 885): "attained at x = ½" holds for the deepest minimum only.
13. Appendix B (l. 1057–1063, Table 13): the reference run of Table 10 is not stored (`certify=False`); store it.

## Typos and presentation

- **Table 3.** The header "g(2k)/g(k)" labels values of g(k)/g(2k). The checkpoints are 1600, 3100, 6200, 12500 and 25000, not exact doublings. For ∂xx, "1.01" uses the raw gap, whereas l. 814 defines the reported value as the best so far; the best-so-far ratio is 1.00.
- **Table 10.** "logarithmic, capped" is not defined in the text.
- **Wording.** "Creneau" → "box" (or "créneau"). l. 855: "the data of [Mat+25]" → "the family of data of [Mat+25, Fig. 1]".
- **Repetition.** The sign convention of the code is stated twice (l. 797–798 and l. 1059–1063).
- **Length and focus.** The core of the paper for this journal is Sections 3, 4, 6 and 7. These could be condensed:
  - the multi-dimensional material (Section 2.3, Appendix A on T^d), which the computations never use;
  - the general class (H1)–(H3);
  - Section 5 (Lemmas 5.4 and 5.5, Prop. 5.3(i)).

  Missing are: the definitions of comment 7, one test with a known answer, and the literature of comments 2(a) and 3(a).
