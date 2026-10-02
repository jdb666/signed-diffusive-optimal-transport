Simulated referee report (AI model in the role of a referee with G. Carlier's expertise; not written by G. Carlier). Round 1.

**Manuscript.** A. Baradat, J.-D. Benamou, F.-X. Vialard, *Signed Diffusive Optimal Transport: Discrete Geodesics and Gradient Flows*, draft v2, submitted to *Numerische Mathematik*. Line numbers refer to the frozen text `V2_round1.txt`; LaTeX labels are given where useful.

## Summary of the submission

The paper studies E_L(µ⁰,µ¹) = inf ∫₀¹ A(µ_t,m_t) dt subject to ∂_tµ = Lm on 𝕋, for real Fourier multipliers L. L = ∂xx gives the diffusive transport of Matthes–Rott–Schlichting; L = −∂x is the reference case.

The paper proves Γ-convergence of the time discretization with midpoint densities, for arbitrary endpoints, under (H1)–(H3) (Thm 3.3). Assuming a positivity floor on the discrete solutions, it also proves that a one-step scheme with an arrival-frozen cost converges to weak solutions of ∂_tρ + div Div(ρ∇²ξ) = 0, hence of DLSS (Thm 3.7, App. A).

It then eliminates the momentum in a Fourier-collocation grid problem (Sect. 4) and analyses the conditioning of the reduced Hessian and of Douglas–Rachford (Sect. 5). Finally it proposes a softmax-parametrized Newton–Krylov method with dual lower bounds (Sect. 6) and reports experiments (Sect. 7).

## Overall assessment and recommendation

**Recommendation: major revision.**

I checked line by line Sect. 2, the whole proof of Thm 3.3 (Lemmas 3.4–3.5, the constants in (26), (29), (30), the diagonal argument), App. A, and Props 4.5–4.6, 5.2, 5.6 and 6.1–6.6. In Props 6.5–6.6, Rockafellar's Cor. 28.2.2 applies as used: f₀ is finite on its convex domain, the constraints are affine, and a feasible point lies in the relative interior. I found no false step. The kernel comparison (13) is an effective device for controlling the midpoint densities of the semigroup connectors. The problems lie elsewhere:

- (a) Thm 3.7 is conditional on an unverified property of the discrete solutions, and it concerns a scheme that is not the minimizing movement of the distance studied.
- (b) Nothing relates the grid problem that is actually solved to the continuous one.
- (c) The claims of Sect. 5 on splitting and preconditioning are not supported by what is proved, and partly concern an operator the method does not use.
- (d) The numerics suggest interior vacuum along diffusive geodesics. If this is confirmed, the hypotheses of the Newton theory fail.
- (e) Some numerical conclusions exceed what is certified.
- (f) The positioning in the literature is insufficient.

A few statements are also slightly stronger than their proofs.

## Major comments

**1. Theorem 3.7 is conditional, and it is not about E_{∂xx}** (l. 341–352, 368–376, App. A; `thm:jko`, `hyp:floor`, `rem:jko-scope`).

(a) *The floor.* Assumption 3.6 is a hypothesis on the output of (19), uniform in τ, and four steps of the proof rest on it (Remark 3.10). No case other than ρ₀ ≡ 1 is given in which it holds. For f(r) = r^γ and V with a large oscillation, the minimizer of 𝓕 vanishes on an open set, so a floor uniform in T is not to be expected. Degenerate fourth-order equations of this type are not known to preserve positivity. The generality of (E1)–(E3) is therefore largely formal. Please:

- say for which energies the floor is expected;
- write, in the abstract and at l. 28–31, "assuming a lower bound on the discrete solutions, uniform in τ".

(b) *Part of the floor can be proved.* D²_fr(ρ^τ_k,·) is convex and D_fr(ρ^τ_k,ρ^τ_k) = 0. The variation ρ_ε = (1−ε)ρ^τ_{k+1} + ερ^τ_k therefore does not increase the transport term: it lowers it by at least εD²_fr(ρ^τ_k,ρ^τ_{k+1})/(2τ). On {ρ^τ_{k+1} > 0}, convexity bounds the difference quotient of ∫f by f(ρ^τ_k) − f(ρ^τ_{k+1}). If f'(0+) = −∞, this gives ρ^τ_{k+1} > 0 a.e. whenever ρ^τ_k > 0 a.e., hence for every k by induction. Please add this argument. Please also discuss whether a τ-dependent floor follows at each step. For W2 the relation log ρ + φ/τ = const, with φ Lipschitz, provides one; here the term (τ/2)|∇²φ|² in (33) is the obstruction.

(c) *What the scheme is.* By Lemma 3.9, D²_fr(µ,ν) is the squared dual norm of ν − µ in Ḣ²_ν. So (19) is an implicit Euler scheme for the gradient flow of 𝓕 in a metric frozen at the new point. It is the diffusive analogue of the "implicit linearization of the Wasserstein distance" of Cancès–Gallouët–Todeschi (Numer. Math. 2020), who prove convergence for the Fokker–Planck equation (see also Benamou–Carlier–Laborde, ESAIM Proc. 2016). Please say so. The title, the abstract ("minimizing movements for this distance") and l. 28 should not suggest a minimizing movement for E_{∂xx}.

(d) *Novelty of App. A.* Please explain what is new relative to:

- existence proofs for DLSS by time-discrete schemes: [JM08]; Jüngel–Pinnau (SINUM 2001); Bukal–Emmrich–Jüngel (Numer. Math. 2014); Düring–Matthes–Milišić (DCDS-B 2010); Matthes–McCann–Savaré (CPDE 2009);
- the convergence result of [Mat+25].

Several of these assume no uniform floor, because the dissipation ∫ρ|∂xx log ρ|² controls ∫|∂xx√ρ|². Please explain why the extra term in (33) blocks that route.

(e) *The uniqueness clause* (l. 351–352, "at most one solution in this class"). Name the class (ρ ≥ c_T, √ρ∇²ξ ∈ L², energy inequality) and cite a uniqueness result, or remove the sentence. Note that [JM08] prove non-uniqueness of weak solutions, while Bleher–Lebowitz–Speer (CPAM 1994) give positive classical solutions locally in time for positive data.

**2. No convergence result for the grid problem** (Def. 4.1, l. 423–426, Sect. 7.3, l. 906–907).

All computations solve the grid problem, with truncated symbol and nodal action; the only convergence theorem is semi-discrete in time. The paper already contains what is needed for Γ-convergence as M → ∞ at fixed N:

- *Liminf.* Use (35). For smooth φ, L*_M applied to the samples of φ converges uniformly to L*φ, because aliasing is controlled by (H2).
- *Limsup.* Regularize with P_a as in Lemma 3.4 and sample. The optimal momenta are C∆ν^j + c_j both before and after discretization, and the nodal quadrature of smooth positive data converges.
- *Endpoints.* Take samples of P_{a_M}µ^i with a_M → 0 slowly.

Combined with Thm 3.3, this yields convergence of fully discrete values along some M(N) → ∞. Otherwise the paper must state plainly that the computed values are not shown to approximate E_L, and Sect. 7.3 cannot be read as a convergence study (see 6(b)).

**3. Section 5 does not show why proximal splitting is slow** (abstract; l. 32–39, 578–598, 635–640; Tables 2–3).

(a) *Mismatch of operators.* Prop. 5.2 concerns J'' in the node variables at the uniform constant path. DR (47) runs on U = (ν,m,q), where F is degenerate (Prop. 5.3(i): zero eigenvalue along (q,m)) and ι_𝒦 is non-smooth. Lemma 5.4 treats the reflected resolvent of a single quadratic. None of these is the DR operator, as the authors concede (l. 636–637).

(b) *The observed rate.* The observed decay is a power law, g ∝ k^{−1.03} for ∂xx and k^{−1.58} for −∂x (Table 3). A linear model can produce power laws through the spread of per-mode contraction factors, so this is no contradiction. It does make the exponent a prediction of the model, and that prediction is untested.

(c) *A rigorous substitute is feasible.* At the uniform constant path, replace F by its second-order expansion (quadratic in m, flat in q). DR becomes linear and commutes with translations. Since P_𝒦 is diagonalized by the DFT in space and the DST in time (l. 510–511), the iteration splits into small blocks indexed by (k,n). The spectral radius, the optimal γ and the decay exponent can then be computed and compared with Table 3.

(d) *The relaxation is avoidable.* DR solves a relaxation in which interior nodes can be negative (l. 525–534). Adding Σ_j ι_{ν^j≥0} to F keeps the prox separable (it becomes clipping) and removes the relaxation at no cost. Part of the gap in Tables 2–3 may be due to the relaxation and the projection step.

(e) *The baseline.* The baseline is a single non-accelerated DR with one step size; how were γ = 204.8 and 409.6 chosen? Please compare with ALG2 of [BB00] (DR on the dual, standard here), a preconditioned primal–dual method and, above all, an interior-point method [Fac+24]. The latter is the natural second-order competitor and also yields duality gaps. The sentence at l. 665–667 ("a barrier method … solves a perturbed problem instead") misdescribes path-following methods.

Either supply (c) and (e), or present the claims of the abstract and of item (iii) as heuristics.

**4. Props 5.2 and 5.6 versus the operator that is preconditioned** (l. 34, 543–568, 609–640, 676–682, 707–720; `prop:spectrum`, `prop:no-fourier`, `prop:block-inverse`).

(a) *Uniform versus constant path.* Prop. 5.2(i) is for the path equal to the uniform density at all times, whereas the abstract, l. 34 and l. 893 say "a path constant in time". At any constant path ν^j ≡ ν one has κ = 0 and

J'' = h⁻¹D*D ⊗ H_ν, with H_ν = C*W_νC (notation of Prop. 6.3),

so cond J'' = cot²(π/2N)·cond H_ν. Stating this lets Prop. 5.6 apply to the space–time Hessian at every constant path.

(b) *Density versus logit coordinates.* Prop. 5.6 concerns the one-cell spatial operator, in density coordinates, at zero momentum. The method, however, preconditions H₊ = DS*J''DS (l. 711–720). There, by l. 680–682, small densities create flat rather than stiff directions. Hence "by Proposition 5.6, not the weights" (l. 719–720) and the corresponding sentence of the abstract do not follow for the operator in use. One expects an obstruction of order ν_max/ν_min in logit coordinates. Please prove it, or restrict the claim to J'' in density coordinates.

(c) *Prop. 6.3 is unused.* It suggests a non-Fourier preconditioner that does see the weights:

P⁻¹ = h(D*D)⁻¹D* diag_j(L M_{ω^j} L*) D(D*D)⁻¹.

This preconditioner is exact at every constant path, costs O(NM log(NM)) per application, and can be conjugated by DS for the logits. Please test it, or else remove Prop. 6.3.

**5. Positive minimizers may not exist** (l. 652, 664, 670–691, 732–747; Tables 1, 4, 5; Figs 2–3).

For convex E, Ĵ has a critical point iff the grid problem has a minimizer with positive nodes (Props 4.5(iii), 6.1(iii)). The existence of such a minimizer is not proved.

*Case (b), Boltzmann entropy.* Positivity is immediate: along ρ_ε = (1−ε)ρ* + ερ^τ_k the reduced action is convex, whereas the entropy has slope −∞ at a zero of ρ*. Please add this.

*Case (a).* The evidence points the other way:

- The endpoints are bounded below by 0.04–0.14, yet min ν along the diffusive geodesics is 5·10⁻⁶–4·10⁻⁴, with no monotone trend in M (Table 5).
- The sign changes of κ occur at the smallest densities (Table 4).
- At these points κ^j *jumps* (Fig. 3), and its distribution is stable under refinement (Table 5).

For L = ∂xx, m^j = C∆ν^j + c^j𝟙 is Lipschitz in x. A persistent jump of κ^j = m^j/(hν̄^j) at x₀ therefore forces ν̄^j(x₀) → 0. The computations thus suggest interior vacuum. This is consistent with the equation: at an interior zero of ρ, where also ρ_x = 0, one has ∂_tρ = κρ_xx. This does not preserve positivity where κ < 0. If so:

- the grid minimizers approach vacuum as M grows;
- Ĵ may have no critical point, and Prop. 6.4 is then empty;
- the stopping test is screened by ν (52), so the reported values of min ν reflect the stopping rule;
- the limit is non-smooth, which is consistent with second order in space (6(b)).

Please:

- (i) state positivity of the minimizer as a hypothesis of Prop. 6.4 and of the claim at l. 664;
- (ii) investigate the vacuum question: min ν under refinement in N and M, and the structure of κ;
- (iii) check "J'' positive definite on T" at the computed solutions, e.g. through the smallest eigenvalue of the preconditioned H₊. It is not automatic. J''[w,w] = 0 means that C∆w^j − (h/2)κ^j(w^j+w^{j+1}) is constant for every j. Propagating from w⁰ = 0, this recursion forces w = 0 whenever the maps w ↦ Cw − (h/2)κ^jw (ℝ^M₀ → ℝ^M/ℝ𝟙) are invertible. That invertibility is not evident for ∂xx: at M = 63, |p(K)|⁻¹ ≈ 2.6·10⁻⁵ is much smaller than (h/2)|κ^j| ≈ 4·10⁻⁴, and κ^j changes sign;
- (iv) discuss the W2 creneau run: it stops at k_max with ‖g‖∞ = 10⁻⁵ and gap 1.1·10⁻² (Table 1), and Fig. 2 shows oscillations near t = 0 and t = 1.

**6. What is certified, and what the refinement data support** (abstract; l. 783–794; Sect. 7; Tables 5–8, 10; l. 898–905).

(a) *Values, not paths.* The brackets certify values of the discrete problems, computed in floating point. Since G is not strongly convex, "certified geodesics" (abstract, title of 7.1) should read "geodesics with certified values". For one step of the scheme more is available. One has H(ν) − H(ν*) − ⟨log ν*+1, ν−ν*⟩ = KL(ν‖ν*) ≥ ½‖ν−ν*‖²_{L¹} (Pinsker). The rest of the objective is convex and ν* > 0 (comment 5), so the first-order condition at ν* gives ½‖ν−ν*‖²_{L¹} ≤ G(ν) − G* ≤ J_UB − D_LB. Reporting this bound would certify the computed steps and test the 1.4·10⁻³ discrepancy between the two step solvers (l. 866–868).

(b) *Space refinement.* All increments of Table 7 are below the brackets, whose relative gaps reach 3.7·10⁻². Moreover, the same discrete problem (∂xx, M = 63, N = 64) appears in Tables 1, 6 and 7 with three upper bounds:

| Case | Table 1 | Table 6 | Table 7 |
|---|---|---|---|
| peaked (×10⁻³) | 1.533851 | 1.533847262 | 1.5338561 |
| diffuse (×10⁻⁵) | 6.321705 | 6.321141748 | 6.321375 |

The spread (≈ 9·10⁻⁹ and 6·10⁻⁹) measures the optimization error left by the stopping rule. It exceeds the last diffuse increment (4.3·10⁻⁹) and is 18 % of the last peaked one. So the factor 5.3 (l. 848–850) is meaningless and the factor 4.0 is uncertain. Please redo Table 7 with the settings of Table 6, or remove "and in space" at l. 851–852 and 900–902.

(c) *Time refinement.* Report the certified intervals. For the peaked case, G*(32) − G*(16) ∈ [1.28, 1.32]·10⁻⁶ and G*(64) − G*(32) ∈ [2.30, 3.30]·10⁻⁷, so the certified ratio lies in [3.9, 5.7]. The dagger rule of Table 6 holds for positive increments; for a negative increment, the relevant bracket is that of the previous row.

(d) *The minimum principle.* The claim "the flows of the DLSS equation violate the minimum principle" (l. 904–905, 880–885) rests on discrete flows whose error in the transient is 3.4·10⁻¹ in sup norm (Table 10), and the minimum decreases precisely there. Either show that min_x ν(t) converges under refinement in τ and M, or attribute the observation to the discrete flows.

(e) *Floating point.* Table 8 reports a negative relative gap (−2.0·10⁻⁸) where the step value is about 10⁻⁹. Please report absolute gaps, estimate the floating-point error of J and 𝒟, and define "certified" once.

(f) *Lower bounds for E_L.* For every smooth χ with ∂_tχ + ½(L*χ)² ≤ 0 (with the sign convention of (56) reversed), E_L(µ⁰,µ¹) ≥ ∫χ₁dµ¹ − ∫χ₀dµ⁰. A discrete multiplier, interpolated and corrected into a subsolution, would therefore give a rigorous lower bound for E_{∂xx}. At least state the continuous dual, and identify (56) as its discretization.

**7. Positioning in the literature** (l. 49–55, 111–113, 139–142, 730–731).

Please discuss:

- *Discretizations of dynamic OT with arbitrary endpoints:* Lavenant (Math. Comp. 2021), Erbar–Rumpf–Schmitzer–Simon (Numer. Math. 2020), Carrillo–Craig–Wang–Wei (FoCM 2022). Remark 2.6 should say whether the W2 analogue of Thm 3.3 follows from these works.
- *Linearized JKO schemes* (1(c)) and *DLSS schemes* (1(d)).
- *The martingale Benamou–Brenier problem* (Huesmann–Trevisan, Bernoulli 2019; Backhoff-Veraguas–Beiglböck–Huesmann–Källblad, Ann. Probab. 2020). It is (2) with κ ≥ 0, and M ⪰ 0 for d > 1. The present problem is its signed version.
- *The real line versus the torus.* On ℝ the constraint preserves the mean, so E_{∂xx} < ∞ requires equal means, whereas on 𝕋 every pair is at finite distance (Prop. 2.5). Please remark on this near l. 111–112 and check the normalization against [MRS25].
- *[BBV26].* This is unpublished work by the same authors on the same method. What is new here?

## Minor comments

1. **l. 66–69, 104–108.** A multiplier with an arbitrary symbol does not act on distributions, and (11) needs L*φ ∈ C for smooth φ. Put the growth bound (H2) into the definition.
2. **l. 77–80, 168–169, 253 (Lemma 2.2).**
   - Prop. 2.8 and Thm 3.3(ii) use the converse of the last assertion: 𝔄(dt⊗µ_t, dt⊗m_t) = ∫A(µ_t,m_t)dt for measurable families. This requires a jointly measurable version of dm_t/dµ_t. State both directions.
   - For (8) and (29), mention the measurability of ω ↦ A(µ_ω,m_ω).
   - At l. 93–94, homogeneity follows from the linearity of the bracket in (R,m).
   - The lemma is classical (Bouchitté–Buttazzo); a reference suffices.
3. **l. 143–145.** Define ‖·‖_{C^q}: the facts used at l. 312–313 (convexity, translation invariance) depend on it. **l. 146:** "Two estimates" has three items.
4. **l. 157–160.** Testing (11) with φ(x)ζ(t), φ ∈ C^q and ζ → 𝟙_{[s,t]}, requires a density argument in C^q (via (ii)) and continuity of µ at s,t ∈ {0,1}.
5. **l. 114–124.** Give examples other than ∂xx.
   - For L = −(−∂xx)^{α/2} with α ∈ (1,2], the scaling and unimodality of symmetric stable densities give (13) term by term after periodization, with C* = 1 and β = 1/α.
   - For −∂xxxx, π_s is not positive.
   - (H3) forces Re p(k) < 0 for k ≠ 0, which implies (34).
6. **l. 178, 186.** D²_fr is twice the one-cell action of Sect. 3 (𝒜 = 2A). Say which property needs "after addition of an affine function" (f ≥ 0); the addition changes 𝓕 by a constant on 𝒫.
7. **Notation clashes.** The most serious are:
   - 𝓕, which is both the energy (18) and the geodesic functional (l. 218–219, Thm 3.3);
   - 𝒞, which is both L⁻¹ and the convex set of Prop. 6.5, in one sentence (l. 764–767);
   - τ = n̄h (l. 297–310), which collides with the time step of (19).

   Less serious: T (horizon, tangent space at l. 412, translation T_y at l. 1000, next to 𝕋); h (also the perturbation in Lemma A.1); N, 𝒩 (l. 235, 408) and N = ∇²u (l. 939); M (grid size, matrix measure, M_ω); q (Sobolev order, q^j, q_c).
8. **l. 358–361 (`lem:duality`).**
   - Uniqueness of Φ is proved in Ḣ²_ρ, the completion of smooth functions, but it is claimed among all mean-zero Φ with ∫ρ|∇²Φ|² < ∞. The two classes agree if smooth functions are dense in the weighted space. This is not automatic for d ≥ 2 when ρ is only bounded below and integrable. In d = 1 it follows from (ρΦ'')'' = ν − µ.
   - Restrict the statement, or add the argument.
   - Say that ⟨ν−µ,η⟩ denotes the extended pairing (needed for d ≥ 4).
9. **l. 343–344.** The assumption excludes initial data with vacuum (hence ε = 10⁻³ in (59)); say so.
10. **l. 1014–1019.** The mollification step needs limsup_τ sup_{|y|≤ε}, which the explicit bound of l. 1009 gives but (68) as stated does not. At l. 1019 the limits should be taken in the order ε, then δ and τ.
11. **l. 1048–1051.** The energy inequality holds for every t: ρ̄_{τ_n}(t) ⇀ ρ(t) for all t, and the internal energy is weakly lsc. Also comment on the factor ½, which makes the inequality weaker than De Giorgi's.
12. **l. 531–534.** Projection on P̄_M can create zeros; if ν̄^j_i = 0, formula (39) is undefined (Remark 4.4). Say how the feasible path is built.
13. **l. 566–568.** The experiments use M = 63, where (p_max/p_min)cot(π/128) ≈ 1.3·10³ (−∂x) and 3.9·10⁴ (∂xx). Quote these values.
14. **l. 580–582.** State the Giselsson–Boyd result precisely: the smoothness and strong-convexity constants of one function, the optimal metric and step, and tightness for some instances.
15. **l. 605–613, 639.** "A metric admissible for the splitting cannot" concerns pointwise block-diagonal metrics shared by both operators. Preconditioned ADMM and primal–dual schemes that precondition only the linear step are not covered.
16. **l. 713–718.** Justify the floor 10⁻³ max ϖ in (53), which cuts the preconditioned spectrum at three decades. **l. 744–746:** linear convergence under η_min requires Cη_min < 1, with C the constant of Prop. 6.4.
17. **l. 770–771.** The invariance of 𝒟 under χ^j ↦ χ^j + c_j is a telescoping of the endpoint terms and the R^k terms.
18. **Tables 5 and 7.** The caption of Table 5 says that all gaps are below 10⁻³, while comparable runs in Table 7 have gaps up to 3.7·10⁻². Explain or unify.
19. **l. 802–806.** Write "box" instead of "creneau". The diffuse datum with σ = 0.2 has a kink on 𝕋 at x = 0 (slopes ±0.55 before normalization), and the box is discontinuous. Both matter for a Fourier method (refinement orders, comment 5(iv)).
20. **l. 857–859.** The logarithmic time grid has non-uniform steps, whereas Thm 3.7 assumes a constant τ. M = 128 is even, whereas Sect. 5, including Prop. 5.2(ii) used as preconditioner, assumes M odd.

## Typos and presentation

- The bookmark of App. A reads "Theorem 3.9" (`\texorpdfstring{…}{Theorem 3.9}`, `appA_jko.tex` line 1); it should be Theorem 3.7.
- l. 205: "The momentum m^j is the integral of the momentum over the jth time cell" is circular. Write instead: m^j plays the role of ∫_{t_j}^{t_{j+1}} m_t dt.
- British and American spellings are mixed ("centred" and "behaviour", l. 435 and 669, versus "normalized" and "regularize").
- The first sentences of the abstract mix the distance with the frozen scheme (see 1(c)).
- Table 12 places the script `space_refine.py` in `results/refinement/`.
- Fig. 3: the time legend appears only in the first panel.
