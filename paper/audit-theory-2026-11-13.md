# Audit of the theoretical parts of final.tex (13 November 2026)

Scope: the statements and proofs of Part A (Sections A1–A5, source lines 560–2283) and their proofs in
Appendices J, K and L (lines 7872–10714); the propositions of Part B (lines 2288–2983) and their proofs in
Appendices A–G (lines 5214–7104); the claims about these results in the extended abstract, the Introduction and
the Conclusions. The numerical studies were not audited.

Method: six reviewers, one per topic, read the statements and proofs line by line and redid the computations by
hand, with sympy or with small numerical checks. A seventh reviewer compared the claims of the summary texts with
the statements. Each finding below was checked against the source. The manuscript was not modified.

Status: the corrections were applied on 13 November in the simplest form; see RESEARCH_CONTEXT.md. The version audited is `paper/final.tex` of commit 772366a.

Line numbers are source lines of `final.tex` at the time of the audit (after the integration of the Overleaf
changes of 13 November).

## 1. Summary

- No statement of the paper was found false, with one exception. The rate of `prop:lfp` in the case
  T_∞ ≠ 0 rests on a cited theorem whose general statement fails (finding M1). The case T_∞ = 0, which covers
  `prop:constant` and the bounds under `eq:constrained-hessian`, is not affected.
- The two proofs rewritten by the co-author on 13 November were checked. The proof of Theorem A4.6
  (`mart:c:thm:sharp-upper-bound`) is correct, and [MR16, Theorem 1.1] applies there. The proof of Proposition
  A5.4 (`mart:prop:pointwise`) is correct but leaves its key identity unproved (finding A5-1).
- The other findings are minor: missing hypotheses in statements, short missing steps, claims of the summary
  texts that are stronger than the statements, and symbols with two meanings.

## 2. Major findings

**M1. `prop:lfp`, case T_∞ ≠ 0: the cited theorem does not give the projected rate.**
- Location: lines 5615–5618, "For every $\spr(T-T_\infty)<c<1$, $\|(I-T_\infty)(z^\ell-z_*)\|_2=O(c^\ell)$";
  line 5751, "Lemma 5.4 and Theorem 5.6(i) of that reference give $T_\infty$ and the projected error bound";
  consequences at lines 2592 and 5588–5590.
- Problem: the general statement of [LFP17, Theorem 5.6(i)] fails when M^∞ ≠ 0. Counterexample: G = 0 and
  J(x,y) = y²/2 + x⁴ + (x²+y)₊³. J is convex and C², with unique minimizer 0 and ∇²J(0) = diag(0,1). With G = 0,
  DR is the proximal-point iteration z_{k+1} = prox_{γJ}(z_k). Then M^∞ = diag(1,0) and
  ρ(M − M^∞) = 1/(1+γ). For γ = 1 and z_0 = (0.5, 0.1), the component (I − M^∞)z_k = y_k satisfies
  y_k ≈ −0.048/k² (computed to k = 400), which is not O(c^k) for any c < 1. According to the reviewer, the
  proof in the reference (its Appendix C.5) uses ‖(Id−M^∞)ψ_j‖ = o(‖(Id−M^∞)(z_j−z*)‖), whereas its
  Proposition 5.2 gives only ‖ψ_j‖ = o(‖z_j−z*‖). The reviewer read arXiv:1606.02116v6. I checked the
  counterexample numerically but did not read the reference.
- Proposed correction (reviewer's sketch, not checked in detail): in the present problem, every direction of
  ker(I−T) is an exact fixed-point direction of the DR map near z_*. (a) A direction of S⁰ ∩ ker(I−R) vanishes on
  the zero blocks and lies on the flat ray of each positive action pair; since ∇a is 0-homogeneous,
  z_* + tδx is a fixed point. (b) A direction of (S⁰)^⊥ ∩ ker R is supported on the zero blocks, where the
  proximal map is locally constant under `eq:dr-strict-input`. Hence the remainder of the linearization is
  o(‖(I−T_∞)(z−z_*)‖), which gives the projected rate and also the full rate ‖z^ℓ−z_*‖ = O(c^ℓ). Either write
  this argument, or keep [LFP17] for T_∞ = 0 only and revise lines 2592 and 5588–5590.

**M2. Extended abstract: the certified errors are per step, not per trajectory.**
- Location: line 296, "and computations of geodesics and modified JKO trajectories with certified optimization
  errors."
- Problem: each certificate concerns one discrete problem, with the computed input density of the step. Line 2926
  and lines 5176–5178 say that this does not bound the error of the complete trajectory.
- Proposed wording: "…and computations of geodesics and modified JKO trajectories, with a certified optimization
  error for each geodesic and for each step of selected trajectories, given the computed input density of the
  step."

## 3. Certificate of the entropic steps (main text versus Appendix F)

**C1. The main text states the certificate with D_τ and `eq:gap`, which assume an input of mass one.**
- Location: lines 2919–2921, "Enclose $J_\tau(\nu)$ and $D_\tau(\chi)$ … By \eqref{eq:gap},
  $J_\tau(\nu)-H_\tau^*\le\eta$."
- Problem: the stored input has quadrature mass ς ≠ 1 in general (line 6903). For ς ≠ 1,
  D_τ(χ + c𝟙) = D_τ(χ) + c(ς−1), so D_τ is not a lower bound. The validation algorithm (lines 7788–7790) and
  Appendix `app:mass` correctly use D_{τ,ς}. The error is in the description, not in the computation.
- Related: J_τ is defined only on P_M (line 2857) but is applied to a density of mass ς (line 2919, caption of
  `tab:reporteddual` at line 2910). The caption of `tab:baseline-validation` (line 4171) attributes the density
  bound to `prop:gap`; it is the bound √(2ςη) + |⟨ν_cand,1⟩_M − ς| of `app:mass`. Line 2878 says that the
  multipliers used have mean zero; the IPM and DR multipliers are not centered. The positivity ν_cand > 0
  required by `eq:elimination` is not stated in the main text.
- Proposed correction: at line 2920, use D_{τ,ς} of `eq:dualmass` and J_{τ,ς}, and conclude
  "J_{τ,ς}(ν) − H_ς^* ≤ η and ‖ν − ν_ς^*‖_{1,M} ≤ √(2ςη) (`app:mass`)"; keep `eq:gap` for ς = 1; correct the
  caption of `tab:baseline-validation`; remove or qualify the mean-zero sentence.

**C2. `app:mass` uses existence, positivity and a KKT multiplier for an input of mass ς.** Lines 6918 and 6923.
`prop:positive` and `app:gap` assume ν^old ∈ P_M^+. One-line reduction: for ⟨μ,1⟩_M = 1,
H_τ(ςμ, ςm) = ς H_τ(μ, m) + 1 − ς + ς log ς, and the constraint becomes Lm = μ − ν^old/ς. The problem of mass ς
is the unit-mass problem for the input ν^old/ς, and D_{τ,ς}(χ) = ς D_τ[ν^old/ς](χ) + 1 − ς + ς log ς.

**C3. "For a maximizer χ* of D_τ, ν_{χ*} = ν*" (line 4726)** is proved in `app:gap` only for the multiplier
built from the first-order conditions. For any maximizer χ̃, the square-completion identity at (ν*, m*) gives
0 = KL_M(ν* | ν_χ̃) + (1/2τ)⟨(m* + τν* Lχ̃)²/ν*, 𝟙⟩_M, hence ν_χ̃ = ν*. Since s(χ + c𝟙) = s(χ) + c𝟙, the
quantity ε_s depends on the representative of χ*.

**C4. Rounded symbol (line 2918).** `prop:positive`, `prop:gap` and `app:mass` are stated for
L̂(k) = −4π²k². Their proofs use only three properties: L is self-adjoint for ⟨·,·⟩_M, ker L = ℝ𝟙, and the range
of L is the set of mean-zero vectors. State that L̂_round has these properties.

**C5. Lines 7089–7090** justify the normalization of computed densities by the invariance of the DLSS equation.
The computed densities come from the discrete entropic step, so the justification is the discrete mass
homogeneity of lines 4673–4674 (or the identity of C2).

**C6. `lem:vacuumcriterion`.** The hypothesis α_w ≤ 1 is not used. The application at line 7003 uses
A_w = 1/(√3 h_M), which depends on M, whereas the lemma asks for constants independent of M; state that the
inequality of the proof holds for each M with M-dependent constants. The scalar s of `app:positive-dual`
(lines 7035–7039) collides with s(χ) of `eq:gibbs`.

## 4. Part A1 and Appendix J (signed geodesics)

All statements hold as written. Checked: the time-kernel bound (also on 20,000 random parameter choices), the
partition, commutation and contraction identities of the Fourier averaging (M = 3, 4, 5, 8, 13, 16), the recovery
factor (1+2√h)/(1−4√h), and the bridge costs of the corollary.

1. `geo:cor:grid-endpoints`, line 922, "$\nu_M^0,\nu_M^N\ge c\one$ for some $c>0$": the proof needs c
   independent of M (lines 8497–8499 and the bridge cost e_M²/(cδ)). The hypotheses imply μ^ℓ ≥ c dx
   (line 8499), whereas line 933 says "no regularity of the endpoint measures is assumed". Write "for some c > 0
   independent of M" and add "The hypotheses imply μ^ℓ ≥ c dx."
2. `geo:lem:space-time-action`, line 7900: the lemma is stated for a compact space Q and in one direction
   (finite action ⇒ W = dt⊗m_t). It is used on ℝ (line 7949) and in the converse direction (lines 626–631 and
   8225–8234). State the duality on Polish spaces and add the converse.
3. Lines 8475–8478: convergence in the distance of 𝒳 needs Q_Mφ → φ uniformly over the unit ball of C⁴, while
   `geo:lem:positive-fourier-map` gives it for one test function. One sentence: ‖Q_M‖ ≤ 1 and pointwise
   convergence give uniform convergence on compact subsets of C(𝕋), and the unit ball of C⁴ is compact in C(𝕋).
4. `geo:rem:positive-extension`, lines 793–795: with m ≥ 0 on 𝕋, attainment needs the constrained value to be
   finite. The heat construction of `geo:prop:heat-semigroup-hypotheses` does not give this (its connectors have
   signed momentum).
5. Lines 8142–8145: N_0 depends on ε, so the family to which Arzelà–Ascoli is applied changes with ε. Rephrase:
   for each ε, the finitely many sublevel sets with N < N_0(ε) are compact, so the whole family is equicontinuous.
6. Lines 8062–8064: cite `geo:eq:time-kernel-bound`, which gives the factor 1 + 2h/ε.
7. Symbols with two meanings: ω (variable of Ω and weight ω_k), μ_1 in `geo:eq:action-monotonicity` (also the
   marginal at time 1), e_j / e_k / e_M, ε (Step 1 tolerance and averaging parameter), K (time kernel, Fejér degree,
   tail cutoff), r (order in (G2), Fejér index, residue r_M(k)), P_s / P_M, Q / Q_M, w. The superscript of ν_M^N
   suggests a dependence on N. `geo:eq:action-monotonicity` is never used.

## 5. Part A2 and Appendix K (modified JKO scheme)

All statements hold as written, and each conclusion of `jko:thm:main` follows under (E1)–(E3) and (P). The
energy inequality carries ½∫∫ρ|∇²ξ|², half of the formal dissipation; this is correct as stated.

1. Remark "Role of the positivity floor", lines 1157–1160, "used at four points": (P) is also used to define the
   potential (`jko:lem:duality`, `jko:lem:first-variation`) and for the uniform bound of f′(ρ̄_τ) in L^{q_{c_T}},
   which gives the uniform integrability needed by Vitali. List all uses. The same remark writes ρ_τ, which is not
   defined, for ρ̄_τ.
2. Line 1060 versus lines 8906–8908: in (P), c_T is the floor on [0,T]; the appendix redefines c_T as the floor on
   [0,T+1], because ρ̄_τ on (0,T) takes values up to time T+τ. The exponent q_{c_T} at line 1060 is therefore not
   the one proved. The statements of `jko:lem:fprime-translations` and `jko:lem:rho-space-translations` omit the
   range of τ. A floor that holds only up to a finite time T* is not covered; the proof gives the results on
   (0,T) for T < T*.
3. Remark at lines 1144–1146: "Transferring … to the metric JKO scheme requires a bound on |G_DivDiv − G_fr|".
   Such a bound is not shown to be necessary, and it would not be sufficient: the metric scheme has different
   minimizers, and the proof uses the Euler–Lagrange system. Proposed: "One possible route is a comparison of the
   two costs and of their first variations near the iterates of the metric scheme; whether it holds is open."
4. `jko:thm:main`, line 1064: add E(ρ_0) < ∞ to the hypotheses (it is part of the definition of the scheme at
   line 1022).
5. Line 1105: for a candidate density that vanishes on a set of positive measure and f′(0+) = −∞, ξ is not in
   L¹_loc, so the uniqueness class is not defined. Define it with f′(ρ) ∈ L¹_loc, or with ρ ≥ c_T on (0,T).
6. B denotes the dual test field (line 8560), the signed flux √ρ̄ ∇²φ (lines 9207–9209) and the tensor
   diffusivity of the positive scheme (lines 1194, 9432).

## 6. Parts A3–A4 and Appendix L, first half (martingale geodesics)

All statements hold as written. The proof of `mart:c:thm:sharp-upper-bound` rewritten on 13 November was checked
step by step and is correct. [MR16, Theorem 1.1] (read in arXiv:1308.2418) gives, for a càdlàg local martingale
with values in a separable Hilbert space and every p ∈ [1,∞), E[M,M]_τ^{p/2} ≲_p E sup_{t≤τ} ‖M_t‖^p ≲_p
E[M,M]_τ^{p/2}. The proof uses the lower inequality with p = 4 for M_t = X_{(σ_k+t)∧σ_{k+1}} − X_{σ_k}, so the
constant does not depend on N, d, ε, δ, K or γ. Optionally, name this martingale in the proof, or replace the
citation by the Itô argument of `mart:c:lem:continuous-bdg`.

1. Lines 1647–1648, 1859–1861, 9671, 9690, 10124: 𝖦⁺_1 denotes the continuous problem (`mart:eq:positive-eulerian`
   with horizon 1) but also reads as the discrete problem 𝖦⁺_N (`mart:eq:positive-midpoint`) with N = 1. The two
   values differ: for μ = δ_0 and σ = (δ_{−b} + δ_b)/2, the one-cell discrete value is +∞
   (`mart:rem:discrete-variables`), while the continuous value is finite. Use distinct symbols.
2. Lines 1880–1882, "have exactly the same value": `mart:eq:common-continuous-value` gives 8𝖦⁺ = MB². Write
   "have values related by 8𝖦⁺_1 = MB²_1 and the same minimizers".
3. Paragraph added on 13 November, lines 1829–1835: the proof does not use the Dambis–Dubins–Schwarz theorem. It
   samples X directly at exits from balls of squared radius h_k² = (1+ε)τ a_{σ_k} (line 9993), where a is a
   regularized adapted version of R (R itself cannot be evaluated at stopping times), and the argument is the same
   in every dimension. The representation X_t = X_0 + B_{Q_t} also needs an enlarged probability space. Proposed:
   "The proof, valid in every dimension, samples X at exit times from balls of squared radius (1+ε)τ a_{σ_k},
   where a is a regularized adapted version of R; a reserve of θN steps reaches the prescribed terminal marginal
   with vanishing additional action. In dimension one, by the Dambis–Dubins–Schwarz theorem (on an enlarged
   probability space), this amounts to sampling a Brownian motion at exits from intervals."
4. Lines 1797 and 1800: C_4 is used in the body but defined only in the appendix (line 9760, C_4 = (32/3)²).
5. Remark `mart:rem:dyadic`, lines 1774–1775: "contains the dyadic compactness and Fokker–Planck results with their
   original constants" refers to results that are not in the document. Line 1767 writes tr A_t for tr A^N_t.
6. `mart:g:thm:sharp-triangle` is never referenced; its convex-order hypothesis is not needed.
7. Symbols with two meanings: B (matrix measure and time test function in the proof of `mart:c:thm:compactness`,
   event, increments, Brownian motion); σ (terminal law and stopping times σ_k, both in the bound at line 10082);
   a_t (regularized rate in the proof of A4.6, covariance field elsewhere, block index a_j); π(s) (time map, also
   couplings); the event G_N next to the value 𝖦⁺_N; R_t (rate) and R, R_h (space–time measures).

## 7. Part A5 and Appendix L, second half (martingale minimizing movements)

All statements hold as written. The constants were recomputed with sympy (tr A = −λ_min/2, the limit rate
−V″/(4η), the factor 8η, κ = 8η, the quadratic example), and the cell-problem asymptotics were checked numerically.

1. Proof of `mart:prop:pointwise` rewritten on 13 November, lines 10235–10241: the identity
   f**(0) = inf{∫f dK : K centered} is the second assertion of the proposition and the key step of the proof, but
   it is stated without proof; only "≥" is Jensen. In addition, f** is the largest lower semicontinuous convex
   minorant, not "the largest convex function below f". Three-line proof: let g(u) = inf{∫f dK : ∫v dK = u};
   g is convex (by mixing) with f** ≤ g ≤ f < ∞ (Jensen), and a finite convex function on ℝ is continuous, so
   g ≤ f**, hence g = f**. Also state that the infimum over 𝒫(ℝ) (line 10238) equals the infimum over 𝒫_4
   (line 2091), because f ≥ c|u|⁴ − C.
2. Line 2086 and line 10243: "V lower semicontinuous" allows V = +∞, and then a supporting affine function of f**
   at 0 may not exist (example: V(z) = z log z for z ≥ 0, +∞ for z < 0). State V: ℝ → ℝ, which holds under
   `mart:g:eq:F-assumptions`.
3. Statement at lines 2095–2096 and proof at lines 10291–10294: (a) the statement does not say that the coupling
   infimum is attained, but line 2033 uses the proposition for the existence of the M₄ steps; (b) the selection is
   only μ_k-measurable, whereas `mart:thm:oned` uses one measurable family for every step; (c) the measurability
   of x ↦ inf J_{τ,x} and the integrability of the right-hand side (needs μ_k ∈ 𝒫_2) are not addressed; (d) say
   in which convex set the minimizer is extreme (the centered probability measures).
4. `mart:thm:oned`, line 2114: the scheme produces a different family of minimizing kernels at each step, defined
   μ_k-a.e.; the proof works for step-dependent families because all bounds are uniform. Line 2133:
   "Equivalently" should be "Consequently"; state the mode of convergence and the uniqueness class of the PDE
   (uniqueness is proved only for the martingale problem, lines 10407–10412; derive it from superposition
   [Tre16, Theorem 2.5] as at lines 10624–10627). Lines 10389–10392 apply `mart:c:thm:compactness`, stated on
   [0,1] with τ = 1/N, on a horizon t_fin that τ need not divide; add the time change.
5. Line 1994, "For potential energies, … justify the corresponding limiting equations": both theorems are
   one-dimensional, `mart:thm:oned` assumes V uniformly concave, and the limits coincide with
   `intro-formal-gf` only for the normalizations 3M₄ (η = 1/2) and κ = 4. The tensor formula for d ≥ 2 is not
   justified.
6. Remark `mart:rem:high-d-cell`, lines 2256–2270 and line 10699: the time step is missing (the optimum is
   r = τλ_max/(4η) for the step-τ problem); "replacing ∂_xx with the Laplacian" is ill-typed, since Δ(D²V μ) is
   matrix-valued; write −(1/8η)∂_ij(∂_ijV μ). For quadratic V the claim is rigorous; for general V it is a
   cell-level computation; the sentence on the Frobenius action is formal.
7. Lines 2278–2279: `jko:prop:positive-compactness` holds on the torus under (E1)–(E2); the scheme of this section
   is on ℝ (line 1940 says it correctly).
8. `mart:c:cor:gradient-flow`, lines 2044–2059: the existence of the M₄ steps is assumed only in the text
   (line 2030); add it to the hypotheses.
9. Symbols with two meanings: m (concavity constant at line 2109 and momentum measure), D² (square of D at
   line 2212 and Hessians), K (increment law and the scalar 2𝒜_c; K* a minimizer and a bound), μ̄ (backward- and
   forward-constant interpolations), B (Brownian motion and −D²V), d (dimension and ‖D‖_∞), a, C. Lines 2009 and
   2016 use `mart:g:eq:linear-energy` and V_ext before their definition at lines 2069–2071.

## 8. Part B, discrete problems and Douglas–Rachford (Appendices A–D)

Apart from M1, the statements hold as written. Checked: `prop:geodesic-existence`, `prop:positive`,
`prop:step-consistency` (error/τ² tends to a constant numerically), `prop:drglobal`, the proximal maps (brute-force
minimization on 2000 random inputs), `prop:prox-error` (the bound is sharp), the vacuum subdifferential, the
projection formulas, `eq:poly` and `eq:rate` (sympy, and full matrices T for M ≤ 7), `prop:constant` and the
numerical values of the remarks.

1. Line 2563, "the conclusion of \cref{prop:drglobal} persists": `prop:prox-error` states only z^ℓ → z_* and
   x^ℓ → x_*; add y^ℓ = P_S(2x^ℓ − z^ℓ) → x_* by continuity of P_S.
2. Symbols with two meanings: s (s = log q at line 5397, s = v/q at lines 2596, 5552, 5717); d (endpoint vector,
   line 5986) and d_n (eigenvalues, line 6024) in the same formulas; F (geodesic objective and implicit-function
   map, line 5324); r (r = (1+b)⁻¹, spectral values of R, r_i, residual r_ℓ).

## 9. Summary texts (extended abstract, Introduction, Conclusions)

1. Lines 480 and 5204: `jko:prop:positive-compactness` holds on the torus, for the tensor scheme, under
   (E1)–(E2); it is cited in paragraphs on the martingale problem on ℝ and for "general nonlinear energies".
   Proposed (line 5204): "For nonlinear energies satisfying (E1)–(E2), the scheme \eqref{jko:eq:positive-scheme} on
   𝕋^d has the existence and weak compactness of \cref{jko:prop:positive-compactness}; on ℝ, and for the
   identification of the limit equation, an additional argument is required." Same change at line 480.
2. Lines 471 and 5193 (and line 1274 in the body): "For the present one-dimensional marginal computations, the
   momentum formulation avoids optimization over successive couplings". The only computation with m ≥ 0 is
   periodic and is not a martingale problem (`rem:martingale`, lines 4114–4115). Proposed: "In one dimension, the
   momentum formulation avoids optimization over successive couplings; the computations of Part B with m ≥ 0
   concern the periodic problem, which is not a martingale problem (\cref{rem:martingale})."
3. Line 496, "gives its exact convergence factor on the uniform geodesic": exact only for odd M and b = 1; a lower
   bound for other b (`prop:constant`). The extended abstract (line 337) states it correctly.
4. Line 445: `geo:thm:time-discrete-convergence` also assumes G_L(μ⁰, μ¹) < ∞; for ∂_xx this holds for all
   probability endpoints.
5. Line 5150, "The theorem gives weak convergence": of subsequences of minimizing paths.
6. Line 375 cites `mart:open:tensor-bb` for the convergence and the numerics of the momentum formulation in
   d ≥ 2; these are stated in `mart:rem:higher-bb` and `mart:rem:computational-scope`.
7. Line 358, "the dip time is therefore proportional to δ^{2/r}": the argument gives "of order δ^{2/r}" (between
   two positive multiples).
8. Line 341: `prop:gap` applies to the computed density normalized to unit mass, and ν* is the minimizer of the
   certified problem (with the rounded symbol for `tab:baseline-validation` and `tab:flowcontrast`).
9. Line 360: (P) concerns the continuous-space scheme; the grid computations show that the grid scheme violates a
   discrete minimum principle and do not decide (P) (the body says so at lines 5108 and 5120).
10. Line 287: "the mass is the only conserved quantity of the form ∫φρ_t dx" is true (∂_xxφ = 0 on 𝕋 forces φ
    constant) but is not stated in the cited proposition. Keep the citation on the finiteness clause only.

## 10. Possible strengthenings (reviewers' suggestions, not checked)

- Lines 2643–2644: `eq:rate` for even M. The Nyquist vector (−1)^i is a real eigenvector of L, and full-matrix
  computations for M = 4 and 6 agree with max{1/2, 1 − σ²_{M/2,1}}. A proof would remove the parity restriction.
- Line 5639: at a minimizer with positive densities and weights, `eq:constrained-hessian` holds if and only if
  the minimizing density path is unique (sketch: a nonzero direction of S⁰ ∩ ker 𝓗 gives a segment of
  minimizers, by 1-homogeneity of the action; conversely, a positive definite restricted Hessian gives a strict
  local minimizer). This would link T_∞ at positive geodesics to the uniqueness question of the remark at
  line 2393.
- Lines 1522–1524, "We do not see how to apply their proposed Gaussian normalization": according to the reviewer,
  [HT19, Section 6] (arXiv:1707.01493v2) conjectures liminf c^π = c̄_BB with c̄(a) = E c(√a Z). For c(z) = |z|⁴
  this limit is 3MB²_1, while `mart:c:eq:bb-convergence` gives 3𝔅_N → MB²_1, so the conjecture fails for this
  cost when 0 < MB²_1 < ∞. This could be stated as a consequence of `mart:c:cor:bb-convergence`.
- Part A2: the hypotheses are stronger than the proof uses (V, W of class C² where L¹ convergence of W∗ρ̄
  suffices; "strictly convex" is implied by f″ > 0).

Status of Section 10 (14 November): the first three items were applied at the author's request (even M, uniqueness
criterion, Huesmann–Trevisan question), after a numerical check of the even-M formula and a reading of [HT19, Section 6].
The unreferenced lemma `mart:g:thm:sharp-triangle` was deleted. The fourth item (hypotheses stronger than needed) was
not requested.
