# Response to the referees — round 1

*Draft response for the review exercise, written in the voice of the authors. The two reports are simulated
(AI referees in the roles of G. Carlier and D. Matthes).*

*Numbering.* Sections, results, equations and tables are numbered as in the revised version
(`V2_round2.pdf`). The referees' numbers refer to the first version (`V2_round1.pdf`); where they
differ we give both.

We thank both referees for their careful reading. Both recommend a major revision, and their main
objections coincide: the convergence theorem for the scheme rests on an unverified floor and was not
positioned in the literature; nothing linked the grid problem to the continuous one; Section 5 claimed more
than it proves; and several numerical statements exceeded their evidence. We have revised accordingly. The
main changes are:

1. **Convergence in space** (new Theorem 4.8, with Lemma 4.7 on grid multipliers): for smooth
   positive endpoints and fixed N, the grid values converge to the time-discrete value as M → ∞, and cluster
   points of grid minimizers are time-discrete minimizers. With Theorem 3.3 this gives the iterated limit.
2. **The scheme** (Section 3.3): Lemma 3.6 now identifies D_fr as a frozen dual Ḣ² norm; the scheme is
   presented as an implicit Euler scheme in a frozen metric, the diffusive analogue of Cancès–Gallouët–
   Todeschi, and not as a minimizing movement of the diffusive distance. New Proposition 3.7: each step is
   positive a.e. when f'(0+) = −∞. The floor is stated as an assumption in the abstract and introduction;
   Remark 3.11 explains why the positivity-free routes of [Mat+25] and [GST09] do not apply, and notes the
   factor ½ in the energy inequality, which now holds for every t. The uniqueness sentence is removed.
3. **Section 2**: Proposition 2.6 now proves finiteness and the metric property for every operator of the
   class, and gives the fractional operators −(−∂xx)^{α/2}, 1 < α < 2, as examples (β = 1/α). The torus
   distance for ∂xx is credited to [Mat+25, Section 2]; the difference with the real line (conservation of
   the barycentre) is stated. Lemma 2.2 states both directions of the disintegration.
4. **Section 5** is presented as a model analysis. Proposition 5.2 holds at every constant path
   (J'' = h⁻¹D*D ⊗ H_ω); Proposition 5.4(ii) covers space–time preconditioners diagonal in the sine–Fourier
   basis. The one-step lemma and the lemma on admissible metrics are removed (the latter survives as two
   sentences, with its scope). The relaxation solved by the splitting is stated, with the fact that it has the
   same value when a positive minimizer exists.
5. **Section 6**: the method is described as run (initial paths, exact steps, CG caps); Proposition 6.4 states
   its hypotheses; new Corollary 6.7 certifies each flow step in L¹ through Pinsker's inequality; the
   continuous dual of which (56) is the discretization is stated; "certified" is defined once.
6. **Section 7**: new computations with stored sources (Appendix B): spectra at the computed paths, a step-size
   sweep and a nonnegative variant of Douglas–Rachford, a test with a known answer, space refinement with the
   settings of the time refinement and stored paths (which also regenerate the former Table 5, whose source
   was missing), a periodized diffuse datum, the refinement of the minimum of the flow, and the time accuracy
   of the flows. Refinement tables now give certified intervals for the changes of value.

We also corrected several errors found while revising: the sign of the plotted fields (the code uses the
opposite sign convention for the operator); the stopping test of Table 1 (raw, not mesh-normalized, gradient);
the value 6.4·10³ of the Fourier bound, not reproducible (2.5·10³ from the stored path); the quasi-Newton
comparison for the flows (1.7 to 3.7 times slower, not three to four).

## Reply to the first referee

**1(a) The floor.** The abstract and the introduction now say "under a positivity bound on the discrete
solutions, uniform in the time step". We do not know for which energies the floor holds, even for DLSS, and
say so after Assumption 3.8; it can be checked a posteriori on computed flows (Section 7.4).

**1(b) Positivity of each step.** Added as Proposition 3.7, with the referee's argument. It gives no bound
uniform in k and τ. For the grid step with the entropy the same argument gives positive grid minimizers
(Section 4.1), which Corollary 6.7 uses. We do not see how to obtain a τ-dependent floor: for W2 the relation
log ρ + φ/τ = const with Lipschitz φ gives one, whereas here (32) contains (τ/2)|∇²φ|² and φ is only H².

**1(c) What the scheme is.** Adopted: after Lemma 3.6 the scheme is described as an implicit Euler scheme in the
dual Ḣ² metric frozen at the new state, the diffusive analogue of Cancès–Gallouët–Todeschi (Numer. Math. 2020);
Li–Lu–Wang and Carrillo–Craig–Wang–Wei are cited for other one-step schemes. The abstract and the introduction
no longer speak of minimizing movements for the distance.

**1(d) Novelty of Appendix A.** Remark 3.11 now states that convergence without a floor is known for the scheme of
[Mat+25] and for the Wasserstein flow of the Fisher information [GST09], both through the control of the second
derivatives of √ρ by the dissipation, and that in (32) the potential differs from −ξ by (τ/2)∇²|∇²φ|², which we
cannot control without a lower bound. What is new in Appendix A is the convergence of this particular scheme, whose
steps are single convex problems solved in Section 7, in any dimension for the tensor model. We have added the
references on DLSS discretizations to the introduction.

**1(e) Uniqueness clause.** Removed; Remark 3.11 recalls that weak solutions are not unique in general [JM08].

**2. Convergence of the grid problem.** Added: Lemma 4.7 (grid multipliers on smooth functions) and Theorem 4.8,
following the referee's route with one change: the recovery sequence regularizes the interior nodes with the heat
kernel and corrects the first and last momenta by L⁻¹ of the regularization error, so that the endpoints are
kept. The theorem is stated for smooth positive endpoints. No rate is proved; Section 7.3 is presented as a
measurement.

**3(a)–(b).** Agreed. Section 5 now says, at its end, that its statements concern the Hessian of the reduced
objective and do not bound the iterations, and the abstract says the spectral statements "identify two sources
of ill-conditioning". We did not carry out the linearized analysis of (c); the measured spectra at the computed
paths (Section 7.1) replace it as evidence for the conditioning of the systems actually solved.

**3(d) The relaxation.** Stated in Section 5.1, together with the fact that the relaxation has the same value when
the grid problem has a positive minimizer. We ran the variant with clipped nodes: on the peaked pair its gap after
2.5·10⁴ iterations is 3.2·10⁻³ for −∂x (as the relaxation) and 6.7·10⁻¹ for ∂xx (worse), so the relaxation does
not explain the slow decay (Table 4).

**3(e) The baseline.** The step sizes were fixed constants of the code. Table 4 now gives the gap after 2.5·10⁴
iterations for γ over five octaves: the best values are 2.3·10⁻² (∂xx) and 1.6·10⁻⁴ (−∂x), against 9.0·10⁻⁵ and
2.4·10⁻⁵ for the method of Section 6 in comparable times. We have not implemented ALG2, a preconditioned
primal–dual method or an interior-point method; the text says the comparison is with one plain splitting. The
sentence on barrier methods is rewritten: an interior-point method follows the minimizers of perturbed problems
as the barrier parameter tends to zero.

**4(a).** Adopted: Proposition 5.2 is stated at every constant path, J'' = h⁻¹D*D ⊗ H_ω, and Proposition 5.4(ii)
applies to the space–time Hessian at every constant path.

**4(b).** Agreed. The abstract and Section 5 now say that Proposition 5.4 concerns the density variables. In the
logit variables we have no bound; Section 7.1 reports the measured spectra: at the diffusive peaked solution the
positive model has condition number 1.1·10¹⁴ with and without the preconditioner, its smallest eigenvectors
carry 98 % of their weight on the nodes where ν < 10⁻³, and J'' in the density variables has condition number
2.4·10⁸. The multiplier preconditioner therefore does not reach the flat directions.

**4(c).** Proposition 6.3 is kept: with Proposition 5.2 it gives the exact inverse of the Hessian at every
constant path. We have not tested the preconditioner the referee proposes; Section 6.2 mentions it.

**5. Positive minimizers.** (i) The hypotheses of Proposition 6.4 now include the existence of a positive
minimizer and a positive definite J'' there, and the text says they are not proved for geodesics. (ii) Section 7.2
now discusses vacuum: with M = 31 to 255 the sign changes of κ occur, in the median, at the third smallest density
of the cell, κ changes sign between neighbouring nodes at every resolution while its distribution is stable to three
digits, and the smallest density depends on the solve (1.6–4.9·10⁻⁶ in the refinement runs of Table 6, 3.0·10⁻⁵ in
Table 1). We state that this is consistent with minimizers vanishing at isolated points, and that
we have not proved or disproved it. The Lipschitz argument of the referee is included. (iii) J'' is positive
definite at the computed diffusive peaked path, with eigenvalues in [1.4·10⁻⁹, 0.34] on T (Section 7.1).
(iv) The Wasserstein box run is described as not converged (gap 1.1·10⁻², up to 12 sign changes per cell).

**6(a).** "Certified geodesics" is replaced by "geodesics with certified values". Corollary 6.7 adds the L¹ bound for
the flow steps: every computed step is within 4.7·10⁻⁸ in L¹ of the exact minimizer of its grid step (Table 10).

**6(b).** The space refinement (old Table 7, now Table 9) was recomputed with the settings of the time refinement
(Table 8), which removes the inconsistency between the three upper bounds, and now reports certified intervals. For the peaked pair the changes are certified positive at every
refinement, and the certified ratio of the first two lies in [2.0, 4.8]. The claim of second order in space is
removed.

**6(c).** Tables 8 and 9 now give the certified interval [D_LB − J'_UB, J_UB − D'_LB] of each change; the peaked
ratio in time is certified in [3.9, 5.7], as the referee computed.

**6(d).** The claim is restricted to the discrete flows, and supported by a refinement (new Table 14): the smallest
value decreases from 2.85·10⁻³ (48 steps) to 1.95·10⁻³ (768 steps) and is unchanged when M is doubled.

**6(e).** Table 10 now reports absolute gaps (at most 1.1·10⁻¹⁵) and the text says the late relative gaps are at the
rounding level; "certified" is defined once, in Section 6.3.

**6(f).** The continuous dual inequality is stated in Section 6.3, with the identification of (56) as its
discretization. Constructing a subsolution from a discrete multiplier is left open.

**7. Literature.** Added: Lavenant (Remark 2.7), Cancès–Gallouët–Todeschi, Li–Lu–Wang, Carrillo–Craig–Wang–Wei,
the DLSS discretizations, and the martingale Benamou–Brenier problem (introduction). The real line and the torus are
compared after Definition 2.4. [BBV26] studies the Newton–Krylov method for a general class of dynamic transport
problems; this paper states and proves what it uses, and its new material is the analysis specific to the
diffusive distance (Theorems 3.3, 3.9 and 4.8, Sections 5 and 7).

**Minor comments.** 1: the growth bound is part of the definition of a real Fourier multiplier. 2: both directions
of Lemma 2.2 are stated, with the measurability argument; the lemma is attributed. 3: ‖·‖_{C^q} is defined; "Three
estimates". 4: the density argument is added. 5: fractional examples and Re p(k) < 0 added; −∂xxxx is not in the
class since π_s is not positive. 6: D²_fr is twice the one-cell action; the normalization f ≥ 0 is explained.
7: the geodesic functionals are now 𝓘 and 𝓘_N; the convex set of Proposition 6.5 is 𝒬; the recovery proof uses
t_* for n̄h; the perturbation of Lemma A.1 is w, the matrix field Y, the translation u(·+y). 8: Lemma 3.6 is
stated in Ḣ²_ρ with the extended pairing. 9: done. 10: Lemma A.6 now states the uniform bound in y, and the order of
limits is corrected. 11: done, with the comment on the factor ½. 12: the mixing with 10⁻¹² of the uniform density is
stated. 13: values at M = 63 quoted. 14: we state the scope of Giselsson–Boyd without theorem numbers. 15: the
scope of the metric statement is restricted, with Pock–Chambolle. 16: the floor is described as the value used in all
runs; the condition Cη_min < 1 is added. 17: the telescoping is written. 18: the old Table 5 (now Table 6) had no stored
source; it is regenerated with the settings of the time refinement (Table 8). 19: "box"; the kinks of the diffuse data are stated, and a periodized
version is computed. 20: both points are stated in Section 7.4.

## Reply to the second referee

**1(a) Attribution.** The circle distance, its metric property and the finiteness for all pairs are now credited to
[Mat+25, Section 2]; we keep the proof of finiteness because its connectors are reused in Section 3. What is new is
the general class of operators and the time discretization.

**1(b) The torus.** The comparison with the real line is stated after Definition 2.4. Section 7.2 now says that at
least two sign changes of κ per cell are forced by ⟨κ,1⟩ = 0, and that there are exactly two in every cell of the
diffusive paths; what carries information is their location.

**1(c) The class (H1)–(H3).** Proposition 2.6(iii) proves the fractional examples, with β = 1/α for the symbol
−(2π|k|)^α, 1 < α < 2 (the referee's β = 1/(2α) with the exponent α of −(−∂xx)^α). Proposition 2.6(ii) states and
proves the metric property. The class does not contain −∂x, as Remark 2.7 says.

**2(a) Positioning.** See our reply 1(c) to the first referee. Unique minimizers of the steps are stated when F is
strictly convex.

**2(b) The floor.** See reply 1(b), 1(d) to the first referee. For the computed flows the floor holds a posteriori:
the smallest value of min_x ν along the four flows is 1.38·10⁻³ (Table 13).

**2(c) Energy inequality.** Remark 3.11 says the inequality has half the dissipation and is weaker than the
energy-dissipation inequality.

**2(d) Uniqueness.** We have not been able to check whether the uniqueness class of Fischer covers our limit class,
and we have removed the sentence.

**3(a) Convergence in space.** Theorem 4.8; see reply 2 to the first referee. The comparison with the discrete metric
of [Mat+25, Section 3] is not attempted here.

**3(b) Observed order in space.** The kinks of the diffuse data are now stated; a periodized version (sum over
images) is computed in Table 9; the claim of second order is removed; Section 7.3 notes that the algebraic decrease
for the peaked data, which are resolved, is consistent with a non-smooth geodesic.

**3(c).** Certified intervals, as in reply 6(b)–(c) to the first referee.

**4(a).** See reply 6(a) to the first referee (Corollary 6.7, Table 9).

**4(b)–(c).** The table of ranks (old Table 4, now Table 5) is unchanged (the paths shown in the figures), but
Section 7.2 now reports the ranks on the refinement runs as well; old Table 5 (now Table 6) is regenerated from
stored runs, with the minimum densities presented as
depending on the solve.

**5. The method as run.** Table 1 now gives the number of exact steps; Section 7.1 reports the CG cap hits, the value
history (1.1·10⁻⁷ at k = 20, 6.1·10⁻¹⁰ at k = 100 for ∂xx peaked) and that the bracket is then limited by the dual;
Section 6.2 says that the runs are mostly preconditioned truncated Gauss–Newton steps and that Proposition 6.4 does not
describe them. The initial paths (translations for the Wasserstein peaked and box pairs) are stated.

**6(a) W2 peaked.** The splitting of the bump into two halves is described (Section 7.1), with the value of the translated
initial path.

**6(b) A known answer.** Added (Table 7): the geodesic from 1 to 1 + ε cos(2πkx); the relative deviation from
ε²/(4(2πk)⁴) decreases like ε². The certified brackets are loose for values below 10⁻⁷, which we report.

**7. Time accuracy.** Adopted: Section 7.4 has a paragraph on the time accuracy with the implicit Euler factors and the
overestimate of about 170 of the lowest mode at t = 10⁻²; the capped grid and the reference run are defined; the
claim that the logarithmic grid suits the flows is replaced by the facts of Table 12. Absolute gaps are reported.
Second-order steps are not attempted.

**8. Minimum principle.** (a) The description is corrected (plateau, first decrease at the feet of the bump, arrival at
x = ½ at t ≈ 2.3·10⁻⁵); the sentence on the sign of κ is removed. (b) Refinement in time and space added (Table 14); the
claim is restricted to the discrete flows, with the remark that no comparison principle is expected. (c) The decrease of
the Fisher information and of −∫log ν at every step is reported, as an observation.

**9.** (a) The abstract is aligned. (b) The metric statement is restricted, with Pock–Chambolle. (c) Added. (d) The step
sizes were fixed constants of the code; the sweep of Table 4 is added; the extrapolated times are removed.

**Minor comments.** 1: added. 2: the factor 2 is stated where it enters (Section 2.3 and case (b) of Section 4.1). 3: done
(Section 4.1). 4: done. 5: the ratio max ν̄/min ν̄ of that cell is quoted. 6: done. 7: done. 8: the rank is explained
in the caption of Table 5. 9: "three digits" is accurate for the regenerated table. 10: all values given. 11: replaced
by the absolute gaps and L¹ bounds. 12: done. 13: the reference run is described in the text; it is recomputed by the
notebook.

**Typos and presentation.** Table 3 is recomputed at exact doublings with the best gap so far; "créneau" → "box";
the sign convention is stated once, in Appendix B. We keep the multi-dimensional statement of Theorem 3.9 and the general
class, both of which cost little space; Section 5 is shortened.
