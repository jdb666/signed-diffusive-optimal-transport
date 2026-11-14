# Research context: numerical rewrite of the antidiffusive paper

> **Note (28 October 2026).** This copy belongs to the repository `signed-diffusive-optimal-transport`. The paths in the entries below name the original folders: `numerical-rewrite/` corresponds to `paper/`, `antidiffusive-optimal-transport/PUBLIC/` to `code/`, and `numerical-rewrite/notebooks/` to `notebooks/`. The v2 draft (`antidiffusive-paper/v2/`) is not part of this repository.

Updated: 26 October 2026 (Europe/Paris).

This note preserves the working context of the Codex discussion that produced the new numerical draft. It is a research handover, not a proof audit or a substitute for checking the current sources. Later user instructions and verified results take precedence over this dated snapshot.

## 1. Current objective and status

**Current merged manuscript (26 October 2026):** `numerical-rewrite/merged.tex` and `merged.pdf` extend the preserved DR/IPM report with continuous-space time convergence and new time-refinement experiments. See the final entry below. The original `numerical_part_dr_ipm.tex` remains unchanged.

**Latest version (12 October 2026):** the user explicitly requested a new report without Newton--Krylov, with an illustrated beta sweep and IPM geodesic validation and plots. The active version is `numerical_part_dr_ipm.tex` / `.pdf` in `numerical-rewrite/`. The earlier `numerical_part_rewrite` source and 61-page PDF are preserved. Current scope: DR and IPM only; do not reintroduce NK into this version.

The user requested a **rewrite from scratch of the numerical part**, because the existing presentation was obscure and insufficiently precise. The scope includes the algorithms, their conditioning, validation, comparisons, and the scientific experiments, not only the plots.

The original manuscript is *Signed Diffusive Optimal Transport: Discrete Geodesics and Gradient Flows*, by Aymeric Baradat, Jean-David Benamou, and François-Xavier Vialard.

The initial numerical narrative was as follows; its NK component is superseded by the latest request above:

1. A Douglas--Rachford (DR) splitting with a useful momentum metric, with heuristic obstructions explained through linearization and action Hessians.
2. A Newton--Krylov (NK) method in softmax variables, its preconditioner, and the remaining difficulty at small densities. The user considers this approach less central than the other two.
3. A conic interior-point method (IPM) for the arrival-frozen entropic step, promising in accuracy and speed on the investigated grids.
4. Geodesic vacuum: DR can represent exact zero densities through its proximal maps; numerical evidence should be evaluated carefully.
5. DLSS evolution: quantify the decrease below the initial density minimum and investigate possible positive lower bounds.

A full standalone English draft was written. It was not integrated into or substituted for the original manuscript. Figures were reconstructed from saved arrays; no solver experiments were rerun for the rewrite.

The user subsequently asked why §1.2 lacked an existence/uniqueness proposition like §1.3. We added an **existence proposition and proof for discrete geodesics**, and a remark explaining that uniqueness of the density path is not established by the present argument. The entropy in §1.3 supplies the strict convexity needed for density uniqueness there. For a fixed feasible density path, the least-action momentum is unique. Lack of joint strict convexity alone is not a proof of nonuniqueness.

STE revision (6 October 2026): the user requested a complete rewrite using the rules, principles, and vocabulary of ASD-STE100, with more mathematical detail and proof appendices as needed. The existing English LaTeX source was revised in place. The official Issue 9 (15 January 2025) was downloaded from https://www.asd-ste100.org/assets/files/ASD-STE100_ISSUE9.pdf and consulted for writing rules and vocabulary. Mathematical technical nouns and verbs retain their exact subject-field meanings. The revision uses short sentences, stable terms, explicit definitions, and separate proof and numerical-evidence statements. No independent STE conformity certification is claimed.

The rewrite retains all saved numerical data and all 10 plot-coordinate blocks. It adds explicit Fourier conventions, entropy at zero, weighted projections, gradient conventions, and nine appendices. New proof detail covers existence and positivity, the scalar proximal formula, Fourier projection with endpoint terms, DR qualification and spectrum, conic equivalence, the primal-dual square-completion identity, Pinsker's inequality, softmax derivatives, rounded masses, and inner rescaling. The zero half-order now uses r rather than the midpoint-weight symbol q. The source also defines a controlled set of mathematical terms. Algebraic consistency checks passed on small arrays; these checks do not replace the proofs.

During the rewrite, the user asked where to read the PDF. The existing export was refreshed with the installed compiler because the native preview sandbox still failed. The revised export has 27 pages. The working evidence and editorial checks are in `work/ste_revision/` under the originating chat directory. No new solver experiments were run.

Pedagogical revision (6 October 2026): the user approved the structure and requested more pedagogical exposition. The same source now explains the global line of thought before the technical details. Added prose motivates the two problems, local action versus conservation in DR, the role and limits of the uniform model, conic reformulation and independent validation, softmax geometry, the order of the numerical tests, and the local space-time scaling. Selected appendices now begin with a short proof strategy. An illustrative pointwise-error calculation explains why a small objective gap can leave a tiny minimum unresolved. Continue to use short, precise sentences, but connect the mathematical steps and explain their purpose.

This was an editorial revision: all 64 section/subsection/paragraph headings, 78 labels, 103 displayed-math blocks, 6 figures, and 5 tables were preserved exactly. No solver experiments were run, and the nonnegative-momentum discussion was not added to the scientific formulation. The refreshed PDF has 38 pages. The installed compiler passed without warnings; the native compiler still returned an unknown compilation status. Source snapshot, diff, preservation checks, and visual-review evidence are under `work/pedagogical_revision/` and `tmp/pdfs/pedagogy/` in the originating chat directory.

## 2. Canonical paths and project state

### Paper and active rewrite

- Paper directory and primary local-project folder: `/home/benamou/BBD/antidiffusive-paper/v2`
- Registered local project at the time of this note: **bbd**, project ID `a42faa4c-f35e-4344-abeb-7ebee2810005`.
- Authoritative DR--IPM LaTeX source: `/home/benamou/BBD/antidiffusive-paper/numerical-rewrite/numerical_part_dr_ipm.tex`.
- Earlier report retained at `numerical_part_rewrite.tex`; the Codex output links now resolve to the active DR--IPM report.
- Current DR--IPM PDF export: `/home/benamou/BBD/antidiffusive-paper/numerical-rewrite/numerical_part_dr_ipm.pdf`
- Working directory for the originating chat: `/home/benamou/Documents/Codex/2026-10-05/dp-x20`
- Originating chat ID: `01a10ab4-bf39-7221-b6d0-c6cb9548d29a`.

**Current export:** the new DR--IPM report has 65 pages, fourteen figures, nine tables, six propositions, and nine appendices (A--I). All figures are embedded in the standalone source. The earlier report has 61 pages and remains unchanged.

The user explicitly requested that revisions stay in this same source and editor, use the built-in compilation check, and neither create a replacement document nor compile a separate PDF or open another tab unless explicitly asked. During manuscript review, apply corrections implied by annotations directly unless the user asks for discussion only or no edits (instruction of 15 October 2026).

### Principal manuscript sources

All paths in this list are relative to the paper directory:

- `s2_continuous.tex`: continuous problem and existence of geodesics.
- `s3_time.tex`: time discretization and conditional convergence of the frozen flow scheme.
- `s4_space.tex`: grid problem, finite-dimensional existence, elimination of momentum, spatial analysis. A stale sentence says spatial convergence is not proved although later material contains a spatial theorem; check the precise assumptions and current version before citing.
- `s5_splitting.tex`, `appC_dr.tex`: older splitting and conditioning material.
- `s6_newton.tex`: reduced problem, softmax, NK, preconditioner, dual bounds.
- `s7_numerics.tex`: original experiments and validation.
- `dr_note/dr_geodesics.tex`: the substantially developed DR geodesic study.
- `jko_ipm_note/jko_clarabel.tex`: conic IPM, solver comparison, minimum-density and inner-scale studies.
- `jko_ipm_note/tables/vac_*.tex`: generated detailed study tables.
- `biblio-v2.bib`: manuscript references.

At preservation time, the repository already had modified `V2.pdf`, `appA_jko.tex`, `appC_dr.tex`, `s3_time.tex`, `s4_space.tex`, `s5_splitting.tex`, `s6_newton.tex`, `s7_numerics.tex`, and `s8_conclusion.tex`; the companion-note directories were untracked, and `../v2.zip` was also untracked. These pre-existing changes were not discarded or replaced. Recheck Git status before later edits.

### Companion code and numerical results

- Root: `/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC`
- General implementation: `notebook/` under that root.
- General stored results: `results/`.
- IPM implementation and results: `ipm_clarabel/`, particularly `jko_clarabel.py` and `ipm_clarabel/results/`.

### Earlier context and reference reading

Under the originating chat working directory:

- `work/context_import/context.json`: extensive initial source map, coverage and file manifest. **Some scientific summaries in this earlier snapshot were corrected during the rewrite; see §7 below.**
- `work/mirebeau_reference/reading_notes.json`: exposition principles and documented reading coverage. Its old statements that scope was pending and no rewrite existed are obsolete.
- `work/mirebeau_reference/cones.pdf`: downloaded reference paper.
- `work/numerical_rewrite/figure_provenance.json`: input hashes and independently recounted zero entries for the embedded figures.
- `work/numerical_rewrite/embed_figures.py`: figure-construction script, using saved arrays only. It expects placeholders in the pre-embedding draft and is not an idempotent update script for the current source.
- `work/numerical_rewrite/`: earlier compilation logs, visual checks, and temporary assets.

## 3. Exposition preferences and reference material

The user named **Jean-Marie Mirebeau** specifically for clarity, mathematical accuracy, and the line of thought in the exposition, and provided:

- `/home/benamou/Downloads/HDR_Final.pdf`, *Numerical schemes for anisotropic PDEs on cartesian grid domains*, corresponding to `https://hal.science/tel-01811841v1`.
- A Google Scholar citation link that was resolved during reference work to *Adaptive, Anisotropic and Hierarchical cones of Discrete Convex functions*, `https://arxiv.org/pdf/1402.1561`.

The HDR has 153 PDF pages. Reading covered the English overview (PDF pages 33--47), selected chapter openings (54--57, 65--66), Chapters 5--7 (101--124), and Appendix B (136--140), plus contents/notation and selected visual inspection. It was not read exhaustively. The cones paper's introduction and main definitions were inspected, and Section 6, the conclusion, and timing notes were read. Do not claim every reference proof was checked.

The principles adopted are general mathematical-exposition practices, in original wording:

- Explain the obstruction before introducing the construction.
- Separate the continuous problem, discretization, solver, and numerical observable.
- Begin with a tractable model case and state explicitly what survives beyond it.
- Follow propositions with their practical consequence; give the assumptions and proof needed to assess them.
- Distinguish rigorous properties from heuristics and empirical results.
- Define the measured quantity before presenting tables or figures.
- Compare accuracy, cost, and applicability together.
- Organize by mathematical purpose rather than the chronology of algorithm development.

The draft is in English, matching the manuscript. The user also discusses the mathematics in French; no translation of the draft has been requested.

## 4. Mathematical setup and essential conventions

The spatial domain is the unit circle. There are M points, dx=1/M, and the manuscript operator L approximates ∂xx with Fourier symbol p(k)=−4π²k². Its kernel consists of constants; C is its inverse on mean-zero functions, extended by zero on constants.

The closed perspective is a(q,m)=m²/(2q) for q>0, a(0,0)=0, and +∞ otherwise. Finite action enforces m=0 at zero weight.

### Geodesics

- h=1/N; m^j is **integrated over a time cell**, not a time-rate momentum.
- q^j=(ν^j+ν^{j+1})/2, Lm^j=ν^{j+1}−ν^j, and the objective is Σ_j A(q^j,m^j)/h.
- Signed diffusivity κ=m/(h q), undefined at zero weight.
- Strictly positive endpoints admit a positive interpolating competitor with finite action.
- For fixed M,N, compactness of the density simplex, the bound ||m||₁²≤2A(q,m), and lower semicontinuity prove existence.
- Uniqueness of the full minimizing density path is not established here. Convexity without strict convexity does not settle it either way.

### Entropic steps

- Minimize Hτ(ν,m)=A(ν,m)/τ+E(ν), subject to Lm=ν−νold, with E(ν)=〈ν logν−ν+1〉.
- This is an **arrival-frozen variational step**, not a minimization using the full diffusive geodesic distance.
- For fixed M, τ>0 and positive νold, the minimizer exists, is unique, and its density is positive. Mixing a hypothetical boundary minimizer with (νold,0) gives the entropy ε logε argument for positivity; strict entropy convexity gives density uniqueness.
- Formal limit: ∂tρ=−∂xx(ρ ∂xx logρ), the one-dimensional DLSS equation.
- The manuscript's available flow convergence argument assumes a positivity floor uniform in the time discretization. Positivity at every finite-dimensional step does not establish this assumption.

### Precision and signs

- Stored DR momenta in the companion code use the opposite sign convention for L. Convert their sign before interpreting κ in the manuscript convention.
- `x_m` in the selected DR conditioning arrays is also **rescaled** by √β; at β=10⁶ the manuscript momentum is `−x_m/1000`.
- The legacy flow code forms 2πk in single precision, yielding relative symbol errors up to 1.5×10⁻⁷. Certificates using these inputs concern this rounded operator. Double-precision frequencies change the saved reference flow by up to 4.1×10⁻⁸ in L¹ at recorded times.

## 5. Solver findings to preserve

### Douglas--Rachford

The geodesic splitting uses U=(ν,m,q), a pointwise action/domain term, and an affine constraint set. Its metric is diag(1,β,1) in unweighted array coordinates. With m̃=√β m, the proximal parameter is b=γ dx/(hβ).

- The density proximal map clips at zero.
- The pair proximal map returns exactly (q,m̃)=(0,0) when 2b qhat+mhat²≤0; otherwise q is the unique positive solution of (q−qhat)(q+b)²=b mhat²/2 and m̃=q mhat/(q+b).
- A proximal output satisfies the action domain; the projected output satisfies affine constraints. At finite iteration they are not exactly identical.
- FFT and temporal sine transforms implement the projection.
- Local iteration derivative: T=I−R+P(2R−I).
- Positive-cell action Hessian: (b/q)[[s²,−s],[−s,1]], s=m̃/q=√β hκ. It has flat direction (1,s) and curved eigenvalue λ=b(1+s²)/q.
- Uniform-path model: d_n=4 sin²(πn/(2N)); t=βd_n/|p(k)|²; σ²=t/(2−d_n/4+t). At b=1, spectral radius is max(1/2,1−min σ²). For odd M, β≥|p((M−1)/2)|²/d₁ suffices for radius≤2/3.
- At M=63,N=64, this sufficient β is about 6×10¹¹. Real-path diffusivity and curvature rotation make such a large β ineffective; tests favor about 10⁶. The constant-path formula explains an obstruction but does not predict the actual rates on peaked paths.
- At β=10⁶ the tested proximal steps favor b=3 for the three geodesic examples. A local geometric-mean curvature heuristic predicting b≈0.1--0.2 fails here. Do not revive it as an established geodesic parameter rule.
- For entropic steps, β=1/τ and e=γdx=1 give T=I/2 at the uniform state. The contrast-balancing heuristic e=√(minνold maxνold) has a separate, more useful role in this setting.

### Newton--Krylov

- Eliminate m=CΔν+c1, choosing c to minimize weighted action, and write ν=e^ψ/〈e^ψ〉 with mean-zero logits.
- Finite logits enforce positivity and unit mass but cannot represent boundary densities.
- The logit gradient is ν_i[(∇J)_i−〈ν,∇J〉]. Small density suppresses the gradient even when the density-variable stationarity defect is appreciable.
- Hessian decomposition: H+=DS* J'' DS plus a residual term vanishing at a constrained stationary point. Most recorded geodesic iterations use the positive model with a line search; exact Newton is a limited local phase. Flow runs use the positive model throughout.
- The Fourier--sine preconditioner addresses spatial and temporal frequency scales. It does not remove the strongly localized low-density directions in the observed spectra.
- For the peaked M=63,N=64 geodesic, the reported H+ condition number is about 1.1×10¹⁴ both before and after implemented preconditioning; the three lowest modes place 98% of their squared norm on 41 density entries below 10⁻³, out of 3969.
- Do not assert a general logit preconditioning impossibility theorem from the manuscript's theorem about density-coordinate Fourier preconditioning.

### Conic IPM

- Set m=√τ v. SOC constraints encode 2ν_i t_i≥v_i²; exponential cones encode u_i≥ν_i log(ν_i/νold_i).
- Variables: 4M; constraints comprise M affine equations and 2M three-dimensional cones. The objective is scaled by M, and pointwise scaling by √νold improves the tested conditioning.
- Recorded solver: Clarabel 0.11.1; typically QDLDL, one thread, tolerances 10⁻¹², cap 150, equivalent formulations/backends as fallbacks.
- Independent gap evaluation governs acceptance. Solver status and the solver's raw dual objective are insufficient as certificates.
- The present direct linear algebra involves dense spectral matrices and grows roughly as M³. IPM is effective on moderate grids; do not call it universally faster or insensitive to contrast.

## 6. Validation and numerical evidence

### What is certified

For one unit-mass entropic step, the analytic dual is

`Dτ(χ) = 〈χ,νold〉 − log〈exp(χ + (τ/2)(Lχ)²)〉`.

A mass-corrected positive candidate and reconstructed least-action momentum give a feasible upper bound. A gap bound η yields L¹ error≤√(2η) for the exact **grid-step minimizer with that prescribed input**. For mass a≠1, use the dual with `1−a+a log a−a log〈exp(s)〉`, obtain √(2aη), and account for the candidate's mass correction.

- The rigorous checks use 133-bit outward-rounded interval arithmetic and treat supplied floating-point inputs/symbol as exact data.
- They do not include space/time discretization error or automatically yield a trajectory-wide error bound.
- Pointwise absolute error is at most M√(2η), which may be much larger than a tiny minimum.
- Agreement of primal and dual Gibbs densities is a useful diagnostic, not an interval enclosure of relative pointwise error.
- Quoted geodesic gaps were evaluated in floating point, not interval-enclosed; they concern values, not paths or zero sets.

### Geodesic arrays and verified zero counts

Source files: `PUBLIC/results/dr_conditioning/bsweep_DIFFUSIVE_{peaked,creneau,diffuse}_b1.npz`, M=63,N=64,β=10⁶,b=1, final relative residual<10⁻¹².

`density` stores an auxiliary variable: take its positive part to recover the proximal density. `x_q` stores proximal midpoint weights. The exact counts verified from these particular saved arrays are:

| Example | Zero interior density nodes | Zero midpoint weights | Smallest positive node |
|---|---:|---:|---:|
| Peaked | 61 | 44 | 2.56×10⁻¹⁴ |
| Box (`creneau`) | 59 | 36 | 7.05×10⁻¹⁴ |
| Diffuse | 26 | 20 | 2.28×10⁻⁴ |

Interior midpoint defects are at most about 4.3×10⁻¹⁴, 4.1×10⁻¹⁴, and 5.2×10⁻¹⁵, respectively. These are converged numerical active sets, not certified exact-minimizer active sets. Tiny positives can change the exact zero count between runs.

`PUBLIC/results/drs_refine/geo_peaked_M*_N64.npz` contains positive exported paths used to evaluate upper bounds. Do not use those modified paths as evidence about exact zeros. Saved peaked values for M=31,63,127,255 approach 0.00153410, with floating-point gaps around 10⁻¹⁵--10⁻¹⁴; value convergence does not establish path or zero-set convergence.

### Baseline flow comparison

Datum: ν0 proportional to `(√ε + [(1+cos(2πx))/2]^p)²`, p∈{2,4,8,16}, ε=10⁻³. M=128; 48 geometric positive times from 10⁻⁶ to 10⁻²; t0=0.

- IPM on the 192 stored NK inputs: maximum interval gap 9.4×10⁻¹⁷, L¹ bound 1.4×10⁻⁸.
- The stored NK outputs, revalidated identically: maximum gap 2.7×10⁻¹⁷, L¹ bound 7.3×10⁻⁹. Thus the baseline does **not** show IPM to be more accurate than NK.
- Independent computed trajectories agree within 3.6×10⁻⁹ in L¹ at saved times.
- IPM solver times about 2.4--2.8 seconds per trajectory; NK about 4.6--7.8; DR about 4.6--5.4. Medians of five alternating runs on one Intel i9-13950HX performance core. The IPM timings include reconstruction and a double-precision gap check. NK and DR use their native stopping rules without separate dual optimization in these timing runs. All exclude interval validation, which adds about 5.4 seconds per IPM trajectory.
- At p=16 and ε=10⁻⁵ through 10⁻⁸, tested IPM input contrasts reach about 10⁹; all four trajectories have interval-validated step gaps below 5.3×10⁻¹⁷. Solver times 2.36--3.08 seconds.
- For ε=10⁻⁵,10⁻⁶, NK reaches its 60-iteration cap at every step and is inaccurate; larger caps were not tested. DR stays accurate but grows from roughly 2×10⁴ baseline iterations to 1.4×10⁵ and 3.9×10⁵.
- Grid growth: first-step IPM times for M=128,256,512,1024,2048 are about .033,.33,2.5,29,374 seconds; counts 32,53,51,60,79. The M=2048 run has only a floating-point gap check.

Key IPM records: `results/jko_flows_M128.npz`, `jko_timing.json`, `jko_per_step_note.json`, `jko_chain_check_paper.json`, `jko_chain_check_contrast.json`, `jko_scaling_new.json` (relative to `PUBLIC/ipm_clarabel`).

### Added solver comparisons and density profiles (6 October 2026)

The user requested convergence comparisons in iterations and elapsed time, and curves of the densities. The same standalone source now contains four additional embedded figures; no new solver experiments were run. The existing PDF was refreshed and checked (35 pages). A clickable table of contents had been added immediately before this request.

- Geodesic comparison: `PUBLIC/ipm_clarabel/results/geodesic_references/diffusive_{peaked,creneau,diffuse}_threads1.json`. These are matched one-core runs (Intel i9-13950HX, CPU 0). DR stores a history every 100 iterations plus the initial checkpoints; NK retains only its final output in this record; IPM retains four completed tolerance-sweep runs, with median times over three repeats. Plot DR lines, IPM squares, and one final NK diamond; do not invent missing NK/IPM intermediate trajectories or borrow times from older four-thread histories.
- Common objective ordinate: `(V-D_ref)/D_ref`, where `D_ref` is the matching `analysis.D_hard` in `geodesic_runs/diffusive_*_M63_N64_qdldl1_C_tol1e-12.json`. All plotted values are floating-point gap estimates, not interval certificates. The source defines the ideal weak-duality interpretation and gives the timing exclusions. IPM times include solver setup but exclude matrix assembly and subsequent primal/dual evaluation. DR/NK times exclude subsequent dual optimization.
- Added the SOC geodesic formulation so this IPM comparison has a specified mathematical problem: `v=m/h`, `2q*zeta>=v^2`, objective `h*dx*sum(zeta)`, mass-one nonnegative densities and inverse-operator affine constraints. This broadens the IPM discussion beyond entropic steps; finite IPM outputs still do not identify exact vacuum.
- At relative objective gap 1e-8, the first retained DR checkpoints occur at 500/1400/2700 iterations and 0.40/1.02/1.97 s for peaked/box/diffuse. Corresponding IPM completed-run medians are 0.76/0.82/0.86 s. NK final gaps are about 2.6e-6/3.8e-6/9.1e-5. Do not infer a universal speed ranking or density-path error from these comparisons.
- Entropic cost plot/table: exactly five baseline, one-thread, non-validation repeats per method from `jko_timing.json`; plot median and observed min/max, plus recorded iteration totals. In exponent order 16,8,4,2 the totals are IPM 2145/2198/2267/2263, NK 334/486/424/498, DR 19601/21048/21224/18278. IPM counts only the selected solve at each step; its elapsed time includes additional attempts. NK counts outer iterations, not Krylov products. Stopping rules differ and are stated explicitly.
- Density profiles: box and diffuse DR proximal paths from the same `bsweep_DIFFUSIVE_*_b1.npz` files as the zero-count table, and all four IPM baseline flows from `jko_flows_M128.npz`. After the user requested more time snapshots, the flow figure pairs linear and logarithmic scales at all 49 saved time levels. The initial density is black dashed; a logarithmic time color scale identifies the 48 positive times. All three geodesics now show nine time slices j=0,8,...,64 with a common time color scale. The revised plots are on pages 17 and 20 of the 35-page PDF. Snapshot provenance and checks are in `work/density_snapshots/`. Spatial line segments close the periodic interval; no positive display floor or temporal interpolation is introduced. Initial profiles match the stated formula, all saved flow densities are positive, and mass error is at most 2.3e-16.
- Provenance, generation scripts, source snapshot, and review evidence are under `work/numerical_comparisons/` in the originating chat directory. All original 10 coordinate blocks were retained unchanged. The source remains standalone with embedded figure coordinates.

### Minimum-density studies

Observable: minimum over recorded grid points and times of ν/initial minimum. It is not an all-time infimum.

For p=16, the baseline time grid understates the depth of the dip. At M=128, refining both the first positive time and subsequent increments gives:

| ε | Baseline relative minimum | Finest recorded relative minimum | Time of finest-grid dip |
|---|---:|---:|---:|
| 10⁻³ | .312 | .216 | 3.6×10⁻⁵ |
| 10⁻⁴ | .208 | .119 | 2.2×10⁻⁵ |
| 10⁻⁵ | .157 | .071 | 1.5×10⁻⁵ |
| 10⁻⁶ | .115 | .046 | 1.1×10⁻⁵ |
| 10⁻⁷ | .117 | .031 | 7.9×10⁻⁶ |
| 10⁻⁸ | .054 | .018 | 6.0×10⁻⁶ |

The finest grid starts at 10⁻¹⁰ with geometric ratio 10^(1/188), using 1186 recorded steps up to 2×10⁻⁴. Intermediate refinements support extrapolated ratios .205 and .009 at the two extreme ε values, but these are not certified limits. Doubling M on the **baseline time grid** preserves three displayed digits; this does not certify spatial resolution for all finer time grids.

To isolate the zero's order, use data proportional to `δ+sin^(2q)(π(x−1/2))`. Let ℓ=δ^(1/(2q)), Y=(x−1/2)/ℓ, T=t/ℓ⁴, U=ν/minν0. DLSS's amplitude homogeneity and fourth spatial order preserve its form. The rescaled circle length is R=1/ℓ, with datum `1+[R sin(πY/R)]^(2q)`, locally tending to `1+(πY)^(2q)`.

- This predicts dip times of order δ^(2/q), consistent with measured exponents for orders 4,8,16.
- Candidate relative limiting minima for orders 4,6,8,10 are about .80,.49,.27,.15. Finite R and remaining time error do not prove limit existence or positivity.
- At order 8,R=8, time refinement changes .2800 to .2737, comparable to the effect of increasing R to16 (.2722 on the original time grid).
- Orders 12 and16 remain unresolved. Exclude order12,R=8 and order16,R=4 runs with primal/dual log discrepancies about .03 and .02; order16,R=5 also has89 failed step checks.
- The limiting line datum has infinite mass: it is a formal local model, not directly covered by the global probability-density theory.

Key records: `PUBLIC/ipm_clarabel/results/jko_dip_study.json`, `jko_vacuum_survey.json`, `jko_inner_problem.json`; manuscript generated tables in `jko_ipm_note/tables/`.

## 7. Corrections that must not be lost

Some earlier notes and the initial context JSON contain stronger or inaccurate formulations. The rewrite deliberately corrects these:

1. `cos^64(πx)` has an **isolated zero of order64**, not an open vacuum interval. It is very small over a broad region, but the family does not by itself demonstrate filling of a vacuum interval or a waiting-time phenomenon.
2. Decreasing minima while changing the initial floor is not evidence of finite-time vanishing from one fixed positive datum.
3. Finite computed positive minima do not prove a positive limiting constant, a uniform lower bound, or positivity of the continuous flow.
4. The four estimated inner constants do not establish a geometric decay law for all orders.
5. The initial context's zero counts63/60/26 and44/40/20 are not the counts of the specific b=1 arrays used in the rewrite; use the verified61/59/26 and44/36/20 counts with their provenance.
6. IPM is neither universally more accurate nor universally faster: baseline NK validates at least as well, rigorous validation has a cost, and the present dense IPM loses its cost advantage on large grids.
7. DR's ability to produce exact proximal zeros is useful, but finite iterates are not exactly feasible and the continuum vacuum claim remains unproved. Conic formulations can also have boundary optima in principle; do not assert that IPM can never approximate geodesic vacuum.
8. Nonunique DR fixed points due to multipliers at vacuum are not evidence of nonunique primal geodesics.
9. The old review files include **simulated AI referee reports**, not reports authored by the named mathematicians. Live annotations in the separate review application's database were not imported.

## 8. Open work and practical constraints

Scientific questions:

- Can uniqueness of the discrete or continuous geodesic be proved under useful additional assumptions? The new existence proposition does not answer this.
- Can spatial and temporal refinement, with stronger path control, substantiate continuum geodesic vacuum?
- Can extended-precision optimization of the analytic dual and multiplier enclosures provide reliable relative pointwise bounds at tiny minima?
- Can the order12/16 inner studies be resolved, separating domain size, spatial resolution, temporal error, and optimization precision?
- Can Fourier-based iterative linear algebra replace the dense IPM factorization effectively? This is proposed future work, not an implemented result.
- Integration of the standalone rewrite into the manuscript, its cross-references, and bibliography remains a separate editing task.

Compiler status on 6 October 2026:

- The native LaTeX compiler still fails before TeX starts: `bwrap: execvp .../codex-linux-sandbox: No such file or directory`.
- The later investigation found that the temporary helper exists during the failed request and points to the installed executable. A restricted-filesystem launcher mismatch is the likely cause. Restart did not fix it. The earlier stale-cache explanation was incomplete.
- Diagnostic report: `/home/benamou/Documents/Codex/2026-10-05/dp-x20/outputs/latex_preview_diagnostic.txt`.
- The installed `pdflatex` compiles the revised source successfully. A draft-mode syntax check creates no PDF. The user requested access to the PDF during the full rewrite, and the existing export was then refreshed at the same path. No replacement source or editor tab was created.
- Continue to check with the native compiler after source edits. Preserve the existing source and editor. Do not change sandbox protections to repair the preview.

At the time of preservation, the active chat was still rooted under Documents/Codex, although the bbd project had been registered. Project registration alone does not change an existing chat's working directory or grant arbitrary write permissions. Future project chats should start in the paper's primary folder and read this note. Project guidance preserves decisions; it does not imply that every future chat automatically receives this entire conversation.

## Discussion: nonnegative momentum and periodic martingales (6 October 2026)

The user asked whether to impose m>0 in the periodic setting for data in convex order. This was discussed, without changing the mathematical problems or rerunning solvers. The closed constraint m>=0 preserves convexity. For a fixed positive density path, write v^j=C(nu^{j+1}-nu^j); all conserved momenta are m^j=v^j+c_j*1. The nonnegative least-action choice is c_j=-min_i v_i^j, since the action is nondecreasing in c_j on its feasible half-line. At least one entry of m^j is then zero. Strict m>0 has no minimizer on this finite grid: subtracting a sufficiently small positive constant preserves conservation and strict positivity while decreasing the action. Positive endpoint densities have a positive linear interpolating competitor, so the nonnegative-momentum constraint is feasible without a convex-order assumption.

Periodic convex test functions are constant, so their induced convex order is trivial. The continuum equation with nonnegative flux is a driftless Fokker-Planck equation; its martingale interpretation uses a real-valued lift whose periodic projection has the prescribed densities. Prescribed Euclidean convex-order marginals require specifying those lifted laws (winding data are not fixed by the circle marginals). The spectral grid Laplacian is not generally a Markov generator, so positivity of discrete momentum alone does not give a discrete martingale model. Relevant primary reference: Huesmann--Trevisan, https://arxiv.org/abs/1707.01493.


## Clean notebooks, finer profiles, and implementation appendix (6 October 2026)

The user requested finer solutions, two clean interactive notebooks with a solver choice, and an appendix explaining their use and detailed algorithms, parameters, and previously unstated numerical safeguards. This work was completed in the existing source. Appendix J begins on page 50 of the current export. It distinguishes notebook defaults from historical experiment parameters. Two additional figures show finer computed profiles; all six earlier figure blocks and five tables were preserved. All 104 original displayed mathematical blocks were retained except for the requested equivalent rewriting of equation (12).

### Notebook files and behavior

The canonical files are under `/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC/notebook/`:

- `OT-GEODESIC.ipynb`: signed diffusive geodesics, with DR, IPM, and NK.
- `OT-JKO.ipynb`: arrival-frozen entropic trajectories, with DR, IPM, and NK.
- `paper_notebook_tools.py`: shared controls, solver dispatch, checks, plotting, and archive I/O.
- `README.md` and `requirements.txt`: updated usage and dependencies, including Clarabel 0.11.1 and ipywidgets.

The notebooks are clean source notebooks with no stale outputs. Run All initializes controls and loads a saved fine example if present. It does not start a solver. Select the method, data, grid, and solver parameters, then click Solve with selected method. The saved-data selector remains independent of the fresh-solve controls. A time slider visits actual stored profiles; a logarithmic view exposes small densities. Save writes a unique archive under `PUBLIC/results/interactive/`. The optional three-method comparison cell is disabled by default. The existing solver kernels were not changed.

The wrapper reports native stopping status, action and analytic dual values, parameters, and density representation. Failed JKO steps stop the trajectory and retain a labelled partial result. Returned momentum uses the paper sign convention. All three JKO methods receive the same legacy rounded Fourier operator (float32 frequencies and multiplication by 2*pi, then float64 squaring). Geodesic symbol construction differs as documented. Floating-point gaps retain their sign. Only the IPM JKO interval option checks every selected step with interval bounds.

### Fine-profile evidence

The geodesic figure uses the saved peaked DR runs `PUBLIC/results/drs_refine/geo_peaked_M255_N128.npz` and `geo_peaked_M511_N256.npz`. Each ran to its 60000-iteration cap. Their stored residuals are about 2.24e-11 and 5.89e-9, and relative objective gaps about 1.20e-10 and 5.50e-8. These are positive feasible exported paths with a 1e-12 uniform mixture, so these figures are not exact-zero evidence. Nine computed time levels and all spatial nodes are shown, without spatial smoothing. The notebook also exposes other saved refinements, labelled by provenance; the historical `diffusep` family differs from the fresh `diffuse` endpoint choice.

A new full DR JKO archive was computed at p=16, epsilon=1e-3, M=1024, and 384 steps from first positive time 1e-6 to final time 1e-2. File: `PUBLIC/results/interactive/jko_dr_p16_M1024_S384.npz`. It retains all 385 densities, diffusivities, iteration counts, floating-point gaps, and parameters. Its final and minimum-time profiles match the earlier saved refinement arrays exactly. Maximum mass error is 4.44e-16; maximum iterations per step is 982 against cap 50000; maximum floating-point gap is 1.78e-15. The minimum relative density is .22127790294435065 at time 3.598618184806567e-5. These are not interval certificates. This grid differs from the separate early-time refinement study and does not establish a continuum minimum. The notebook permits every time level to be inspected; the paper shows ten computed profiles in linear and logarithmic views. Runtime was about 28.8 seconds including that script's dual work, not a new controlled solver timing comparison.

### Newly explicit implementation safeguards

Appendix J gives the six solver algorithms and their distinct stopping rules. It documents warm starts, scalings, preconditioner regularization, Krylov curvature tests, line searches, density floors, feasible-path reconstructions, dual optimizations, Clarabel regularization/refinement, and the seven JKO IPM fallback variants.

A material distinction is that the geodesic DR kernel evaluates its perspective proximal cubic by 18 fixed safeguarded Newton updates. It does not explicitly branch on the theoretical vacuum inequality and returns no inner error bound. Its 1e-12 initialization is not a positive output floor. The exact proximal-map convergence theorem does not by itself bound this numerical truncation error. The main DR text now directs the reader to this distinction.

Other relevant details include a reciprocal-density floor 1e-14 in NK kernels, 1e-12 mixtures on separate geodesic evaluation paths, and clipping/normalization of IPM outputs. Returned NK floor activation is flagged, but this does not audit all internal trials. The historical JKO NK line search can exit at step 1e-14 without an Armijo success; the wrapper therefore rechecks its final gradient before advancing. The backend field named `certified` is only an acceptance flag unless interval validation was actually performed. Do not describe it as automatic rigorous certification.

### Validation and continuity

Both notebooks were executed in fresh kernels, including time controls, solver selection, solve callbacks, and an interval-validated small IPM flow. All six solver paths passed small-grid execution and archive round-trip checks. Paper-sign conservation residuals were at most 3.9e-15. Small JKO densities agreed across methods within 2e-7. Forced one-iteration DR/NK failures stopped after the first step with a partial status. These are software checks, not scientific convergence proofs.

The installed pdflatex compiled the 49-page export without warnings. All pages were visually reviewed, with detailed review of the fine plots and appendix. The native compiler still returned unknown status before a successful TeX run; source and existing editor remain unchanged in location. Evidence, pre-turn snapshots, publication copies, plot provenance, checks, and a final manifest are under `work/interactive_notebooks/`; PDF review files are under `tmp/pdfs/notebooks/`, both relative to the originating Codex directory. Earlier statements above that no solver experiments were rerun describe earlier editorial revisions; this revision includes the explicitly identified fine DR rerun and small software tests.


### Derivation and notation follow-up in the same revision

The user requested a derivation of equation (11) and asked why the scaled affine set was denoted K-tilde rather than K_beta. Section 2.3 now consistently defines K_beta = Q_beta K, distinguishing the beta-independent physical affine set K from its scaled coordinate representation. Appendix B.4 proves the isometry, conjugation formulas for the metric proximal map and affine projection, and the chain rule T = I - R + P(2R-I). It distinguishes the affine projection from its tangent-space projector P, the proximal input z_* from its output x_*, and states the differentiability assumption and its limitation at vacuum branch boundaries. The original-coordinate derivative is Q_beta^{-1} T Q_beta.

The user also asked to factor b out of equation (12). The text now defines H = Hessian(a), with nonzero eigenvalue lambda=(1+s^2)/q. The Hessian of b*a is b*H, and its proximal derivative is (I+b*H)^{-1}, with eigenvalues 1 and (1+b*lambda)^{-1}. The discussion of b and the new derivation use this convention consistently. The equation numbering (11) and (12) is preserved.

Appendix B.4 also derives equation (13), s=sqrt(beta)*h*kappa, directly from scaled momentum and the definition kappa=m/(h*q). It explains the time-integrated momentum convention, requires q>0, and makes no ratio assertion at vacuum. The identity does not require optimality.


### Proximal-step exposition and entropic DR (6 October 2026)

The user found the proximal-step selection paragraph and Section 2.4 cryptic. Both have been rewritten in place. The selection paragraph now fixes beta and the grid, explains b through the local slope 1/(1+b*lambda), derives the scalar-model decomposition T=r*P+(1-r)*(I-P), and illustrates why either extreme leaves a factor close to one. It distinguishes that illustrative model from the actual geodesic derivative and ties b=3 to the measured late-residual comparison at beta=1e6, M=63, N=64. The unexplained independent-cell numerical suggestion b≈0.1–0.2 was removed from this paragraph; no experiment or solver parameter was changed.

Section 2.4 now explains the inner DR solve versus the outer time loop, eliminates momentum in the local entropic proximal problem, proves its unique positive density output by a monotone scalar equation, and derives beta=1/tau by matching entropy and action curvatures. The exact T=I/2 calculation is restricted to the uniform-input minimizer. For nonuniform data, the exact local Hessian is given before introducing the small-scaled-momentum and previous-density approximations.

New Appendix B.5 proves a norm bound for the approximate entropic derivative, including the affine projection without a commuting assumption: eta(e0)=max{nu_max/(nu_max+e0), e0/(nu_min+e0)}. Balancing these two monotone terms yields e0=sqrt(nu_min*nu_max), eta=sqrt(C)/(1+sqrt(C)), and an O(sqrt(C)) iteration bound for fixed error reduction in that linear model. This is not a nonlinear DR convergence-rate theorem. The distinction is explicit in the main text and proof.

All numbered equations, eight figure blocks, five table blocks, and text outside these two passages and the new proof remain byte-identical to the source at the start of this revision. No solver experiments were run. The existing source and editor were retained. The native compiler still failed before successful compilation; the installed compiler and visual PDF review were used. Snapshots, checks, compilation logs, and review images are under `work/proximal_step_exposition/` in the originating Codex directory.

The current export after this exposition revision has 50 pages; Appendix B.5 begins on page 35. The installed compiler passed without warnings or overfull boxes.


### Relocation into the paper repository (8 October 2026)

At the user's request, the authoritative LaTeX source and existing PDF were moved, without content changes, to `/home/benamou/BBD/antidiffusive-paper/numerical-rewrite/`. The previous paths in the originating Codex `outputs/` directory are forwarding symlinks so the existing editor and prior links continue to resolve. Edit the new canonical source in future work; do not create a second independent copy at the old path.

The new directory contains `notebooks/` links to the two canonical interactive notebooks, their shared interface, requirements, and usage guide in the companion code repository. Its `PUBLIC` link supplies automatic project discovery when a notebook starts from the new directory. Solver kernels and saved data remain in `/home/benamou/BBD/antidiffusive-optimal-transport/PUBLIC`; these notebook links depend on that sibling repository. The new folder also links to this research context and to the v2 project instructions. Historical working evidence and compiler logs remain in the originating Codex directory. No numerical methods, manuscript content, or notebook cells were changed during the move.


### Density contrast in both problems (8 October 2026)

The user asked for a detailed explanation, preferably in the introduction, after the entropic-only model bound caused confusion. The introduction now explicitly states that high contrast can hinder both geodesic and entropic solves. It separates the shared variation of action curvature from the additional flat-direction/conservation geometry in geodesics. It explains that the entropic square-root contrast estimate is a result for the stated approximate linear model, not evidence that geodesics are immune to contrast.

Section 2.3 now defines the midpoint-weight contrast C_q=max(q)/min(q) on a positive-weight geodesic path. For constant scaled momentum ratio s, the ratio of nonzero action curvatures equals C_q. Variable s also changes their magnitudes and directions. The geodesic proximal derivative retains an eigenvalue one, so the projection-independent reflection norm estimate gives only ||T||<=1; a strict rate estimate needs information on the constraint geometry. The uniform-path formula provides a precise limitation: with b=1 and fixed beta, grid refinement drives the spectral radius to one while contrast remains one. No contrast-only rate can therefore hold uniformly over those grids with that fixed metric.

The explanation distinguishes midpoint weights from nodal densities: a zero at a single time node need not make its adjacent midpoint averages zero. The positive-weight Hessian formulas and finite-contrast estimates cannot be used at q=0; the closed action and proximal vacuum branch must be used there.

Section 2.4 now explicitly identifies the entropic Hessian's positive determinant e0^2/q^2, distinguishes the removal of the flat direction from removal of contrast dependence, and notes the additional eigenvalue separation caused by large scaled momentum. The balanced model factor tends to one as the density ratio min/max tends to zero. The parameter rule balances this obstruction without eliminating it.

All 35 numbered-equation blocks, eight figure blocks, and five table blocks were preserved exactly. No solver code, run data, or algorithm parameters changed. The source date is now 8 October 2026. The 52-page export compiled with installed pdflatex without warnings or bad boxes; the native compiler still returned unknown status. Current locations: introductory explanation on pages 1–2, geodesic discussion on pages 10–11, entropic explanation on pages 13–14. Working evidence is in `work/contrast_exposition/` under the originating Codex directory. The canonical source and PDF remain in the paper's `numerical-rewrite/` directory.


### LFP local convergence and the role of beta (8 October 2026)

The user explicitly requested replacing the explanatory discussion with an application of Liang--Fadili--Peyre (LFP), while retaining the agreed ASD-STE100-based English style. The user then asked to use the same framework to introduce beta. The introduction and Section 2.3 were rewritten accordingly; the original discrete problems, algorithms, saved experiments, 35 numbered equations, eight figures, and five tables were preserved.

The exact stationary geodesic iteration is now covered by Proposition 2.1 (Local DR convergence from LFP). The assumptions are positive endpoints, a fixed grid and positive parameters, and strict limiting proximal-input inequalities at zeros: nuhat<0 for zero nodal density; 2*b*qhat+mtildehat^2<0 for a zero action pair. These are precisely the remaining LFP non-degeneracy conditions for this splitting. At strictly positive nodal densities and midpoint weights, the conditions are automatic. They have not been certified for the saved runs.

The statement distinguishes the projected local error from the full error. T_infinity is the limit of powers of the linearized matrix T, not a nonlinear iterate. It is the orthogonal projector onto ker(I-T). The local rate statement is O(eta^ell) for (I-T_infinity)(z^ell-z_*), for any spectral radius rho(T-T_infinity)<eta<1. Full auxiliary and output rates follow when T_infinity=0. The text does not silently assume uniqueness or discard neutral directions.

New Appendix B.5 verifies convex qualification, partial smoothness on the fixed zero pattern, strict complementarity, proximal derivatives, and the correspondence M_J=R, M_G=P with LFP equation (5.4), Lemma 5.4, and Theorem 5.6(i). It proves ker(I-T)=(V_beta intersect ker(I-R)) direct-sum (V_beta^perp intersect ker R). In the fully positive case this is V_beta intersect ker(H), with H=gamma*Hessian(F_beta). At vacuum, multiplier directions can remain neutral without implying nonunique geodesics. The angle-only LFP formula for two locally polyhedral functions is explicitly excluded because the positive-weight action has nonzero curvature.

New Appendix B.6 gives the independent contrast calculation on positive paths. With (B_s*w)=delta_mtilde-s*delta_q, the Hessian quadratic form is b*sum(abs(B_s*w)^2/q). Defining mu_s and Lambda_s as the smallest/largest squared singular values of B_s restricted to V_beta yields cond(H_V)<=C_q*Lambda_s/mu_s when mu_s>0. This is a constrained-Hessian estimate, not a direct DR rate bound. The earlier entropic-model proof is now Appendix B.7.

Beta is introduced as a weight on momentum corrections whose effect is assessed through varrho(beta,b)=rho(T_beta,b-T_infinity,beta,b). At fixed b, changing beta also changes gamma=b*h*beta/dx. In the uniform model R is independent of beta, and beta changes the constraint projection; the existing exact spectrum proves the improvement at b=1. On nonuniform paths beta also changes s=sqrt(beta)*h*kappa, rotating curvature directions and changing positive curvatures. The uniform monotonicity therefore does not carry over by the same argument. The empirical beta=1e6 and b=3 selections remain explicitly tied to their recorded tests.

The full LFP bibliographic reference was added, with an explicit link to arXiv:1606.02116v6 for the theorem numbering. The existing source/editor and PDF paths are retained. No notebooks, kernels, run data, or solver parameters changed. Working evidence is in work/lfp_revision/ and tmp/pdfs/lfp/ under the originating Codex workspace.

Validation: the final export has 57 pages. The installed pdflatex completed without warnings or bad boxes. The native compiler still returned unknown status. All pages were rendered and reviewed, with detailed inspection of the new proposition, beta explanation, and proofs. The eight figures occur on pages 22, 23, 24, 26, 28, 30, 31, and 32, all before the appendices. Section 2.3 starts on page 9; Proposition 2.1 is on page 10; the beta discussion is on pages 11--12; Appendix B.5 starts on page 39; Appendix B.6 is on page 41. A section float barrier prevents figures from being deferred beyond the corresponding discussion.


### Simplification through a common LFP result (8 October 2026)

The user requested the largest useful simplification without loss of mathematical precision. The existing source was revised in place. The introduction, DR framework, parameter discussion, and several solver introductions were shortened. Common arguments were consolidated in Appendix B. Prose remains in the agreed ASD-STE100-inspired English: short sentences, stable technical terms, and explicit assumptions. A rough prose count fell from 16,270 to 13,556 words (about 17%); the compiled document fell from 57 to 50 pages. The estimate excludes much mathematical and figure material and is not an exact word count.

Proposition 2.1 now applies to both the geodesic splitting and the exact entropic JKO splitting. It retains the geodesic strict proximal-input conditions at zero, finite identification, the projected rate with T_infinity, and the distinction from a full-error rate. For JKO, positive input gives a positive minimizing density. At arbitrary fixed beta,gamma>0, the exact local Hessian of the scaled proximal objective is
H_JKO = (1/q) [[e0+b*zeta^2, -b*zeta], [-b*zeta, b]],
where e0=gamma*dx, b=e0/(tau*beta), and zeta=v/q. Its determinant is b*e0/q^2>0. Thus the full Hessian is positive definite, ||T||<1, T_infinity=0, and the full local LFP rate follows without a small-momentum or previous-density approximation.

The choices beta=1/tau and e0=sqrt(nu_min*nu_max) are explained separately. The first balances action and entropy curvatures at the uniform state. The second uses the explicitly approximate model zeta=0 and q=nu_old. Its sqrt(C)/(1+sqrt(C)) bound and O(sqrt(C)) fixed-reduction iteration estimate concern that linear model only. The exact local theorem does not require either approximation. No grid-uniform or contrast-uniform nonlinear rate is claimed.

Appendix B now contains the two local proximal maps and positivity of the entropic proximal output (B.1), vacuum subdifferential (B.2), common scaling and global qualification (B.3), LFP hypotheses, derivative, rates, and neutral directions (B.4), the positive constrained-geodesic Hessian contrast bound (B.5), and the approximate entropic parameter balance (B.6). The geometric role of beta, its effect on local curvature on nonuniform paths, and the saved empirical parameter selections remain explicit.

All 35 equation-environment blocks, eight figure blocks, and five table blocks were preserved byte for byte and in order. Existing existence proofs, numerical validation distinctions, notebook usage, all solver algorithms and safeguards remain. No notebook, solver kernel, experiment, data, or parameter was changed. This revision does not integrate the standalone source into the original manuscript.

Validation: the installed pdflatex produced the final 50-page export without warnings, undefined references, or bad boxes. All pages were rendered and visually reviewed; the common proposition, JKO analysis, and revised proofs were also checked at higher resolution. Section 2.3 and Proposition 2.1 begin on page 8, Section 2.4 on page 10, and the LFP proof in Appendix B.4 on page 33. All eight figures precede Appendix A. The native compiler again returned unknown status; the source and existing editor were retained. The canonical PDF was refreshed at its existing path, and the older editor/PDF symlinks still forward to these canonical files.

Working evidence is in work/lfp_simplification/ and tmp/pdfs/lfp_simple/ under the originating Codex workspace. The former contains source snapshots, controlled edits, preservation checks, build logs, and the final publication manifest. Earlier page numbers in this historical note refer to earlier exports.


### PDF line numbers for review (8 October 2026)

At the user's request, the existing LaTeX source now enables continuous marginal line numbers with linenoamsmath (mathlines). Numbering starts with the introduction and continues through the text, displayed mathematics, appendices, and references. The table of contents is excluded; figures and tables keep their existing numbered captions. These are rendered PDF line numbers, not source-file line numbers. Keep this review feature during subsequent edits unless the user asks to remove it. Text reflow can change later line numbers.

The scientific content is unchanged. Source changes are limited to loading and configuring the line-number package and enabling/disabling it at the introduction and contents boundaries. The existing source, editor, and PDF paths are retained. Verification records are in work/line_numbers/ and tmp/pdfs/line_numbers/ under the originating Codex workspace.


Opening revision (8 October 2026): the user marked the first sentence about near-zero density as too abrupt. The opening now introduces diffusive transport, the two numerical tasks on a periodic grid, and then the small-density issue in a separate paragraph. Keep this progression in future edits: concise prose must still establish context before introducing the difficulty. The rest of the source is unchanged; continuous line numbering is retained. Evidence: work/opening_revision/ in the originating workspace.


Introduction review annotations (8 October 2026): the user requested the precise expressions “dynamic conservation constraints”, “linearized rate of convergence”, and “allows an explicit rate computation”. The introduction now motivates the correction norm before introducing its momentum weight beta. It explicitly distinguishes the linearized DR operator from the objective Hessian: the Hessian determines the proximal derivative on smooth parts of the objective, and DR combines this derivative with the constraint-projection derivative. The vague caveat about a contrast-only bound was replaced by the definition of contrast for positive densities and the uniform-geodesic example: contrast remains one while the rate depends on grid and metric. The detailed entropic model assumptions and all mathematical statements in the body are unchanged. Source/PDF paths and continuous review line numbers remain in use. The annotated screenshots can refer to older layouts; locate their selected text in the current source before editing. Working evidence for the latest edit: work/contrast_intro_clarity/ in the originating workspace.


NK introduction follow-up (8 October 2026): the user asked for more detail about the method in the introduction. NK now has a separate paragraph describing action-minimizing elimination of momentum, positive unit-mass softmax coordinates, preconditioned conjugate gradients with Hessian-vector products, a line search, the positive semidefinite Hessian approximation, the local exact-Newton attempts for geodesics, and the uniform-density preconditioner. The paragraph refers to Section 4 for the remaining small-density limitations. This describes the implemented method without adding a historical novelty claim or a new convergence theorem. The detailed method sections and solver code are unchanged. Evidence: work/nk_intro_details/ in the originating workspace.


### DR auxiliary fixed point and primal solution (8 October 2026)

The user did not understand the role of z_* in Proposition 2.1. Section 2.3 now distinguishes the auxiliary state z^ell from the two outputs x^ell and y^ell, and their limits. The feasible minimizer is x_*=prox_{gamma J}(z_*); z_* is the limiting proximal input and need not be feasible or equal x_*. The fixed-point projection relation and optimality conditions are stated explicitly: z_*-x_* belongs to gamma*partial J(x_*), and x_*-z_* is perpendicular to V_beta=C-x_*. Thus the auxiliary displacement records a subgradient balanced by the affine constraint normal. The DR map is differentiated at z_*.

The proposition now labels x_* as the minimizing output and z_* as the limiting proximal input; hats mark input coordinates. The explanatory paragraph uses the density proximal map max(nuhat,0): a negative input gives a stable zero branch, while input zero is a nondifferentiable boundary. A zero minimizing density alone does not distinguish these cases. The second strict inequality gives the analogous condition for the perspective-action zero branch. The theorem, its hypotheses, numbered equations, figures, and tables are unchanged in substance. No solver code or numerical data changed.

The export now has 51 pages. Prior page references in this historical note describe earlier exports. The native compiler returned unknown status; the installed compiler was used to refresh the same PDF. Evidence, preservation checks, and render review are in work/dr_fixed_point_explanation/ and tmp/pdfs/dr_fixed_point_explanation/ under the originating workspace.


### Meaning of the LFP rate estimate (8 October 2026)

The user found the commentary after Proposition 2.1 incomprehensible. It now explains separately the strict input conditions at zeros, the two orthogonal components of the auxiliary error, the conditions for a full-error rate, and the scope of the exact-iteration theorem. A mathematical wording error was corrected: T_infinity selects the directions fixed by the linearized map; I-T_infinity removes them. The proposition bounds the latter component geometrically. Both components still converge to zero by the global result. No rate for the first component is asserted.

For a positive geodesic, the sufficient full-error condition is now written explicitly as positive objective curvature on every nonzero affine-feasible perturbation. Positive densities alone do not verify this condition. The geodesic zero-set statement refers specifically to density and midpoint-weight components, not all momentum zeros. The distinction between exact proximal maps and the implementation's finite Newton solves remains explicit. All proposition and numbered-equation statements, figures, tables, and content outside this commentary were preserved. The 51-page PDF was refreshed at its existing path. The native compiler returned unknown status; installed pdflatex and rendered-page inspection were used. Evidence: work/lfp_rate_explanation/ and tmp/pdfs/lfp_rate_explanation/ in the originating workspace.


Zero proximal derivative clarification (8 October 2026): the ambiguous sentence about a strict zero branch in Section 2.3 was replaced by the explicit input inequality 2*b*qhat+mtildehat^2<0. The action proximal map is constant (0,0) in a neighborhood of such an input, so its 2-by-2 derivative block in R is zero. The action Hessian itself is undefined at q=0. The separate scalar density derivative is now stated for positive and negative inputs, with nondifferentiability at input zero. The positive-output Hessian formula is explicitly evaluated at the proximal output. Evidence: work/zero_prox_derivative/ in the originating workspace.

The export remains at 51 pages. Figure 4 can now share a text page; this placement adjustment avoids a nearly empty page caused by the added explanation. The figure contents and all numerical data are unchanged.


Derivative notation (8 October 2026): in Section 2.3, D in R=D prox_{gamma J}(z_*) now explicitly means differentiation with respect to the proximal input. R is the Jacobian at z_*, characterized by prox(z_*+e)=x_*+R e+o(||e||). The text explains that R e is the first-order change in the proximal output. This clarification changes no theorem or algorithm. Evidence: work/proximal_D_definition/ in the originating workspace.


Affine perturbation space (8 October 2026): Section 2.3 now defines V_beta=C-x_* as the linear direction space of the scaled affine constraints before using it in the optimality conditions. Its vectors preserve the affine equations, not necessarily the nonnegativity constraints imposed separately by J. The metric paragraph gives the homogeneous geodesic conservation and midpoint equations, with zero endpoint variations, and the homogeneous entropic constraint. This makes the dependence on beta explicit: scaling momentum changes the Euclidean direction space and its orthogonal projector without changing the original physical constraints. No theorem, numbered equation, figure, table, algorithm, or numerical data changed. Evidence: work/feasible_Vbeta/ in the originating workspace.


### Explain convergence through the error before introducing terminology (8 October 2026)

The user found Section 2.3 difficult to follow because it introduced too many specialized terms. The section is now titled “Convergence speed and parameter choices”. It starts with the purpose of the calculation, then follows a small error through one DR iteration. R is introduced as the first-order response of the proximal output; P as the response of the constraint projection; their combination gives T and the explicit recurrence e^{ell+1}=T e^ell+o(||e^ell||). The spectral radius is defined before the rate statement, and the fixed directions selected by T_infinity are explained before they occur in the proposition. Technical terms such as primal solution, active-set identification, and normal error have been replaced in the main narrative by descriptions of what the objects do.

The common LFP proposition retains its exact-iteration assumptions, strict geodesic input conditions at zero, eventual zero-set agreement, projected geometric rate, and full-error conclusion when T_infinity=0 (always for the entropic step). The geodesic Hessian discussion now explains first why the proximal step can leave one component unchanged. The sufficient positive-curvature condition on feasible perturbations, the contrast limitations, the uniform-path calculation, and all recorded parameter comparisons remain. The illustrative scalar model now explicitly distinguishes Pe=e from Pe=0. The fixed-point subgradient/normal relations were moved into Appendix B.4, where their two optimality conditions are stated.

This is an exposition revision, not a change to a solver, theorem, data set, or parameter choice. All 35 numbered-equation blocks, eight figures, five tables, and all labels were preserved. The notation explanations requested in earlier annotations remain, but now occur in a single line of reasoning. The source and editor paths are unchanged. The native compiler returned unknown status; the existing PDF was refreshed with installed pdflatex and checked visually. Evidence: work/convergence_pedagogy/ and tmp/pdfs/convergence_pedagogy/ in the originating workspace.


Exact entropic rate versus parameter model (8 October 2026): the user found “without a density or momentum approximation” unclear. Section 2.4 now identifies H_JKO as the Hessian of the local objective b*a(q,v)+e0*e(q), excluding the proximal quadratic term. The exact local DR rate uses this Hessian at the minimizing density and momentum; its positive definiteness holds for every q>0 and real v. The replacements zeta≈0 and q≈nu_old are introduced only in the approximate model used to choose e0 before solving, not as assumptions of the local convergence theorem. All mathematical statements and experiments are preserved. Evidence: work/jko_exact_vs_model/ in the originating workspace.


Log-density solve and entropic curvature clarification (8 October 2026): Section 2.4 now explains that the scalar numerical unknown is s=log(q): substitute q=exp(s), solve for real s, then recover a positive density. In the scalar-solve appendix, the input momentum is consistently written vhat, the scaled momentum used in Section 2.4. The parameter discussion explicitly evaluates the Hessian at q=1, v=0. Its entries e0 and b are the second derivatives in density and scaled momentum; setting them equal gives beta=1/tau. The resulting proximal derivative (1+e0)^(-1)I explains the equal first-order reduction of perturbations. This is an exposition and notation clarification; no solver, theorem, data, or parameter is changed. Evidence: work/jko_log_and_curvatures/ in the originating workspace.


Projected error estimate clarification (8 October 2026): the user again found the role of (I-T_infinity)e^ell unclear. Section 2.3 now writes the orthogonal decomposition explicitly. T_infinity extracts directions left unchanged by the linear map T; the general LFP estimate bounds the complementary component geometrically. It states separately that no rate for the first component follows from this estimate, although both components tend to zero because z_* is the actual DR limit. The nonlinear remainder can change the first component. If the fixed-direction space is trivial, T_infinity=0 and the bounded component is the full error. Proposition 2.1 and all mathematical results, numerical data, and solver settings are unchanged. Evidence: work/projected_error_clarity/ in the originating workspace.

The updated export has 51 pages; the clarified decomposition is on page 9 and Proposition 2.1 starts on page 10. Installed pdflatex succeeded without warnings, while the native compiler returned unknown status.

Figure 7 may now share a text page, avoiding a nearly empty page introduced by reflow. Its contents are unchanged.


Exact locations of zeros (9 October 2026): Proposition 2.1 now replaces the phrase “the same zero sets” by two componentwise equivalences. From one finite iteration ell0 onward, the density entries of the proximal output are zero exactly where their own limiting density entries are zero; the analogous statement holds separately for midpoint weights. Entries with zero limit are exactly zero at every later iteration, while those with positive limit remain positive. This concerns proximal outputs x^ell under the proposition's strict limiting-input assumptions, not an assertion that density and midpoint-weight arrays have identical zero patterns. The theorem is unchanged in substance. Evidence: work/zero_sets_explicit/ in the originating workspace.

Action-proximal heading (9 October 2026): in the same review, the user marked “Why the action step can leave an error unchanged” as awkward. The heading is now “Effect of the action proximal map”. An opening sentence says that the paragraph studies the first-order output change caused by a small input change. This also avoids suggesting that a linearized invariant direction is an exactly unchanged finite nonlinear error. The Hessian, derivative, and convergence statements are unchanged.


Explicit bounds for the three DR errors (9 October 2026): the user marked “the same bound” as unclear. Proposition 2.1 now writes the norm bounds for z^ell-z_*, x^ell-x_*, and y^ell-x_* explicitly. Under T_infinity=0, each is bounded by C_eta*eta^ell after some ell_eta, for every rho(T)<eta<1; C_eta does not depend on the iteration. Appendix B.4 now shows that each output error is at most the auxiliary error, by nonexpansiveness of the proximal map, its reflection, and the affine projection. Thus a common C_eta can be chosen for all three bounds; this does not assert identical observed or optimal convergence rates. The theorem and solver settings are unchanged. Evidence: work/explicit_error_bounds/ in the originating workspace.


Meaning of the Hessian criterion (9 October 2026): the user marked “full-error rate” as unclear. The paragraph following the action-proximal derivative now states the logic explicitly: for a minimizing geodesic with positive densities and midpoint weights, positive second variation of J on every nonzero affine-feasible perturbation is sufficient for T_infinity=0. Proposition 2.1 then bounds the three unprojected norms of z^ell-z_*, x^ell-x_*, and y^ell-x_* geometrically, with the admissible eta range and the restriction to sufficiently late iterations stated. The Hessian condition, proposition, and scientific claims are unchanged. Evidence: work/error_norm_clarity/ in the originating workspace.


Boundary value of the local proximal objective (9 October 2026): Appendix B.1 now evaluates the objective explicitly at q=0. Finite action forces v=0 and the action term vanishes, but the two quadratic penalties give (qhat^2+mhat^2)/2. Substitution of q=0 into the reduced formula f gives exactly this value, so the same scalar minimization includes the boundary. The derivative at zero is identified as the right derivative. No theorem, solver, or numerical data changed. Evidence: work/proximal_boundary_value/ in the originating workspace.


Explicit proximal minimization (9 October 2026): Appendix B.1 now starts with the complete objective b*a(q,v)+(q-qhat)^2/2+(v-mhat)^2/2. It fixes q>0 before minimizing over v and writes the first-order equation b*v/q+v-mhat=0 before eliminating v. This makes the reduction to f(q) self-contained. The boundary calculation and all mathematical results are retained. Evidence: work/proximal_objective_explicit/ in the originating workspace.


High-frequency momentum explanation (9 October 2026): the paragraph after the uniform-path rate proposition now writes the Fourier conservation relation for a constraint-preserving perturbation. At fixed beta and fixed amplitude of the density time increment, scaled momentum has amplitude proportional to |k|^(-2). At the uniform path, the proximal derivative acts only on momentum, so the small momentum fraction explains the slow high-frequency modes through the stated rate formula. The text distinguishes a density time increment from a density amplitude and keeps the temporal index fixed in the frequency comparison. All propositions, numbered equations, data, and parameters are unchanged. Evidence: work/high_frequency_momentum/ in the originating workspace.


Meaning of sigma squared (9 October 2026): the uniform-path discussion now introduces an explicit nonzero constraint-preserving perturbation w=(delta nu,delta mtilde,delta q) with one density Fourier/sine component. It gives each component norm relative to the density norm and writes sigma^2 as the scaled-momentum squared norm divided by the total squared norm. The relative squared-norm decrease under R is (1-r^2)*sigma^2, not sigma^2 itself. This is a first-order proximal calculation; the following proposition accounts for the constraint projection and gives the full DR rate. Propositions, numbered equations, data, and parameters are unchanged. Evidence: work/sigma_norm_fraction/ in the originating workspace.


Relative momentum norm (9 October 2026): the phrase “small momentum fraction” after the uniform-path proposition was replaced by the exact ratio ||delta mtilde||^2/(||delta nu||^2+||delta q||^2)=beta*d_n/[16*pi^4*k^4*(2-d_n/4)]. The comparison keeps beta and the temporal mode fixed and concerns relative perturbation norms, not an absolute momentum size or mass fraction. The ratio decreases as |k|^(-4); its smallness is equivalent to small sigma^2. Evidence: work/relative_momentum_norm/ in the originating workspace.


Exposition rule after the follow-up (9 October 2026): avoid compressed expressions that require reconstructing an unstated mathematical comparison. Name the quantities, write the relation, state what remains fixed, and then explain the consequence. Section 2.3 was reviewed with this rule. The text now specifies error norms rather than “full error”, Hessian eigenvalues/eigenvectors rather than unspecified “curvatures”, the exact DR factor when beta changes, and the dependence of the local beta upper value on kappa. The scalar R example names the two orthogonal spaces explicitly. All numbered equations, propositions, figures, tables, and content outside Section 2.3 were preserved. Evidence: work/relative_momentum_norm/.


### Complete exposition review (9 October 2026)

The user asked for a rereading of the whole document because compressed expressions made the reasoning difficult to follow. The review covered all eight main sections, ten appendices, figure/table captions, and notebook instructions. The revision names the quantities being compared, defines technical terms at use, states what is fixed, and explains transitions between calculations. Short sentences must not omit mathematical reasoning. This preference applies to future edits throughout the manuscript.

The common affine constraint set in scaled coordinates is now written mathcal C_beta, distinct from the inverse-Laplacian operator mathcal C (macro C). V_beta is the direction space of that affine set. The geodesic DR notebook description now uses the Euclidean norm of the stored scaled difference, matching paper_notebook_tools.py; applying the beta-weighted norm there would count the momentum scaling twice. No solver code changed. The Newton-decrement description was checked against run_newton_benchmark_suite.py and now specifies the positive-model solve H_plus*d=g and diagnostic g^T*d/2.

The 35 numbered-equation blocks, one numbered align block, five propositions, 11 plot-coordinate blocks, seven tabular blocks, and 90 labels were preserved. The revision adds intermediate unnumbered calculations and explanatory prose. No solver experiments were rerun. This was an exposition and local consistency review, not an independent reproduction of every historical numerical record. Source snapshots, controlled edits, preservation checks, reading coverage, compilation, and rendering evidence are in work/full_clarity_review/ and tmp/pdfs/full_clarity_review/ in the originating workspace.

The complete review export has 55 pages. Earlier PDF page references in this historical note refer to earlier layouts. Continuous review line numbering and the table of contents remain enabled.

Final verification: installed pdflatex completed successfully without warnings on the final source. The built-in compilation check again returned unknown status; the source was not altered in response. All 55 rendered pages were reviewed in contact sheets, with detailed inspection of pages 8, 11, 12, 37, 41, and 50. The final equality between the subgradient-difference space and E-perp is explicit in Appendix B.4. The PDF was refreshed in place; the original editor forwarding paths remain valid.


Proximal Hessian clarification (9 October 2026): the user found the sentence about excluding the quadratic distance term unclear. Section 2.4 now identifies H_JKO explicitly as the Hessian of action plus entropy, and I+H_JKO as the Hessian of the complete proximal objective at fixed input. Differentiating the optimality equations gives (I+H_JKO)*delta_output=delta_input, which explains the inverse in the derivative of the proximal map. No mathematical claim or solver is changed. The two earlier passages selected for deletion on page 9 remain removed. The PDF remains 55 pages; installed pdflatex succeeded without warnings, and pages 13-15 were checked visually. Evidence: work/jko_hessian_distance/.


Explicit Pinsker claim (9 October 2026): in Appendix E.3, the ambiguous sentence about a direct result at P=Q is replaced by a statement of the weighted Pinsker inequality before the proof. When P=Q, the density equals the minimizing density, the relative entropy is zero, and the weighted L1 distance is zero; equality follows explicitly. The proof then assumes P differs from Q. The PDF has 56 pages, with the five bibliography entries kept together on the final page. The mathematical results and numerical contents are unchanged. Installed compilation passed without warnings; the affected pages 43-56 were reviewed visually. Evidence: work/pinsker_explicit_claim/.


Density arrays for action and zero counts (9 October 2026): the user found feasible reconstruction and unmodified proximal output unclear in the introduction to Section 5. The introduction now names the geodesic constraints and explains the density correction, midpoint averages, and recomputed least-action momentum. Section 5.2 gives the DR operations explicitly: start from the density part of Y, project each interior density onto the nonnegative unit-mass set in Euclidean norm, mix with the uniform density with weight 1e-12, retain the endpoints, and recompute momentum using Section 4. The recorded DR curve retains the best action obtained up to each checkpoint. Section 5.4 specifies that zero counts and the corresponding profiles use the density and midpoint arrays from X, with no subsequent normalization or positive mixture. These descriptions were checked against proximal_dr_baseline.py, proximal_dr_scaled.py, paper_notebook_tools.py, and run_geodesic_references.py. No solver code, numerical data, or mathematical result changed. The PDF now has 57 pages; installed compilation succeeded without warnings and affected pages 19-57 were checked visually. Evidence: work/geodesic_output_explanation/.


QDLDL definition (9 October 2026): Section 5.2 now identifies QDLDL as the direct linear solver used by Clarabel to obtain each IPM search direction through LDL-transpose factorization. The name links to https://clarabel.org/stable/user_guide_linsolvers/. The stopping tolerances are explicitly assigned to IPM, and Appendix J.4 distinguishes the linear solver from the conic iteration and time limits. The definition was checked against Clarabel documentation and the local benchmark. This changes no solver setting or numerical data. The PDF remains 57 pages; installed compilation succeeded without warnings and the edited pages were checked visually. Evidence: work/qdldl_definition/.


Unified action and path terminology (9 October 2026): after another annotation about reconstructed action, the user said that reconstruction/path/action terminology throughout the text was confusing. A review of the complete manuscript replaced 37 passages in the main text, captions, and appendices. No form of reconstruct remains in the source or rendered PDF. Each former occurrence now names the operation: density clipping/normalization/mixing, momentum calculation under conservation, Gibbs density evaluation from the dual multiplier, or recomputation of a trajectory. For geodesics, X denotes the proximal output used for zero counts; (bar-nu, bar-m) denotes the path used for action evaluation; V is explicitly the original action sum evaluated on that path. The appendix uses V-D_G(chi), with the multiplier identified, instead of reconstructed action or an unevaluated dual functional. Future edits should preserve this distinction rather than invent new labels for the same objects. The two affected headings now read Objective upper bound and dual lower bound and Geodesic IPM: conic solve and action evaluation. Numbered equations, propositions, plot coordinates, tabular data, bibliography entries, and labels were preserved. No new numerical experiments were run. The PDF remains 57 pages. Installed pdflatex passed without warnings; all pages were reviewed in contact sheets, with detailed checks on the action formula and notebook description. The native compiler returned unknown status. Evidence: work/action_path_terminology/.


Purpose of action-evaluation corrections (9 October 2026): Section 5.2 now explains why the density output from the affine DR projection is projected onto nonnegative unit-mass arrays: affine feasibility does not enforce nonnegativity. Changing densities requires recalculating momentum. The 1e-12 uniform mixture is an implementation choice that permits the reciprocal-midpoint formula for least-action momentum; the geodesic optimization problem still permits zero densities. At zero midpoint weights, finite action imposes zero momentum and a compatibility condition with conservation. The projection, mixture, and momentum calculation serve only the action upper-bound evaluation and do not feed back into DR or the zero counts. No solver settings, mathematical statements, or numerical data changed. Installed pdflatex passed without warnings; the edited pages 20-22 were checked visually. The native compiler returned unknown status. The PDF remains 57 pages. Evidence: work/action_evaluation_reason/.


DR comparison figure caption (9 October 2026): Figure 1 now states that each row follows one DR solve, with evaluations after iteration 1 and then every 100 iterations. Each green point plots eta(V) for the lowest action evaluated up to that iteration; segments join consecutive recorded points. The plot legend reads DR evaluations instead of DR checkpoints. The sampling and running minimum were checked against run_geodesic_references.py and proximal_dr_scaled.py. All plot coordinates and numerical data are unchanged. The 57-page PDF compiled without warnings; affected pages 22-24 were checked visually. Evidence: work/dr_figure_caption/.


IPM tolerances in Figure 1 (9 October 2026): the caption now explicitly lists the four stopping tolerances, 1e-4, 1e-6, 1e-8, and 1e-10. Section 5.2 explains that each value sets Clarabel's feasibility tolerance and its absolute and relative primal-dual gap tolerances; the plotted eta(V) is separately evaluated using the common dual reference. This was checked against geodesic_clarabel.py settings and run_geodesic_references.py. No settings or data changed. The 57-page PDF compiled without warnings; affected pages 20-23 and 25 were checked visually. Evidence: work/ipm_caption_tolerances/.


DR eigenvalue notation and numerical procedure (9 October 2026): the unexplained mu in Section 5.3 was removed. The paragraph now identifies the eigenvalues as those of a numerical approximation of the linearized DR matrix T. Checking v2/scripts/dr_jacobian_local.py showed two inaccuracies in the old description: the derivative is approximated by centered finite differences with increment 1e-7 at the final DR iterate, and the script retains abs(eigenvalue) < 1 - 1e-6, rather than merely excluding an open 1e-6 band around the unit circle. The revised text states this exact criterion and does not infer that discarded eigenvalues equal one. The 12 saved rows in PUBLIC/results/dr_conditioning/jacobian_local.json still support the reported comparison: maximum absolute difference 0.0006419047, with ten differences at most 1e-4. No solver code, data, or theorem was changed and no experiment was rerun. The 57-page PDF compiled without warnings; affected pages 23 and 25 were checked visually. Evidence: work/dr_eigenvalue_symbol/.


Why only DR has a curve in Figure 1 (9 October 2026): the caption now explicitly attributes the plotting difference to the saved benchmark records. DR has intermediate action evaluations from one solve; IPM has final results from separate solves at four stopping tolerances; NK has one final result. No intermediate action evaluations for IPM or NK were saved in the matched benchmark, so their results are unconnected points. This is a limitation of the recorded comparison, not a property of the algorithms. No runs or data changed. The 57-page PDF compiled without warnings; only page 22 changed and its final rendering matches the visually checked page. Evidence: work/figure_recording_difference/.


### Section 2.3: four-part narrative (9 October 2026)

The user found the section difficult to follow because it had too many paragraph headings and no clear narrative hierarchy. Section 2.3 now has four numbered subsubsections: Local convergence of DR; Effect of beta and b on the DR iteration; Exact convergence factor for the uniform geodesic; Parameter choices for nonuniform geodesics. An opening paragraph states the progression and distinguishes the common local theorem from the geodesic parameter analysis; entropic parameter choices remain in Section 2.4.

The first part derives R, P, and T, states the zero-input assumptions, and keeps the sufficient constrained-Hessian condition for T_infinity=0 beside Proposition 2.1. The second part explains the action Hessian and the separate effects of beta and b on R and P. The illustrative R=rI model was moved here from the numerical recommendations. The third part now proceeds from Fourier conservation to the component norms, sigma squared, the proximal norm decrease, and then Proposition 2.2. Its existing bound for every b is explicitly used to explain why changing b alone cannot overcome a small sigma. The final part contains the nonuniform-path limitations and the recorded beta/b comparisons, without interrupting them with another model.

This is a structural and exposition revision. All 35 numbered-equation blocks, the numbered align block, five proposition blocks, 11 tikzpicture blocks, seven tabular blocks, and the bibliography were preserved byte-for-byte. All 90 existing labels remain, and four subsubsection labels were added. Source content outside Section 2.3 is unchanged. No numerical experiments were rerun. The user-requested deletions and explicit definitions from earlier annotations remain.

The PDF remains 57 pages. The built-in compilation check returned unknown status; installed pdflatex completed without warnings. The edited section and all pages with changed text or pagination were visually checked. The source, editor forwarding path, and exported PDF remain the same. Evidence: work/section_23_narrative/ in the originating workspace.


### Persistent style requirements and removal of unrelated asides (9 October 2026)

The user explicitly required that every sentence directly support its nearby context and asked to preserve all previous style recommendations. The project instructions in `v2/AGENTS.md` now contain a dedicated “User's manuscript style requirements” section. The active rewrite's `AGENTS.md` is already a symlink to that file, so the same rules apply in both directories. These are continuing project requirements, not merely preferences for one paragraph.

The consolidated rules cover local relevance; a clear narrative with few informative headings; definitions before use; distinct and stable notation; explicit referents and error norms; complete comparisons with normalization and fixed parameters; concise English that preserves reasoning; justification of assumptions; separation of theorems, models, numerical observations, and unresolved claims; exact identification of solver arrays; informative captions; and preservation of all user-requested deletions. Do not replace precise mathematics by compressed labels such as momentum fraction or reconstructed action. Do not insert elementary explanations or editorial asides unless they are needed for the immediate argument. Informational questions should be answered without automatically editing the manuscript.

The manuscript was reviewed through the main sections, captions, and appendices for these asides. The edit removes announcements of later topics, explanations of notation choices, returns to unrelated solver comparisons, and references to the history of drafting or notebook revisions. The common affine constraint set is now mathcal S_beta throughout Sections 2.3 and Appendix B, while mathcal C remains the inverse Laplacian. The sentence comparing their notation is removed. The sentence about nonzero fixed directions of T is now conditional: the projected estimate covers the case where T has eigenvalue one; it does not assert that such a direction exists for the computed geodesics.

There are 92 controlled prose edits and 20 replacements of the common affine-set symbol. All 35 numbered-equation blocks, one align block, five propositions, 126 unnumbered displays, 11 tikzpicture blocks, seven tabular blocks, and the bibliography were preserved, allowing only the consistent affine-set renaming within formulas. All 94 labels remain. No solver settings or stored numerical data changed, and no experiments were run. Source snapshots, the exact edits, preservation checks, build logs, and visual checks are in `work/local_context_style/` in the originating workspace.

The export now has 56 pages. Installed pdflatex completed without warnings after two passes; the built-in compiler returned unknown status. All rendered pages were checked, with closer inspection of the common constraint notation and Proposition 2.1 on pages 8-9. The PDF and source stay in their existing locations.

During this cleanup the user also questioned the length, complexity, and purpose of Proposition 2.1. Its role was explained: justify the local convergence estimate obtained from T, with the projected error when T_infinity is nonzero and all three errors when it vanishes. The current statement also contains zero-set stabilization. The proposition itself was retained unchanged in this edit; a separate simplification would need to decide where to state the zero-set conclusion and its strict-input assumptions.


Formula paraphrases (9 October 2026): at the user's request, removed the sentence beginning “This requires positive second variation” after the constrained-Hessian condition in Section 2.3. The formula and its consequences remain. Added the persistent style rule that prose should not merely verbalize a clear formula. The manuscript edit is exactly this one-sentence deletion. Installed pdflatex completed without warnings; the native compiler returned unknown status. The export remains 56 pages; only page 10 changes apart from subsequent review line numbers, and its rendering was checked. Evidence: work/remove_formula_paraphrase/.


### Document-wide removal of formula paraphrases (9 October 2026)

The user requested a scan of the whole manuscript for sentences that merely repeat formulas. Reviewed the main text, captions, and all ten appendices. Shortened 28 passages, including repeated descriptions of the closed action, variable-block sizes, the metric, the zero proximal branch, the meaning of a derivative, the components of T, the numerator and denominator in sigma squared, the entropic Hessian, the softmax gradient, and the square-completion identity. Four redundant sentences were removed inside Proposition 2.1: two after zero-set identification and two after the three geometric bounds. Its assumptions and mathematical conclusions remain the same. Two repeated implementation sentences were also removed. Necessary definitions, proof steps, nontrivial interpretations, and numerical distinctions remain.

All 126 unnumbered displays, 35 equation blocks, the align block, eight figures, seven tabular blocks, the bibliography, 94 labels, and 91 headings are byte-for-byte unchanged. Source snapshots and an exact 28-edit manifest are in work/formula_redundancy/. No solver runs or data changes. Installed pdflatex completed without warnings after two passes; the built-in compilation check returned unknown status. The export has 55 pages. All pages were rendered and inspected for layout, with closer checks of Proposition 2.1, sigma squared, and the softmax gradient. The same canonical source and PDF were updated, without opening a new tab.


Numbered strict-input hypotheses (9 October 2026): the two assumptions in Proposition 2.1 now carry equation number (12), label eq:dr-strict-input. Four references in the local-convergence discussion and Appendix B.4 point directly to that number. The local zero-output discussion uses the second condition by reference and specifies the limiting proximal input. Removed the redundant, misleading sentence about differentiability at zero outputs. The assumptions themselves are unchanged. Subsequent equation numbers were updated automatically. The persistent style rules now require numbering hypotheses that are referenced later. The 55-page PDF compiled without warnings after two installed-pdflatex passes; the native check returned unknown status. Only pages 9, 10, and 37 changed beyond renumbering, and all three were visually checked. Evidence: work/numbered_hypotheses/.

During this edit, the user asked what the scalar R=rI illustration contributes to eta. It gives spectral radius max(r,1-r) when both constraint and orthogonal spaces are nonzero, hence any larger eta below one in the local theorem. It does not provide a quantitative eta bound or a b choice for a nonuniform geodesic. The scalar-model paragraph was not edited in response to this informational question.


Removed the scalar DR illustration (9 October 2026): following the user's repeated annotation of the full R=rI block and the standing instruction to remove unnecessary detours, deleted that block from Section 2.3.2, including T=rP+(1-r)(I-P) and its discussion. It provided neither an explicit rate estimate nor a parameter rule for the nonuniform geodesics and was not used in the following proof. The transition now states directly that s=0 on the uniform geodesic and that varying beta at fixed b changes only P. The uniform-geodesic calculation and Proposition 2.2 remain unchanged. Do not reintroduce the scalar-model detour. All numbered equations, propositions, labels, figures, tables, and bibliography are unchanged. The export remains 55 pages, compiled with installed pdflatex without warnings after two passes; the native compiler returned unknown status. All 18 pages affected beyond review line numbering were rendered and visually checked. Evidence: work/remove_scalar_model/.


### Section 2.3: approved three-part structure (9 October 2026)

The user approved integrating the former separate parameter-effects subsection into the passages where its formulas are used. Section 2.3 now has three subsubsections: 2.3.1 Local convergence of DR (page 8); 2.3.2 Exact convergence factor for the uniform geodesic (page 10); 2.3.3 Parameter choices for nonuniform geodesics (page 11). The local action Hessian and the action block of R now follow the definition of R. The zero-output differentiability discussion is consolidated before Proposition 2.1. The uniform case follows the local-convergence statement directly. The scaled ratio s=sqrt(beta)*h*kappa and the separate effects of beta and b now accompany the recorded parameter comparisons. This passage states explicitly that these local formulas provide no explicit bound below one for rho(T-T_infinity) on nonuniform paths.

The midpoint-weight contrast definitions and discussion now appear in Appendix B.5 (page 37), beside their Hessian bounds. The two previous labels sec:dr-parameters and par:geocontrast remain as aliases at the new locations. The strict-input assumptions are now numbered (13) after automatic equation renumbering. The removed scalar R=rI model remains absent.

This is an exposition and structural edit. All 36 numbered equation blocks, 124 unnumbered displays, the align block, five propositions, eight figures, seven tables, the bibliography, and 95 labels are preserved as multisets. Source content outside Section 2.3 and Appendix B.5 is unchanged. No solver runs or data changes. Exact edits, source snapshots, preservation checks, build logs, and rendered-page evidence are in work/merge_parameter_section/ in the originating workspace.

The existing PDF export now has 54 pages. The built-in compilation check returned unknown status. Two installed-pdflatex passes succeeded, with no warnings or overfull/underfull boxes in the second log. All 54 pages were rendered and visually reviewed in contact sheets, with closer inspection of the local linearization, uniform/nonuniform transition, and Appendix B.5. The canonical source and PDF remain in their existing locations, and no additional editor tab was opened.


### Entropic-step terminology and positivity perturbation (12 October 2026)

Applied the two corrections discussed after annotations on page 6. Removed the synonym "arrival-frozen" from Section 1.3 and its remaining occurrence in the notebook appendix; the manuscript consistently uses "entropic step". The positivity explanation now defines nu_epsilon=(1-epsilon)*nu_star+epsilon*nu_old and m_epsilon=(1-epsilon)*m_star, with 0<epsilon<1, before referring to small epsilon. It states conservation and the convexity bound showing that action does not increase. It then compares the negative entropy term of order epsilon*abs(log(epsilon)) at zero entries with the O(epsilon) variation at positive entries, yielding a strictly smaller objective and a contradiction. This replaces the undefined "small mixture weight" and the vague reference to an increase in other terms.

All numbered equations, propositions, figures, and tables are unchanged. The full appendix proof is unchanged. No solver or data changes. The canonical source and PDF are updated in place; the export remains 54 pages. Installed pdflatex succeeded without warnings or box diagnostics on the final source; the native compiler returned unknown status. All 54 pages were rendered and visually reviewed, including a detailed check of page 6. Evidence: work/entropic_two_comments/ in the originating workspace.


### Explicit global DR convergence statement (12 October 2026)

Following the user's approval, Section 2.3 now states global convergence as Proposition 2.1 (page 8), after defining the scaled coordinates and common DR iteration and before the local analysis. The assumptions specify M>=3, fixed positive beta and gamma, positive geodesic endpoints with N>=2 or a positive entropic input with tau>0, and exact proximal maps and affine projections. From every initial auxiliary vector, the auxiliary sequence converges to a DR fixed point and both primal sequences converge to its minimizing proximal image. The proposition packages the application of the classical DR theorem already proved in Appendix B.3; it adds no new mathematical claim. The text explicitly distinguishes this asymptotic convergence from an iteration bound for a prescribed accuracy.

The section title is now "Convergence and parameter choices". Its three subsubsections remain; the common definitions and global proposition precede 2.3.1. The earlier assertion in Section 2.1 and the conclusion of Appendix B.3 refer to the new proposition. The previous local proposition is now 2.2 and the uniform-path rate proposition is now 2.3; their statements are unchanged. Numbered equations, figures, and tables are unchanged. All prior terminology corrections and deletions are preserved. No solver runs or data changes.

The existing export now has 55 pages. Installed pdflatex succeeded after two passes with no warnings or box diagnostics in the final log; the built-in check returned unknown status. All pages were rendered and visually reviewed, with detailed checks of pages 8-9. The new proposition is on page 8, the local statement on page 10, and Appendix B.3 on page 36. The canonical source and PDF remain in place, and no new editor tab was opened. Evidence: work/dr_global_statement/ in the originating workspace.


### Detailed construction of a DR fixed point (12 October 2026)

At the user's request, Appendix B.3 now details the construction of a DR fixed point from a minimizer x_star. The affine normal space is V_beta^perp. The subdifferential sum rule yields g in partial J(x_star) with -g in V_beta^perp. For z_star=x_star+gamma*g, the proximal optimality condition and strong convexity give prox_{gamma J}(z_star)=x_star. The normal displacement -gamma*g gives the affine projection of the reflected proximal point, and substitution into the DR update proves the fixed-point identity. The global theorem then gives convergence to a fixed point, without claiming that every initialization converges to this particular constructed point. The proof fits on page 36. Appendix B.4 now names Liang--Fadili--Peyre in its heading.

Existing numbered equation blocks, proposition statements, figures, and tables are unchanged. No theorem claims, solver settings, or data were changed. The canonical source and PDF were updated in place; the current export has 56 pages. The native compilation check returned unknown status. The final installed-pdflatex pass succeeded without warnings or box diagnostics. All pages were rendered, with detailed review of pages 3, 36, and 37 and contact-sheet review of the remaining repaginated pages 38-56. Evidence, exact edits, source snapshots, final build log, and publication hashes are in work/dr_fixed_point_details/ in the originating workspace. No additional editor tab was opened.


### Connecting proximal derivative blocks to the DR linearization (12 October 2026)

The user found the isolated statement about derivative one at positive density inputs incomprehensible. Section 2.3.1 now explains that the geodesic proximal map acts separately on nodal densities and action pairs, so its derivative R is block diagonal. It gives the identity block for positive density inputs, the Hessian formula for action pairs with positive limiting weight, and the zero blocks under the strict-input assumptions. The zero-entry discussion was moved next to the positive blocks, before combining R with the affine projection. The text explicitly defines T as the derivative of a complete DR iteration. Appendix B.4 now explains why zero outputs need a differentiability argument and identifies T by equation (12), including in the change-of-coordinates sentence.

This is a local exposition edit. All numbered equation blocks, proposition statements, figures, tables, and labels are preserved. No theorem claims, solver settings, or numerical data changed. The export remains 56 pages. The built-in compilation check returned unknown status; two installed-pdflatex passes succeeded, with no warnings or box diagnostics in the final log. All pages were rendered. Text comparisons after stripping marginal line numbers and image comparisons outside the line-number margin identify changes only on pages 8, 9, 36, and 37; these four pages were visually inspected. The canonical source and PDF were updated in place, with no new editor tab. Evidence and publication hashes: work/dr_derivative_narrative/ in the originating workspace.


### Purpose of the zero-entry derivative paragraph (12 October 2026)

Following the user's renewed request to remove statements without an explicit role in the nearby argument, the paragraph in Section 2.3.1 now connects assumptions (13) directly to the existence of R required by Proposition 2.2 when a minimizing geodesic contains zero entries. It gives the zero derivative blocks through local constancy of the corresponding proximal coordinates and refers to Appendix B.4 for the proof. The standalone remarks about the undefined action Hessian and nondifferentiability of density clipping at input zero were removed from the main text. No other manuscript content was changed.

The canonical PDF remains 56 pages. The native compilation check returned unknown status; installed pdflatex succeeded without warnings or box diagnostics. All pages were rendered. Only page 9 changed in body text and layout after excluding marginal line numbers; that page was visually inspected. The canonical source and PDF match the verified build. Evidence: work/dr_zero_block_purpose/ in the originating workspace. No new editor tab or solver run.


### Geometric narrative for slow DR convergence and momentum weighting (12 October 2026)

The user requested a simpler geometric explanation of slow convergence and of why beta should be large but not arbitrarily large, with the status of heuristic arguments made explicit. Section 2.3 now has three subsubsections: Geometry of slow convergence; Why a larger momentum weight helps; Why a larger weight can also slow convergence. The rewritten discussion occupies pages 8-10 and reduces the relevant main-text word count from 1518 to 1142. It compares beta at fixed b, explicitly adjusting gamma, and distinguishes fixed physical perturbations from their scaled versions.

The local explanation uses the exact identity ||Tw-w||=||Rw-w|| for w in V_beta: feasible perturbations nearly unchanged by the proximal derivative are nearly unchanged by the complete linearized DR iteration. Its proof was added to Appendix B.4. The uniform-path discussion defines the angle between a feasible Fourier--sine mode and the subspace of zero momentum. It identifies sin(theta)^2 with the explicit norm ratio sigma^2, adds a two-panel schematic within the standalone LaTeX source, and writes the exact b=1 factor as max(1/2,cos(theta_min)^2). Increasing beta improves this uniform factor until its 1/2 plateau; the uniform calculation does not predict deterioration for larger beta.

For a fixed nonuniform path, s=sqrt(beta)*h*kappa rotates the unchanged local action direction (1,s) toward momentum as beta grows. Fixed physical feasible perturbations with nonzero momentum also become momentum-dominated in scaled coordinates. Alignment can recur when the perturbations are supported where |s| is large. The local rotation is exact, while the implication for the full nonuniform convergence rate is explicitly heuristic and gives no universal optimal beta or upper threshold. Appendix B.4 now proves the local momentum-correction identity b*sqrt(1+s^2)/(q+b*(1+s^2)) <= 1/sqrt(1+s^2). Values beta=1/(h^2*kappa^2) are presented only as rotation diagnostics. The pre-existing large-beta comparison is explicitly attributed to the companion DR note at M=63,N=64,b=1; the b comparison retains its recorded residual window and notebook choice beta=10^6,b=3. No new solver run or empirical claim was introduced.

The detailed local theorem was moved to Appendix B.4 as Proposition B.1 (page 35), with its assumptions and conclusions unchanged except removal of the contextual phrase 'displayed above'. The full uniform-path proposition is now Proposition D.1 (page 40), with equivalent explicit hypotheses and the same claims. The common global proposition remains Proposition 2.1 in the main text. Technical norm decompositions and the uniform asymptotics moved to Appendix D. The scalar R=rI detour remains absent. All 96 labels, 36 numbered equation blocks, eight existing figure environments, and five table environments remain. Existing figures and tables are byte-for-byte unchanged; only eq:sigma and eq:rate were extended with equivalent definitions. All other numbered equation blocks are unchanged, though relocation updates their numbering.

The canonical source and PDF were updated in place; the export remains 56 pages. The native compiler returned unknown status. The final installed-pdflatex pass succeeded without warnings or box diagnostics. Algebraic and numerical checks verified the feasible-direction identity, local momentum correction, uniform plane eigenvalues, and quoted parameter scales. All 56 pages were rendered and all changed body pages reviewed, with detailed inspection of pages 8-11, 34-36, 40, and 55. Evidence, source snapshots, assembly script, preservation checks, math checks, final build log, and publication hashes are in work/dr_geometric_narrative/ in the originating workspace. No additional editor tab was opened.


### Concrete meaning of a small DR correction (12 October 2026)

The user found the sentence about a feasible direction that changes little incomprehensible. Section 2.3.1 now defines Tw as the error after one iteration of the linearized DR map for an error w in V_beta. The norm identity is followed by a quantified consequence: if ||Rw-w|| <= 0.01 ||w||, the triangle inequality gives at least 99% of the initial error norm after that iteration. This concerns one linearized step and makes no new claim about the asymptotic rate. Only the two surrounding sentences changed; equations and the appendix proof are unchanged.

The canonical source and PDF were updated in place. The export remains 56 pages. The native check returned unknown status; installed pdflatex succeeded without warnings or box diagnostics. Text comparison excluding marginal line numbers identified page 9 as the only changed body-text page. That page was rendered and visually verified. Evidence and publication hashes: work/dr_error_retained/ in the originating workspace.


### Explicit DR error steps and an interactive mode illustration (12 October 2026)

The user requested clearer technical exposition and visual trajectories for different proximal configurations, then asked whether the density-contrast estimate comes from Fourier-mode mixing by conservation. Section 2.3.1 now defines auxiliary, proximal, and projected errors before forming T, with the linearized steps u=Re, v=P(2u-e), and e_next=e+v-u. The action's unchanged direction is explained by amplitude changes at fixed momentum-to-weight ratio; its perpendicular contraction is given explicitly. The uniform-path section includes the concrete 5-degree and 45-degree spectral factors and distinguishes the spectral radius from reduction in every individual iteration.

The nonuniform discussion now locates spatial Fourier-mode mixing in the varying coefficients of the proximal derivative. Conservation and midpoint constraints remain separate by spatial Fourier frequency. Section 2.4 defines the approximate entropic factors r_i=nu_i_old/(nu_i_old+e0), identifies the two terms in the contrast bound, and states that this bound holds for any orthogonal projector and uses only the extreme densities. Appendix B.6 explains that multiplication by varying r_i becomes Fourier convolution while P remains block diagonal in Fourier coordinates. Thus the contrast estimate is not a quantitative estimate of mode mixing. No full-problem rate or contrast-independent guarantee was added.

The interactive illustration is /home/benamou/.codex/visualizations/2026/10/05/01a10ab4-bf39-7221-b6d0-c6cb9548d29a/dr-proximal-trajectories.html. It uses the exact two-dimensional invariant plane of the uniform-path linearization, in density/weight then momentum coordinates: R=diag(1,1/(1+b)), P the projector onto (cos(theta),sin(theta)). Relative beta equals beta/beta_45=tan(theta)^2, and the auxiliary initial error is (1,0), with unit norm. Four presets use relative beta 0.01, 1, 100 at b=1 and relative beta 1 at b=100. Their plane spectral radii are approximately 0.990099, 0.5, 0.5, and 0.703598. Controls show the proximal, reflection, projection, and auxiliary-update stages; error curves share a common logarithmic scale. Repeating the linearized proximal map alone leaves this horizontal initial error unchanged. This is a linearized mode illustration, not a new nonlinear solver experiment or a demonstration of deterioration at large beta for a nonuniform path.

All 96 labels, 36 numbered equation blocks, six propositions, eight figure environments, and five table environments are unchanged. The native compilation check returned unknown status. Two installed-pdflatex passes succeeded, with no warnings or box diagnostics in the final pass. All 57 PDF pages were rendered and visually reviewed, including detailed checks of the main exposition and entropic-bound appendix. The visualization was checked in a temporary browser at desktop, 360px, and 320px widths, including all presets, stage controls, animation, series visibility, and state handling; no JavaScript errors or horizontal overflow remained. Matrix checks verified the displayed trajectories and spectral radii and confirmed the contrast bound for a variable-density entropic example. The canonical source and PDF were updated in place, and no new editor tab was opened. Evidence, source snapshots, math checks, browser checks, and publication hashes are in work/dr_visual_exposition/ in the originating workspace.


### Trajectories drawn on the angle figures (12 October 2026)

The user preferred the trajectories and their explanation directly on the angle figures. Section 2.3.2 now replaces the schematic two-panel drawing with three embedded vector panels on page 10. The first two show actual proximal-error trajectories of the uniform-path linearization at theta=10 degrees and theta=45 degrees, both at b=1, from auxiliary error e0=(1,0), with the same axes and twenty iterations. Their final proximal-error norms are 0.5509769378 and 9.584308263e-6. The third panel enlarges one iteration at theta=45 degrees: e1=(1/2,1/2), u1=(1/2,1/4), reflected point=(1/2,0), v1=(1/4,1/4), and e2=(1/4,1/2). Colors, labels, initial state, normalization, and model status are stated beside the drawings. The nearby explanation follows the visible vertical proximal correction, reflection, orthogonal projection, and horizontal auxiliary update. These are matrix trajectories, not new nonlinear solver runs.

The existing inline visualization was updated in place at /home/benamou/.codex/visualizations/2026/10/05/01a10ab4-bf39-7221-b6d0-c6cb9548d29a/dr-proximal-trajectories.html. Both panels now show angle arcs and trajectories on identical axes, at the same b and iteration count. The selected configuration is compared with 45 degrees when its angle is below 30 degrees, and otherwise with approximately 5.7 degrees (relative beta=0.01). The error-iteration graph was replaced by this geometric comparison. The numerical recurrence and saved-state format remain compatible with the previous illustration. Initial display without saved state uses iteration 8, proximal stage. Parameter changes preserve the chosen iteration count. The user's saved configuration (relative beta=0.01, b=100, iteration 34, update stage) was explicitly checked.

All pre-existing numbered equations, labels, proposition statements, eight numbered figure environments, and five tables are unchanged. The export remains 57 pages. The native compiler returned unknown status; the final installed-pdflatex pass succeeded without warnings or box diagnostics. All pages were rendered, and comparison outside the line-number margin found eighteen changed page bodies, all visually reviewed; pages 9 and 10 received detailed review. The browser checks covered both angle arcs, all presets, identical axis ticks, animation, state restoration, and 360px/320px widths, with no JavaScript errors or horizontal overflow. The canonical source and PDF were updated in place. Evidence, snapshots, exact trajectory values, source diff, browser checks, and publication hashes are under work/dr_angle_trajectories/ in the originating workspace.


### Two explicit steps on each angle drawing (12 October 2026)

The user asked to detail the two DR steps as in the preceding explanation. Section 2.3.2 now uses two rows of angle drawings on page 10, with both theta=10 degrees and theta=45 degrees in each row. Step 1 shows the vertical proximal displacement e1 to u1 over the existing twenty-iteration proximal trajectories. Step 2 shows reflection, orthogonal projection, and the auxiliary update. The vector from u1 to v1 is drawn as a dashed black arrow and copied at e1 as a solid black arrow ending at e2. This makes the difference between the projected point and the next auxiliary iterate visible. The nearby text explains why the illustrated correction is almost vertical at 10 degrees and horizontal at 45 degrees, and connects this to the remaining horizontal error. Both configurations retain b=1 and e0=(1,0). Numbered equations, labels, propositions, eight numbered figures, and five tables are unchanged.

The existing interactive angle illustration now has direct controls for the two main steps. Its stage labels group reflection, projection, and update under step 2, and the copied correction vector is shown on both panels. The comparison angle is now 10 degrees when the selected angle is at least 30 degrees, and 45 degrees otherwise. The default without saved state is iteration 1. Existing saved states remain compatible. Label placement was revised for the clustered points at small angles.

The canonical export remains 57 pages. The built-in compiler returned unknown status; the final installed-pdflatex pass succeeded without warnings or box diagnostics. All pages were rendered, fifteen changed page bodies were visually reviewed, and page 10 was checked in detail. Matrix checks confirmed the projection and update; browser checks covered the two step controls, presets, animation, state restoration, and 360px/320px layouts without errors or horizontal overflow. Evidence and publication hashes are in work/dr_two_steps/ in the originating workspace.


### Numbered DR geometry figure and ordered panels (12 October 2026)

The user requested captions and figure numbers and found the complete trajectory difficult to read before the two-step construction. The geometry drawings now form Figure 1, on page 11, with six panels in three rows. Panels (a,b) isolate the proximal displacement at 10 and 45 degrees; (c,d) show reflection, constraint projection, and the copied DR correction; (e,f) show the twenty-iteration proximal trajectories. The first row no longer superposes a full trajectory on one proximal displacement. A shared caption defines the axes, parameters, initial state, colors, arrows, iteration sampling, and linearized-model status. The text refers explicitly to the panels and explains that the vertical factor 1/2 follows from b=1 in R=diag(1,1/(1+b)). A float barrier keeps the figure before the nonuniform-path discussion.

The eight pre-existing figures retain their content and now have numbers 2 through 9. LaTeX references and captions were checked after recompilation. Existing numbered equations, propositions, and tables are unchanged, and all plotted trajectory coordinates are preserved. The canonical export now has 58 pages. The built-in compiler returned unknown status; the final installed-pdflatex pass completed without warnings or box diagnostics. All pages were rendered and the changed layouts were visually reviewed. Evidence, source snapshots, source diff, compilation logs, renders, and publication hashes are under work/dr_numbered_figure/ in the originating workspace. The interactive illustration was not changed in this revision.


### Geometric and measured effect of the proximal parameter b (12 October 2026)

The user requested a figure beside the paragraph about changing b at fixed beta and choosing b=3. New Figure 2, on page 13, compares b=0.3,1,3,10 in four columns, with the same uniform-path mode at theta=45 degrees and e0=(1,0). It shows the proximal displacement from the common input e1=(1/2,1/2), then reflection/projection and the copied DR correction, then all twenty iterations of the proximal trajectory. The projector and coordinate scales are fixed. The remaining proximal norms after twenty iterations are approximately 0.04162392, 9.584308e-6, 5.341933e-5, and 0.0002053856. The stronger proximal displacement for b>1 does not give a smaller twenty-iteration error in this mode; the trajectories oscillate. The mode calculation is illustrative and does not select b=3 for the nonuniform solver.

The bottom panel plots the existing Table 1 data for the three endpoint pairs, at beta=1e6, M=63, N=64, over residuals from 1e-5 to 1e-9. Data were extracted directly from the unchanged table: Peaked [3272,1080,560,1890], Box [4637,1431,1304,4336], Diffuse [5674,1703,630,2096]. Each row has its smallest measured count at b=3 among the four tested values. The caption distinguishes these recorded runs from the linearized mode. No nonlinear solver was rerun.

All nine pre-existing figures, numbered equations, propositions, and tables are unchanged in source content. References now resolve to ten figures. The PDF has 59 pages. The native compiler returned unknown status; the final installed-pdflatex pass succeeded without warnings or box diagnostics. The exact two-dimensional recurrence and projection were checked, all pages were rendered, and the twenty-two changed page bodies were visually reviewed, with a detailed check of the new figure. Evidence, snapshots, plotted data, source diff, build logs, renders, and publication hashes are under work/dr_b_figure/ in the originating workspace. The existing interactive illustration was not changed.


### Entropic coefficient notation (12 October 2026)

The user rejected e_0 because it was too close to the DR error notation e^ell and e^0. The entropic coefficient is now omega = gamma Delta x, with b = omega/(tau beta), throughout the main text and appendices. All 44 occurrences were replaced, including the Hessian, parameter-balance proof, and scalar-solver description. The DR error notation is unchanged. Preserve this distinction in subsequent revisions; earlier context entries using e_0 for this coefficient are superseded.

The canonical source and PDF were updated in place. The export remains 59 pages. The native compilation check returned unknown status; installed pdflatex succeeded without warnings or box diagnostics. The only changed PDF pages are 14, 15, 36, 40, 42, and 56; each was rendered and visually checked. Figures, tables, and propositions are unchanged. Evidence and publication hashes are in work/entropic_parameter_notation/ in the originating workspace.


### Fine-grid solver comparison in Section 5.2 (12 October 2026)

The user requested iteration counts and computing times on finer grids; comparison of density curves is deferred to a later request. Section 5.2 now includes Table 1 on page 23, with thirteen rows: DR, IPM, and NK for the peaked and diffuse pairs at M=127 and 255, N=64, plus the peaked IPM run at M=511. These are saved historical runs, not new solves or extensions of the matched one-thread Figure 3 benchmark. The table explicitly reports four threads for DR, one for IPM, and eight for NK. DR uses beta=1e6, b=1, and 3000 iterations; NK uses the refinement stopping rule and its 500-outer/600-inner limits, with the M127 peaked run marked as capped. IPM uses QDLDL with tolerance 1e-10. Its times include setup and solve, median of three runs at M127/255 and one run at M511. DR includes checkpoint action evaluations; separate dual optimization is excluded from the reported primal times.

The gap column is newly computed as (V-D_ref)/D_ref, with the final IPM dual value reused for all methods at the same pair and grid. These finer-grid references differ from the independent 1e-12 reference used for Figure 3. DR uses its best recorded action; IPM and NK use their final actions. Sources are PUBLIC/results/dr_vs_nk/dr_vs_nk.json, results/refinement_v2/space_refine_v2.json, ipm_clarabel/results/geodesic_scaling.json, and the underlying geodesic_runs JSON files. Source records were added to Appendix I.3. The prose distinguishes comparable peaked-pair gaps from the more accurate IPM diffuse-pair results and records the approximately 61-fold IPM time increase from M127 to M511, with iterations increasing from 18 to 21. Do not interpret the different thread and stopping settings as a controlled common-accuracy speedup.

The export now has 61 pages and six tables; the ten figures, thirty-six numbered equation environments, six propositions, and five earlier table blocks are unchanged in source content. Earlier table numbers increase by one and references were recompiled. The native compiler returned unknown status; final installed-pdflatex compilation succeeded without warnings or box diagnostics. All twenty-two changed page bodies were rendered and reviewed, including a detailed check of the new table. Evidence, source snapshots, data with source hashes, recomputed gaps, build logs, renders, and publication hashes are in work/geodesic_fine_comparison/ in the originating workspace. No new editor tab was opened.


## New DR--IPM version, beta sweep, and IPM geodesic validation (12 October 2026)

The explicit request for a new version authorizes the new source/PDF and editor tab. The report removes NK from the introduction, numerical comparisons, flow comparisons, method section, proof appendix, algorithms, and conclusions. The least-action momentum formula remains, now in Section 3.5, since it is needed for both retained methods. Six pre-existing proposition statements are preserved verbatim. Existing user deletions and notation corrections remain.

Thirty new DR solves compare ten fixed weights (1, 1e2, 1e4, 1e5, 3e5, 1e6, 3e6, 1e8, 1e10, 1e12), three endpoint pairs, M63/N64, b1, 3000 iterations, one thread and selected CPU. Each starts from the same linear interpolation. Figure 4 (page 24) plots a common-reference relative action gap, not residual norms with beta-dependent scaling. Table 2 (page 23) compares the first recorded gap <=1e-8: beta1e6 versus3e6 gives peaked500/.41s versus700/.57s, box1400/1.07s versus2800/2.14s, diffuse2700/2.04s versus900/.69s. These are individual runs with evaluations after1 and every100 iterations, not universal optima. At the final budget the peaked1e6/3e6 gaps both lie near the dual-reference accuracy scale.

Eleven existing IPM archives provide complete density, momentum, and dual arrays; no new IPM solve was necessary. The three M63/N64 references use tolerance1e-12. Peaked/diffuse refinements use M127/255 at N64 and N128/256 at M63, tolerance1e-10. Independent mpmath.iv evaluation at40 decimal digits bounds primal action above and analytic dual below. Exact-real problem inputs are the unit-mass normalization of supplied binary64 endpoint arrays; the operator uses exact mathematical pi. Endpoint changes <1.6e-15; all positive path corrections <9.1e-14. Bounds concern fixed-grid objective error, never density/continuum error or exact vacuum. Raw mass/conservation defects are extended-precision diagnostics, not interval bounds. Baseline relative interval-gap bounds are about2.014e-11,5.357e-11,3.185e-10; all11 are listed in Table4(page27). Baseline results agree when reevaluated at60 digits. AppendixF.2 gives the interval protocol.

Figure5(page26) shows nine IPM density snapshots per pair atM63/N64 in linear/log views. Figure6(page28) separates spatial refinement at t1/2 from temporal refinement at the common time of largest64vs128 discrepancy (peaked63/64,diffuse13/32). No spatial smoothing or positive display floor is used. Same-grid DR/IPM max-time L1 differences are1.2752e-7,1.4729e-7,1.2181e-7 for peaked/box/diffuse. At DR exact-zero nodes the largest IPM values are1.4021e-9,7.7885e-8,3.5998e-9. These are agreement checks, not minimizer error bounds. Temporal max-L1 differences64vs128 and128vs256: peaked.0814375,.0261713; diffuse.000269885,.000110409. Solver agreement therefore does not settle time discretization.

Reproducible scripts, arrays, hashes and parameter records are beside the report in `dr-ipm-evidence/`. Working evidence, source snapshots, composition scripts, six build passes and page renders are under `work/dr_ipm_report/` in the originating chat workspace. The native compiler returned unknown status; installed pdflatex completed with no warnings, unresolved references or box diagnostics on the final pass. All62 final pages were rendered and visually reviewed, with detailed figure checks. The new .tex was opened in the built-in editor; the old source and PDF remain byte-for-byte unchanged.

## Central geodesic observation: diffusivity transition and vacuum (12 October 2026)

The user clarified that the narrowing sign change of signed diffusivity near a density minimum is the observation to validate and emphasize. Do not remove or marginalize this mechanism as an unrelated heuristic. State the observed behavior, its independent checks, its conditional mathematical implication, and the precise missing validation.

Section 4.8 (pages 30-31), Figure 9 (page 32), and Table 6 (page 30) now focus on the peaked geodesic, N=64, cell j=15 (midpoint time31/128), and M=63,127,255. Figure 9 shows midpoint density q on a logarithmic scale, time-rate momentum m/h, and signed diffusivity kappa=m/(hq), with full-domain views and a zoom on x in[.50,.59]. All quantities use the normalized positive IPM candidates already validated by interval action bounds. Reconstruct the momentum with the paper negative inverse-Laplacian convention and the least-action constant. No additional floor or smoothing is applied.

For the unique positive-to-negative adjacent-node pair in that window, positions are [.539683,.555556], [.543307,.551181], [.545098,.549020]. Their separation is1/M. The diffusivity differences are .1147790555,.1071622264,.0987643420; the smaller endpoint densities are .04667580094,.01777428065,.002356460600. The diffusivity variation remains near.1 while the interval width falls by a factor255/63. The momentum curves remain smooth-looking, whereas the quotient changes sharply near the trough. This is evidence from three fixed-time-grid numerical solutions, not proof of a continuum jump.

Independent saved DR positive action-evaluation paths have exactly matching normalized endpoints. They use beta1e6,b1 and residual<1e-12, after9707,22770,42607 iterations. Recomputed diffusivities at the same two nodes differ from IPM by at most7.4987e-8,4.6960e-7,2.67291e-6 respectively. These DR candidates include the1e-12 uniform mixture and must not be used for exact-zero counts. New 40-decimal-digit interval calculations confirm the opposite signs for the normalized saved IPM candidates using exact binary64 input data and mathematical pi; these are not enclosures of exact minimizers. No new solver run was performed.

The interpretation is conditional: if the limiting density and time-rate momentum are continuous, a genuine jump in their quotient forces the density to vanish. Establishing this conclusion requires time refinement and control of the limiting density, momentum, and one-sided diffusivity values. The positive-grid objective certificates alone do not supply such control.

Reproducibility: dr-ipm-evidence/check_diffusivity.py, data/diffusivity_observation.json (source hashes, comparisons and interval enclosures), and data/peaked_diffusivity_M*_N64_j15.npz. Work snapshots, four build passes and rendered reviews are in work/geodesic_vacuum_observation in the chat workspace. The native compiler returned unknown status; the installed compiler verified the export without warnings or unresolved references. The historical numerical_part_rewrite report remains unchanged.

## Switch to the active report and integration of the latest comments (12 October 2026)

The user explicitly requested that subsequent work and annotations use the new DR--IPM report, with the latest corrections included. Continue in numerical_part_dr_ipm.tex/.pdf, including when an annotation still carries the historical numerical_part_rewrite path. The explicit DR--IPM links and the legacy numerical_part_rewrite aliases under the chat workspace outputs/ now resolve to the active files. The historical source/PDF in the paper directory remain unchanged.

Integrated clarifications: the vacuum argument now defines the limiting density rho and time-rate momentum w, displays equality of the left/right quotient limits at positive rho, and illustrates the mechanism with the continuous local profiles rho=|x-x0| and w=x-x0. The comparison at 60000 iterations explicitly uses a common iteration cap rather than a common objective-gap threshold; its redundant sentence about the larger gap was removed. The quantitative diffusivity transition, its DR/IPM checks, and all fourteen figures remain unchanged.

The small-grid spectral diagnostic is moved from Section 4.4 to Appendix B.7 and defines both compared factors. The twelve stored eigenvalue/residual archives were rechecked against the producer: retain eigenvalues with modulus below 1-1e-6; select residuals after the first third of the run and above 1000 times their minimum; use the last up to 2000 consecutive updates for the geometric contraction factor. Eleven runs reach relative residual below 1e-13; the M31/N16/beta1e4/b0.1 run hits 200000 iterations. The largest absolute spectral/observed difference is .0006419047227, and ten differences are at most1e-4. Filtering cannot distinguish exact neutral directions from genuinely slow contracting modes. These are numerical comparisons, not rate bounds. The evidence record is dr-ipm-evidence/data/spectral_comparison_check.json.

All six proposition blocks, fourteen figure blocks and nine table blocks are preserved verbatim in this update. The current export has 65 pages. An obsolete float barrier was removed to avoid a page containing only two lines. Source snapshots, link migration records, five build passes and page reviews are in work/switch_dr_ipm_report under the chat workspace. The native compiler returned unknown status; the installed compiler verifies the exported PDF.

Current navigation: the beta comparison is Figure 4 (page 24); IPM profiles are Figure 5 (page 27); the diffusivity study is Section 4.8 (pages 30–32), Figure 9 (page 31), and Table 6 (page 30); the continuity argument is on page 32; the spectral diagnostic is Appendix B.7 (page 50). All 65 final pages were rendered and visually reviewed.

## Figure 10: logarithmic density scale (12 October 2026)

The user requested a logarithmic scale for the finer DR geodesic profiles. Both panels of Figure 10 now use the same logarithmic density axis, spanning 1e-13 to 20, with ticks at 1e-12, 1e-8, 1e-4 and 1. The existing eighteen curves and 6912 coordinate pairs are unchanged; their values lie between 1e-12 and 13.8966313. The caption identifies the action-evaluation density and its existing 1e-12 uniform mixture. No new clipping, density floor or solver run was introduced. Continue using these logarithmic panels in subsequent revisions. Working evidence and build logs are in work/figure10_logscale in the originating chat workspace.

The report remains 65 pages. Only page 33 content changes; its final rendering was reviewed at 1500px. Installed pdflatex completed without warnings or box diagnostics. The native compilation check returned unknown status.

## Density contrast in the introduction (13 October 2026)

The user approved an introduction that states the positive role of density contrast: a large contrast can slow DR convergence, and the approximate entropic model quantifies its effect and guides the proximal parameter. The text also retains the dependence on constraint geometry, grid and metric. This replaces the negative-only contrast sentence and its uniform-geodesic example. The definition of density contrast remains. No new rate claim or numerical result was added; the approximate model is explicitly identified. Working snapshots and build evidence are in work/intro_density_contrast in the originating chat workspace.

## Simpler explanation of slow DR convergence (13 October 2026)

The annotated paragraph in Section 2.3.1 now explains the mechanism through the two steps: projection corrects constraint violations and leaves constraint-preserving errors unchanged; if the proximal step also barely changes one of these errors, the linearized DR iteration makes little progress. The displayed norm identity and the 1%/99% example were removed from the main text. The identity and its proof remain in Appendix B.4, and the reference following the flat-direction calculation was updated. Preserve this simplification in future revisions. All fourteen figure blocks, nine tables, six propositions and numbered equation blocks are unchanged. Working snapshots and verification are in work/dr_slow_explanation in the originating chat workspace.


## Mathematical terminology sweep (13 October 2026)

The user requested a report-wide sweep after annotating “this derivative” in the uniform-path discussion. The active DR--IPM source now defines R as the input derivative of prox_gammaJ at the limiting auxiliary input z_star, with beta and gamma fixed, through its first-order input/output expansion. Hessians are evaluated at the corresponding proximal output x_star. At the uniform path the text explicitly gives R(delta_nu,delta_mtilde,delta_q)=(delta_nu,r delta_mtilde,delta_q), r=1/(1+b). Preserve the distinction between a nonlinear proximal map and the matrix acting on infinitesimal perturbations.

The sweep covers the full main text and appendices. It names the affine projection and its derivative P separately; specifies both objects defining the mode angle; defines the approximations R_model and T_model before use; states the objective, scaling and output point of the constrained Hessian; defines its condition number; and identifies the scalar action gradient and convex subdifferential used at vacuum. The finite-difference diagnostic now identifies the auxiliary input being perturbed and distinguishes this finite iterate from the limiting fixed point. Norm conventions and the JKO acronym are specified at first use. The beta-sweep interpretation refers to observed action gaps, not an unmeasured density error.

The high-contrast JKO comparison now identifies the two compared methods, discrete L1 norm, saved-time maximum, and epsilon values 1e-5 and 1e-6. Rechecked drs records in PUBLIC/ipm_clarabel/results/jko_chain_check_nk.json give maxima 1.6148077484554046e-9 and 2.285708939828157e-9, with iteration counts 138264 and 386869. No solver run or new numerical result was added.

All 14 figure blocks, 9 tables and 6 proposition statements are byte-for-byte preserved, as are equation labels and the earlier removal of the main-text percentage example. The PDF remains 65 pages. The native compilation check returned unknown status; installed pdflatex completed without warnings, unresolved references or box diagnostics. All page bodies were visually reviewed, with detailed checks of the revised definitions and proofs. Working snapshots, 61 focused replacement records, build logs, page comparisons and renders are in work/math_terms_sweep in the originating chat workspace. The historical report is unchanged.


## Proportional variations and explicit scaling language (13 October 2026)

Following the annotation on “amplitude”, replaced the description of a local action pair by proportional changes of q and scaled momentum, preserving their ratio. The identity a(cq,c mtilde)=c a(q,mtilde), c>0, now justifies the vanishing second derivative along the ray. Do not reintroduce “amplitude of the pair”. The other two amplitude occurrences now identify the modulus of the momentum Fourier coefficient, and multiplication of a positive smooth DLSS solution by a positive constant. Related wording about stretched coordinates, a dominant horizontal error, and terms that “compete” or “interact” was replaced by the specified scaling, error component, or comparable sizes. Seven targeted wording corrections preserve all figures, tables, propositions, numerical data and 34 numbered equation environments.

The current PDF remains 65 pages. Installed pdflatex completed without warnings or box diagnostics; the native check returned unknown status. Final pages 8, 9, 10, 39, 41 and 56 were rendered and reviewed at 1500px; all other page bodies match the previous verified export. Snapshots, exact changes, build log and renders are in work/proportional_variations in the originating chat workspace.


## Reading the two-step DR illustration (13 October 2026)

Simplified the explanation of Figure 1 by removing the sentence about panels isolating one proximal displacement and describing the reflection, projection and copied correction directly. The user clarified that the term “panels” is acceptable; retain it with the existing letter labels. The text and caption supply the omitted first iteration: R e^0=e^0 and e^1=P e^0, before the displayed iteration from e^1 to e^2. All plotted coordinates and numerical results are unchanged. Working snapshots and build checks are in work/figure_rows_explanation in the originating chat workspace.


## Synthesis of the roles of beta and b (13 October 2026)

The user approved an explicit concluding synthesis in Section 2.3.3. It distinguishes the geometry controlled by beta at fixed b from the proximal contraction controlled by b at fixed beta; contrasts the uniform-path plateau with the intermediate values favored by nonuniform tests; and states the empirical default beta=1e6, b=3 for the tested M=63, N=64 grid. It also distinguishes the illustrative choice b=1 in Figure 1 and recalls that varying beta at fixed b adjusts gamma=b h beta/Delta x. This synthesis replaces the previous two closing sentences. No solver data, figure, table, proposition or numbered equation was changed. Working evidence is in work/beta_b_summary in the originating chat workspace.


## Removal of the action-refinement detour (13 October 2026)

The user explicitly requested deletion of the separate spatial-refinement paragraph in Section 4.8, following its annotation on page 32. Removed the paragraph reporting action values for M=31,63,127,255 at N=64 and the associated floating-point gap comparison. Do not reintroduce this detour in the vacuum argument. Working evidence is in work/remove_action_refinement in the originating chat workspace.

The verified export now has 64 pages. Figure 10 shares page 32 with its explanation; Section 5 starts on page 33. Installed pdflatex completed without warnings or box diagnostics. Changed page layouts were rendered and reviewed; the native compilation check returned unknown status.


## Space-time density and diffusivity maps (13 October 2026)

At the user’s request, generated standalone colormaps from the saved positive IPM candidates for the peaked geodesic, M=63,127,255 and N=64. The density map uses q=(nu^j+nu^(j+1))/2, aligned with reconstructed kappa=m/(h q). Every density row is normalized; momentum is reconstructed by the least-action formula. No additional density floor or smoothing is used. Separate panels show all discrete local density minima and linearly interpolated diffusivity sign transitions; the latter must not be interpreted as proof of continuous zero crossings. The candidate densities are strictly positive.

For each grid, all 104 sign transitions sampled at midpoint times 0.1<=t<=0.9 lie within one spatial cell of a discrete local density minimum. The largest distances in cell units are 0.515382, 0.509876 and 0.512811 for M=63,127,255. These quantify coincidence of candidate minima and sign transitions, not exact density zeros or a continuum jump. The question of a continuous crossing versus a jump remains open. The fixed-cell profiles j=15 reproduce the earlier saved diagnostics within 1e-14.

The two-page standalone PDF, main PNG, refinement PNG, reproducible plotting script, diagnostic arrays, source hashes and verification record are in outputs/geodesic_colormaps in the originating chat workspace. Both PDF pages were rendered and reviewed. The active report source and PDF were not edited for this request.


## Conditional proof of vanishing density and integrated colormaps (13 October 2026)

The user requested both a proof criterion for zero density at the diffusivity transition and insertion of the colormaps in the active report. Section 4.8 now distinguishes a continuous sign crossing from a limiting jump, gives illustrative local profiles for both, and derives q(a)+q(b)<=|w(a)-w(b)|/c_kappa when kappa(a)>=c_kappa>0 and kappa(b)<=-c_kappa. The new Lemma F.1 in Appendix F.4 states a uniform momentum Holder estimate, shrinking node separation, and local uniform density convergence as sufficient conditions for rho(x0)=0. The criterion does not require proving a jump first. The conclusion is rewritten around this conditional criterion.

For odd M, nonnegative unit-mass density rows and the paper’s Fourier conservation equation imply ||w_M prime||_L2<=1/(sqrt(3) h) for the trigonometric interpolation of m/h. Hence |w_M(a)-w_M(b)|<=sqrt(d_T(a,b))/(sqrt(3) h), uniformly in M at fixed h. The proof uses |Delta nu hat_k|<=2 and Parseval. For adjacent sign-separated nodes, q(a)+q(b)<=1/(c_kappa sqrt(3M) h). The bound degenerates as h tends to zero. A simultaneous refinement would need a stronger uniform estimate, or M h^2 tending to infinity, plus persistent sign separation and appropriate density convergence. The existing three fixed-N grids do not verify these conditions along an infinite sequence or prove vacuum for the continuous minimizing geodesic.

Figure 10 is the new three-panel map: midpoint density with logarithmic colors, signed diffusivity, and a separate plot of discrete density minima versus interpolated sign transitions, for the saved positive M255/N64 IPM candidate. Figure source is dr-ipm-evidence/figures/geodesic_colormaps.pdf. The all-time three-grid comparison reports 104 transitions per grid for 0.1<=t<=0.9, all within 0.52/M of a local minimum. Positive candidate minima are not exact zero entries. The previous finer DR profile figure is now Figure 11. The old detached action-refinement paragraph remains deleted. Original figures, tables and propositions are preserved; no new optimization run was made.

Working snapshots, exact changes, publication-figure script, and numerical checks of the finite-grid Fourier estimate are in work/vacuum_criterion_maps in the originating chat workspace. The actual maximum squared momentum-derivative norms are about 6.49 on the three saved grids, below the analytic bound 1365.33 for h=1/64; these calculations check the implementation convention, not the infinite-refinement assumptions.

The verified export has 67 pages. The main criterion is on page 32, the new maps (Figure 10) on page 33, and Lemma F.1 with its fixed-h Fourier estimate on pages 57–58. Installed pdflatex completed without warnings or box diagnostics. All changed page bodies were rendered and visually reviewed, with detailed checks of the new figure and mathematical argument. The native compiler returned unknown status.


## Continuous momentum at a diffusivity jump (14 October 2026)

The user approved explaining the vacuum mechanism through the product w=rho*kappa: if density tends to zero and diffusivity has finite one-sided limits, momentum tends to zero from both sides even when those limits differ. Section 4.8 now gives this explanation before the refinement criterion, with the explicit local example rho=|x-x0|, w=-(x-x0), and kappa=+1 on the left and -1 on the right. The quotient is undefined at x0 and has no continuous extension. These are illustrative local profiles, not a constructed minimizing geodesic. The continuous-crossing example remains to show that a density zero alone does not force a jump. Preserve this direct explanation in future edits.

The conditional refinement inequality, Lemma F.1, the numerical evidence, and every figure and table remain unchanged. No solver run was added. Working snapshots and build verification are in work/continuous_momentum_explanation in the originating chat workspace.

The explanation is on page 32 of the verified 67-page export. The native compilation check returned unknown status; installed pdflatex completed without warnings or box diagnostics. All changed page bodies were rendered and visually reviewed; the colormaps and the mathematical criterion remain in place.


## Removal of illustrative local profiles (15 October 2026)

The user explicitly requested deletion of the example block in Section 4.8, page 32. Removed the profiles rho=|x-x0|, w=-(x-x0), the piecewise diffusivity, the following explanation of its undefined value, and the continuous-crossing example rho=(x-x0)^2, w=-(x-x0)^3. Do not reintroduce these examples in later revisions. The preceding explanation through w=rho*kappa and finite one-sided diffusivity limits remains, followed directly by the criterion for vanishing density. This deletion supersedes the example-specific parts of the 14 October entry. No figure, table, numbered equation, lemma, or numerical result changed. Working snapshots and verification are in work/remove_local_profiles in the originating chat workspace.

The verified export remains 67 pages. Installed pdflatex completed without warnings or box diagnostics; the native check returned unknown status. All changed page bodies were rendered and visually reviewed.


## Operator norm and spectral radius for entropic DR (15 October 2026)

The user approved an English clarification in Section 2.4: the entropic step satisfies the stronger bound ||T||_2<1, which implies the spectral convergence condition rho(T)<1 because rho(T)<=||T||_2. Preserve the distinction between the Euclidean operator norm and the spectral radius. The proof in Appendix B.4 already establishes the norm bound in scaled coordinates; no mathematical result was changed. Working snapshots and verification are in work/entropic_norm_radius in the originating chat workspace.

The verified export remains 67 pages; only page 14 changes apart from review line numbers. Installed pdflatex completed without warnings or box diagnostics, and the changed page was rendered and reviewed. The native compilation check returned unknown status.


## Section 2 reorganized and shortened (15 October 2026)

The user approved reorganizing Section 2 after reviewing the proposed structure. The main section now has four parts: the DR iteration and its outputs; why DR can converge slowly; choosing beta and b; and what changes for an entropic step. It occupies pages 6-10, compared with pages 6-15 before this revision. The iteration is written once in scaled coordinates, with the physical outputs explicitly related by Q_beta inverse. The roles of beta and b precede the uniform and nonuniform examples. Keep the distinction between the exact uniform-path rate, the geometric explanation for nonuniform paths, and the empirical parameter choices.

The main text retains one compact two-panel angle illustration. The original six-panel illustration and the twelve geometric panels for varying b are in Appendix D.2, with their step-by-step explanations. The recorded b comparison is a separate figure in Section 4.4 beside the discussion of its table. The local proximal formula is in B.1, the entropic Hessian and differentiation in B.4, the projection eigenvalue in C, and the uniform mode-angle formulas and quantitative examples in D.1. Do not reintroduce the detailed diagram walkthroughs or duplicate the iteration in the main section.

All nine table blocks, six proposition statements, the vacuum lemma, and thirteen unrelated numerical figure blocks are byte-for-byte preserved. Every coordinate block in the original b illustration is retained, with its measured panel relocated. The original angle illustration is preserved in full in the appendix. The report now has seventeen figures because the compact main illustration and the separated measured panel have their own captions. All original labels are preserved; no solver run or numerical result was added. Earlier explicit deletions remain deleted.

The verified export has 65 pages. Installed pdflatex completed without warnings, unresolved references or box diagnostics. Every changed page body was rendered and reviewed, with detailed checks of the main section and relocated figures. The last appendix page is enlarged by one baseline to keep its final line on that page rather than create a one-line page before the bibliography; its text is unchanged. The native compiler again returned unknown status. Snapshots, the reconstruction script, the exact diff, preservation checks, build logs and visual-review images are in work/section2_restructure in the originating chat workspace.


## Direct correction of review comments (15 October 2026)

The user instructed: “make corrections unless I tell you not to.” Apply manuscript-review corrections directly, including annotations phrased as questions, unless the user requests discussion only or no edit. This supersedes the earlier explanation-only response to ambiguous review comments. The reusable rule is recorded in AGENTS.md.

The pending wording corrections now state that density-path uniqueness is not proved here, describe the replacement of negative nodal-density inputs by zero, and name q explicitly in the positive-output branch. Section 2.4 now identifies e as the entropy density and links to its definition in Section 1.3. The uniqueness remark does not claim nonuniqueness or a literature-wide open problem. No solver run or mathematical result was changed. Working snapshots and checks are in work/entropy_reminder in the originating chat workspace.


## Formula references and removal of redundant paraphrases (15 October 2026)

The user requested a complete sweep of vague sentences that restate existing mathematical formulas or concepts. The main text, figure captions, glossary, all nine appendices and implementation descriptions were reviewed. The revision makes 53 editorial changes: redundant descriptions are removed, needed mathematical statements use formulas, and later references name their exact equations. The reusable writing rule is saved in AGENTS.md.

Section 2.4 now states the local entropic update as (nu_i,v_i)=prox_phi(nu_hat_i,v_hat_i), with phi(nu,v)=b*a(nu,v)+omega*e(nu). The generic proximal and affine projection definitions, the sufficient constrained-Hessian condition, and the Fourier recovery formulas now have equation labels. The entropy reminder and its Section 1.3 reference remain. The entropic Hessian is explicitly the Hessian of phi. The glossary and implementation descriptions use these definitions rather than rephrasing them. The density/diffusivity discussion names a density minimum and a nearby momentum zero without claiming exact coincidence.

All 36 pre-existing numbered equations, all original mathematical displays, all 117 original labels, nine table blocks, six proposition statements, the vacuum lemma, and 23 TikZ coordinate blocks are retained. Four equation labels were added; one short local proximal formula is new. The 17 figures remain; only the wording of the diffusivity-profile caption was edited. The bibliography, numerical results and solver settings are unchanged. No new solver run was made. All earlier explicit deletions remain in force.

Two pagination adjustments keep the entropic contraction argument together and allow the finer-grid discussion to fill a previously sparse page. The verified export now has 64 pages; the new proximal formula is on page 9. Installed pdflatex completed without warnings, unresolved references or box diagnostics. Changed page bodies were rendered and reviewed, with further checks after pagination changes. The native compiler returned unknown status; the installed compiler produced the verified export. Snapshots, the exact diff, edit reasons, preservation checks, build logs and review images are in work/formula_prose_sweep in the originating chat workspace.


## Previous density and mass in interval validation (15 October 2026)

The annotation on “input” in Section 3.3 is resolved by naming the previous density nu_old, its quadrature mass, and the fixed data nu_old, tau and L of the discrete entropic problem. The unit-mass case now uses the explicit condition <nu_old,1>_M=1. The Appendix F.3 reference covers the case where rounding makes this mass differ from one. This is a terminology correction; no estimate or validation procedure changed. The 64-page export compiles cleanly with installed pdflatex; only page 12 changes and was rendered and reviewed. The native compiler returned unknown status. Working evidence is in work/input_mass_clarification.


## Name beta explicitly in the comparison (15 October 2026)

The annotation on “weights” in Section 4.3 refers to the momentum parameter beta in the DR norm. The heading, comparison paragraphs and Figure 3 caption now name beta explicitly and use “values of beta” instead of bare “weights”. The first sentence references the norm definition. Mathematical formulas, numerical data and plot coordinates are unchanged. The export was rebuilt and the changed pages were rendered and reviewed. Working evidence is in work/beta_comparison_wording.


## Nonnegative diffusivity experiment and Section 4.9 (15 October 2026)

The user requested a subsection at the end of Section 4 on a nonnegative diffusivity constraint, after adapting and running both DR and IPM on the diffuse endpoint pair. Section 4.9 is now on pages 28-30, with Table 7 and Figure 12. Appendix F.5, page 58, gives the modified dual and interval validation. The original 17 figures, 9 tables, 40 numbered equations, 6 propositions, vacuum lemma and all 23 TikZ blocks remain byte-for-byte preserved. The report now has 18 figures and 10 tables. Earlier explicit deletions remain deleted.

The closed constraint is m>=0, equivalent to kappa>=0 where q>0; finite action requires m=0 at q=0. On the periodic grid, every strictly positive density path has a feasible momentum: v0=C Delta nu, m_plus=v0-min(v0)*1. Conservation fixes momentum only up to a constant; the action increases on the nonnegative feasible half-line, so this is the least-action nonnegative choice. Positive endpoint interpolation proves feasibility. At least one momentum node per time cell is zero. Strict positivity at every momentum node excludes a minimizer, since a small positive constant can be subtracted while preserving conservation and lowering action.

DR uses prox_ba_plus(qhat,vhat)=prox_ba(qhat,max(vhat,0)); the affine projection is unchanged. IPM adds the linear cone inequalities v>=0; its existing code has the opposite momentum convention, so mu_code<=0 is imposed. Existing PUBLIC solver modules were reused without editing. Independent scalar minimization and conservation/midpoint checks validate the adaptations. The nonnegative dual replaces every squared L chi in the signed bound by the squared negative part.

At M=63, N=64, signed IPM solves in 21 iterations and nonnegative IPM in 28, with tolerances 1e-11. The selected signed DR uses beta=1e6, b=1, and stops at 12800 iterations with relative residual 9.4037055843e-12. Nonnegative DR uses beta=1e7, b=1, and stops at 105200 iterations with residual 9.8695610710e-11. The maximum over time of the discrete L1 density difference is 1.21808e-7 for signed and 2.28544e-7 for nonnegative momentum; the maximum nonnegative diffusivity difference is 2.65142e-8. Figure 12 compares IPM lines and DR circles at the sampled path times, with the arrays and normalization specified in its caption and text.

Independent 40-decimal interval evaluation with the exact Fourier symbol encloses the ratio E_plus/E in [17.393361947000685,17.393361953431356] at M=63,N=64 and [17.428536908353074,17.428536958433874] at M=127,N=128. These certify a larger minimum action for the fixed discrete periodic problem, not computational runtime or a continuum limit. Four selected IPM runs are interval validated. Twelve solver runs are archived in total (7 DR and 5 IPM); failed accuracy targets and the initial AlmostSolved IPM result are retained and are not used for the reported profiles. Timings are not controlled comparisons because some runs were concurrent.

Do not call this a solved real-line martingale transport problem. The same endpoint nodal laws on [0,1) fail convex order: the convex moment average((x-1/2)^2*nu) decreases from 0.03737322343227374 to 0.012814803754910072 at M=63. Circle endpoint densities do not prescribe laws of a real-valued lift. The spectral Laplacian is not a Markov generator (it has negative off-diagonal entries), so nodal m>=0 is not by itself a discrete martingale construction. The new reference is Huesmann and Trevisan, Bernoulli 25 (2019), 2729-2757, doi:10.3150/18-BEJ1069. The report states the distinction explicitly.

Reproducible drivers, raw solver outputs, candidate arrays, checks, interval records, figure and README are stored in numerical-rewrite/dr-ipm-evidence/nonnegative-diffusivity/. Working snapshots, source diff, build logs, preservation checks and review images are in work/nonnegative_diffusivity in the originating chat workspace. The verified export is 67 pages. Native compilation returned unknown status; installed pdflatex succeeded without warnings, unresolved references or box diagnostics. All changed page bodies were rendered and visually reviewed, including a final page-58 check after a path-formatting correction. No existing editor or PDF tab was replaced.


## Convex order at the periodic feasibility statement (15 October 2026)

The user questioned whether the endpoints in Section 4.9 must be in convex order. The feasibility sentence on page 28 now explicitly assumes two strictly positive unit-mass densities on the circle and explains that convex order of their representatives on [0,1) is not required: the problem specifies only densities modulo one, not the endpoint laws of a real-valued martingale. The detailed real-line/lift discussion remains on page 29. The constant-shift proof and all solver results are unchanged.

The verified export remains 67 pages. All figures, tables, numbered equations, propositions, the lemma and TikZ blocks are unchanged. Only page bodies 28 and 29 change; both were rendered and visually reviewed. Native compilation returned unknown status, and installed pdflatex completed without warnings or box diagnostics. No new solver run was made. Working snapshots and verification are in work/periodic_convex_order.


## Action trade-off near a diffusivity sign transition (15 October 2026)

At the user's request, Section 4.8 now includes “Action cost near a sign transition”, after the vanishing-density criterion. The paragraph uses a(rho,w)=w^2/(2rho)=rho*kappa^2/2, w=rho*kappa. For a prescribed nonzero integrable momentum w, minimizing over nonnegative unit-mass densities gives the lower bound (integral |w|)^2/2 by Cauchy--Schwarz. It is attained at rho=|w|/c_w, where c_w=integral |w|, and kappa=c_w*sgn(w) off the momentum zero set. Continuous momentum with an isolated sign-changing zero therefore gives a vanishing density and opposite constant one-sided diffusivity values in this fixed-momentum minimization. This is a precise action-allocation calculation, not a constructed minimizing geodesic. The full geodesic also couples density and momentum through conservation and the endpoint conditions; the paragraph does not claim a proof of a limiting optimal jump or determine the number of vacuum points. The user's deleted local examples remain absent.

All figure, table, numbered-equation, proposition, lemma and TikZ blocks and all labels are unchanged. No solver run or numerical quantity was changed. Independent wording changes about repeated IPM solves were retained. Working snapshots, the exact diff, preservation checks, clean installed-pdflatex build and rendered page reviews are in work/diffusivity_action_tradeoff in the originating chat workspace. Native compilation returned unknown status. The updated export has 68 pages; the new paragraph is on page 28.


## Retained IPM iteration counts and repeated solves (15 October 2026)

The annotation on the 49 attempted IPM solves is clarified in Section 5.4, page 34, the Figure 14 caption, and Appendix H.1, page 60. Each baseline trajectory has 48 accepted time steps. The five one-thread, non-validation timing repeats in PUBLIC/ipm_clarabel/results/jko_timing.json all record 49 solver calls for p=16 and p=4, with exactly one second look and no failed first acceptance; p=8 and p=2 have 48 calls. The iteration count sums only the solve whose density is retained at each step. Elapsed time includes all calls, including the unused solve at the repeated step. The second solve is triggered when a candidate passes the gap test but the solver status is not Solved; if both candidates pass, the implementation retains the one with the smaller interval upper bound on its gap. This rule was checked in jko_clarabel.py and the aggregation in jko_timing.py. The distinct jko_per_step_note.json record was not substituted for the timing data.

All table values, numerical results, plotted coordinates and solver settings are unchanged; no solver was rerun. The counting paragraph is kept together rather than split around a figure page. Concurrent edits to the action-cost discussion in Section 4.8 were preserved, including the fixed-momentum minimization and its qualifications. The final export uses the same combined source compiled cleanly in work/diffusivity_action_tradeoff/build-9.log, copied to work/ipm_iteration_counts/build-final.log. The verified PDF has 68 pages; all new or changed page bodies were rendered and visually reviewed. Working snapshots, source differences, source hashes and independent checks of the timing records are in work/ipm_iteration_counts.


## Tables and concise experimental conclusions throughout the report (15 October 2026)

The user requested a paper-wide revision: numerical comparisons should appear in tables with clear captions, and the text should give short conclusions rather than narrate lists of numbers or table rows. This lasting rule is now in AGENTS.md. The experimental sections and the numerical contraction-factor appendix were reviewed. The resulting revision makes 37 focused edits, adds 12 tables, and augments existing tables for late DR rates, diffusivity checks, validation and timing conventions. The report now has 22 tables and retains all 18 figures.

The new tables cover common-target geodesic times; same-grid path agreement and temporal refinement; finer-profile solver quality; signed versus nonnegative-momentum solver agreement; entropic contrast, independent DR checks and spatial-size costs; time-grid definitions and dip-time exponents; inner time refinement and rejected-run diagnostics; and all twelve numerical contraction-factor checks. Captions identify quantities, arrays, grids, sampling, stopping rules, timing inclusions, and validation scope where relevant. Numerical claims are taken from the previous manuscript or the stored records whose SHA-256 values are in the audit. No solver or validation run was added.

The new contrast table replaces the annotated paragraph. Its maximum interval gap bound is rounded upward to 5.32e-17, consistent with the stored 5.317674222106239e-17 bound. The grid-size table uses the solver-reported solve_time, excluding setup and matrix assembly; its largest-grid status is explicitly AlmostSolved. The unvalidated geometric extrapolation of the minimum to approximate limits 0.205 and 0.009 was removed. Conclusions retain only the observed refinement trend and its scope. Do not restore lengthy numerical comparisons in the text or the removed extrapolation.

All 42 numbered equations, every original mathematical display, all six proposition blocks, the vacuum lemma, all 23 TikZ coordinate blocks and every original label remain. The recently added action-allocation argument for rho proportional to |w| is preserved verbatim. Sixteen figure blocks and six pre-existing table blocks remain byte-for-byte unchanged; the other changes concern captions or table contents as recorded. Earlier explicit deletions remain in force. The running experimental text outside figures and tables is shorter by roughly one fifth, including its retained methods and definitions.

The final export has 70 pages and compiles with installed pdflatex without warnings, unresolved references or box diagnostics. Native compilation returned unknown status. All 41 new or changed page bodies were rendered at 1500px and visually reviewed; all other bodies match the prior verified export, allowing page moves and excluding review-line numbers and page footers. The final reference pass changes only the contents page, which was rendered and reviewed again. Working snapshots, exact diff, edit script, source hashes, build logs, preservation checks and review images are in work/experiment_tables in the originating chat workspace. The audit is also stored in numerical-rewrite/dr-ipm-evidence/experiment-tables/.


## Entropy reference in the minimum-density study (15 October 2026)

The Section 6 opening now states the precise point of the entropy reference: the inequality in Proposition 1.3 does not imply that the density minimum is nondecreasing. The repeated entropy reminder and conclusion after the definition of the relative minimum were removed. This also replaces the broader claim that entropy imposes no lower bound on each entry by the specific comparison relevant to this experiment. All figures, tables, mathematical displays, propositions and numerical data are unchanged. No solver runs were made. The PDF was rebuilt with installed pdflatex, and changed page bodies were rendered and visually reviewed. Working snapshots, source diff, build logs and checks are in work/entropy_minimum_point in the originating workspace.


## Value and shape of the initial minimum (15 October 2026)

The unclear phrase about separating the order of a zero from a positive floor in Section 6.3 was replaced. The text now gives the minimum delta/Z and the local expansion rho0(x)-rho0(1/2) ~ pi^(2r)|x-1/2|^(2r)/Z. It explains that r=1 is quadratic, r>1 is flatter, and a zero of order 2r occurs only at delta=0. This distinguishes strictly positive experimental data from the zero-density limiting profile. All existing numbered equations, figures, tables, propositions and numerical data are unchanged. The PDF was rebuilt and the changed page bodies were visually reviewed. Working evidence is in work/initial_minimum_shape in the originating workspace.


## Explicit action value at vacuum (15 October 2026)

In the fixed-momentum action calculation in Section 4.8, the phrase "with the closed action at rho=w=0" now reads "with a(0,0)=0 as in" the numbered definition of the perspective action. The mathematical convention and equality case are unchanged. The existing PDF was rebuilt and changed pages were visually checked. Working evidence: work/action_at_vacuum.


## Explicit assumption in the dip-time scaling (15 October 2026)

Section 6.3 now defines the rescaled recorded dip time T_dip=t_dip/ell_delta^4 and displays t_dip=delta^(2/r)T_dip. The predicted exponent 2/r is conditional on T_dip remaining bounded above and away from zero as delta decreases to zero at fixed r. The text explicitly says the change of variables does not establish that assumption. The caption of the exponent table uses the same precise condition instead of "of order one". Numerical values, existing numbered equations and solver results are unchanged. The PDF was rebuilt and changed pages were visually checked. Working evidence: work/dip_time_scaling.


## Missing initial-minimum survey restored (15 October 2026)

The paragraph in Section 6.3 referred to the saved jko_vacuum_survey runs, but their results table had not been included in the standalone report. Added tab:isolatedsurvey with all 36 M=128 IPM trajectories for the stated initial family: orders 2, 4, 8 and 16; delta=1e-2,1e-4,1e-6; and three time grids. The table gives the relative minimum on each grid and the finest-grid dip time. Its caption specifies the 236/565/1317 step counts through t=1e-3, first times and ratios, stored density normalization, rounded Fourier operator, solver tolerance, acceptance threshold and non-certified pointwise scope. All 36 summaries were checked against the saved minimum histories and profiles in the NPZ archive. No optimization was rerun.

The broad claim that every higher-order minimum decreases more deeply as delta decreases was corrected: it holds on these grids for orders 8 and 16, while the quartic delta=1e-6 decrease is recorded only on the finest time grid. Do not restore the blanket monotonicity claim. The existing exponent-table caption now identifies its least-squares log-log fit using the finest-grid dip times from the new table; the recomputed slopes round to the unchanged .99, .49 and .28 values. Appendix H source records now explicitly list jko_vacuum_survey.json and .npz. The saved historical companion-note claims about continuum positivity and all runs being rigorously certified were not adopted.

All existing figures, numbered equations, propositions, lemma and plotted data are preserved. One existing table caption is clarified; its numerical entries are unchanged. The PDF was rebuilt and changed pages visually checked. Working snapshots, source diff, data hashes, extraction and checks are in work/isolated_survey in the originating workspace; the data audit is also stored in dr-ipm-evidence/isolated-survey/.


## Name the missing certified error bound (15 October 2026)

The final sentence of Section 6.4 now states that these runs do not provide a certified bound on ||s(chi)-s(chi*)||_infinity, replacing "this type of enclosure for an optimal multiplier". The preceding density inequality is conditional on that bound. Its proof reference now points directly to Appendix E.4, Relative bound from dual exponents, using the new label app:dual-exponents, rather than the square-completion subsection. All mathematics and numerical values are unchanged. The existing PDF was rebuilt and changed page bodies visually checked. Working evidence: work/dual_error_bound_wording.


## Experimental sections and common geodesic colors (15 October 2026)

Section 4 is now "Geodesics: accuracy and diffusivity". A short opening states the solver, refinement, and diffusivity questions; the existing action-evaluation conventions now sit in Section 4.1. Old Sections 5 and 6 are merged as "Entropic evolution: accuracy and density minima", with a short opening and eight consecutive subsections. The former minimum-density subsections are now 5.5-5.8; conclusions become Section 6. All existing labels are retained.

Section 4 density and diffusivity profile colors now match the Section 4.9 reference: the plasma colormap sampled between 0.06 and 0.88, with path time normalized on [0,1]. The same time always has the same color. Refinement comparisons use solid, dashed and dash-dotted lines for the three grids; the transition detail also uses distinct node markers. The density and signed-diffusivity space-time maps retain their value scales. Numerical plot coordinates, tables, equations, solver outputs and conclusions are unchanged. The diffusivity figure generator and its saved TeX output have the same convention. No solver was rerun.

Installed pdflatex compiled the 71-page export without warnings or box diagnostics. All changed page bodies and all figures with color-only changes were visually reviewed. The native compiler returned unknown status. Working snapshots, palette, source diff, preservation checks, build logs and renderings are in work/experimental_sections in the originating workspace.


## Explicit implementation algorithms and Figure 12 diffusivity maps (15 October 2026)

At the user's request, Appendix I.3 onward now contains 15 numbered algorithms and subroutines rather than prose summaries. They specify the DR simplex projection and positive mixture; direct and stabilized least-action momentum evaluation; fixed 18-iteration geodesic scalar prox; Fourier/sine affine projection; geodesic DR loop, final-array selection, stopping and dual seed; geodesic conic assembly and candidate search; JKO outer-loop failure handling; bracketed log-density proximal solve; entropic DR's final extra proximal evaluation; its floored dual seed and L-BFGS check; scaled conic assembly; the seven ordered IPM fallback variants and exact second-look decisions; rounded-mass interval validation; and the separate nonnegative-diffusivity driver. Solver settings, numerical cutoffs, mixing grids, sign conversions, raw versus evaluation arrays, and failed-candidate behavior are explicit. The code's certified flag is distinguished from an interval certificate. Clarabel supplies the native interior-point solver; these are the complete application-level procedures and settings, not a claim to reimplement its internals.

The appendix was checked against paper_notebook_tools.py, the DR kernels, geodesic_clarabel.py, jko_clarabel.py, and the nonnegative experiment/validation scripts. The current Clarabel 0.11.1 native settings were read directly. Small algebraic checks verified the stated geodesic constraints/projection, entropic L and inverse-operator forms, variable/row/objective scaling, and cone blocks against assembled code operators; all discrepancies were below 1e-12. These checks made no solver calls. Source hashes and checks are in work/implementation_algorithms in the originating workspace.

Figure 12 retains nine time-colored density profiles and independent DR markers in the upper row. The lower row now shows the full 64 by 63 IPM diffusivity arrays as space-time maps, with no smoothing. The signed map uses RdBu_r on [-0.06,0.06], with interpolated zero contours; the nonnegative map uses the positive half of the same palette on [0,0.5]. Separate labeled linear scales make the different diffusivity magnitudes explicit. The time scale for the density curves stays separate. All underlying solver comparisons and interval cost bounds are unchanged. The figure generator and comparison metadata were updated; no optimization was rerun.

The existing PDF has 77 pages, 18 figures, 24 numbered tables and 15 algorithms. All 42 numbered equations, six propositions, the vacuum lemma, all existing labels and all 591 embedded plot-coordinate blocks are preserved. Installed pdflatex completed without warnings, unresolved references or box diagnostics. All changed pages were rendered and visually reviewed, including the revised Figure 12 and algorithm pages. The built-in compiler returned unknown status. Source snapshots, final diff, palette metadata, source hashes, code-equivalence checks and renderings are in work/implementation_algorithms.


## Restored literature references and Overleaf bibliography (15 October 2026)

The standalone DR/IPM report now has 20 cited references instead of six. The introduction attributes the diffusive framework to the two distinct papers by Matthes--Rott--Schlichting (Nonlinearity 2025) and Matthes--Rott--Savaré--Schlichting (Numerische Mathematik 2025). It also cites Benamou--Brenier and the JKO/metric-gradient-flow foundations. Relevant passages cite Papadakis--Peyré--Oudet; both Natale--Todeschi discretization papers; Cancès--Gallouët--Todeschi; Gallouët--Natale--Todeschi; Facca--Todeschi--Natale--Benzi; Combettes--Müller; Giselsson--Boyd; the original DLSS paper; and Gianazza--Savaré--Toscani. Existing Lions--Mercier, Bauschke--Combettes, Liang--Fadili--Peyré, Clarabel and Huesmann--Trevisan references are retained. Entries are ordered by first citation. The manuscript remains self-contained with an embedded bibliography; no BibTeX pass is needed.

The added context distinguishes Wasserstein methods from the present diffusive problems and does not apply global strongly-convex DR rate bounds to the flat geodesic action. Every mathematical display, table, plot, algorithm and existing label is preserved. Author lists and publication metadata were checked against publishers, author publication pages and original preprints. The Overleaf export retains the two separate large plot files, relative figure paths and modern-lineno compatibility. Working snapshots and checks: work/bibliography_restoration in the originating Codex workspace.


## 26 October 2026 - Writing rules and signed diffusive terminology

The user asked to apply their writing rules to the numerical DR/IPM paper and
confirmed the reference file. Its exact path is `/home/benamou/writing-rules.md`
(not `writing-ruls.md`). This supplements the existing AGENTS.md preferences.
The user then requested "signed diffusive" in the title and throughout relevant
model descriptions because the coefficient may have either sign.

The canonical `.tex` and `.pdf` in this directory now contain that revision.
The title is **Douglas-Rachford and interior-point methods for signed diffusive
geodesics and entropic evolution**. Use "signed diffusive" for this unrestricted
model. Keep "nonnegative diffusivity" for Section 4.9. Exact published titles,
recorded filenames, and the meanings of forward and backward diffusion are
unchanged. Section 4 is "Signed diffusive geodesics: accuracy and profiles".

The writing revision removes repeated verbal formulas, uses precise references,
defines the main symbols in a short table, moves remaining proofs to appendices,
and describes notebook interfaces without a click-by-click guide. Existing dual
comparison data are now in a table. The four-column DR parameter illustration is
split into two figures with two plots per row; every plotted coordinate remains.
The heading "Illustration on a uniform geodesic" from the portable source is
also retained in the canonical manuscript. No numerical experiments were rerun.

Verification preserves all 42 numbered equations, 6 propositions, the lemma,
15 algorithm procedures, 27 original tabular blocks, all 591 coordinate blocks,
all original labels, and the full bibliography. The final local latexmk build
has 78 pages and no warnings, undefined references, or box diagnostics. All pages
were visually checked, with detailed inspection of the title, added tables,
enlarged figures, and moved proof material. The native editor stays open, but
its compiler returned unknown status; the exported PDF uses the verified local
compiler and portable dependencies.

Audit and before snapshots:
`/home/benamou/Documents/Codex/2026-10-05/dp-x20/work/writing_rules_20261026/`.
The complete updated Overleaf bundle is
`/home/benamou/Documents/Codex/2026-10-05/dp-x20/output/overleaf/numerical-part-overleaf.zip`.
Overleaf was NOT updated: project 6a68c6cafacffc1bad816abb returned an access-
restricted page in the current browser session. Before a future upload, restore
authorized access and check the latest remote source for edits to preserve.

Follow-up annotation, 26 October 2026: the introduction now says "A conic interior-point method (IPM) also solves both discrete problems on moderate grids." Only "also" was added. Source, local 78-page PDF, and portable bundle are refreshed; compilation is clean and page 1 was checked. Overleaf remains unchanged. Audit: `work/also_solves_20261026/` in the originating workspace.

Follow-up annotation, 26 October 2026: use short descriptive headings instead of question-style titles beginning with Why, What, How, or similar words; prefer direct statements to rhetorical question lead-ins. The rule and its source are saved under Headings and navigation in `/home/benamou/writing-rules.md`. All 97 manuscript headings and the prose occurrences were scanned. Section 2.2 is now "Slow DR convergence"; Section 2.4 is "DR convergence for entropic steps". These are the only two manuscript edits. Necessary conditional and relative clauses in mathematical prose are retained. The 78-page local PDF compiles without warnings or box diagnostics; pages 2, 8, and 9 were checked. The portable bundle is current; Overleaf remains unchanged. Audit: `work/descriptive_headings_20261026/` in the originating workspace.


### 26 October 2026 — full pass on numerical prose and supplementary remarks

The user explicitly requested systematic application of the two rules in `/home/benamou/writing-rules.md`: few simulation results in prose, and supplementary discussion as named remarks. The entire main text and appendices were reviewed. The pass adds four compact tables for endpoint convex moments, baseline entropic validation, finer-trajectory diagnostics, and operator-rounding checks. Numerical sweep/grid/time lists already documented by figures or tables were removed from the prose, and conclusions were shortened without changing their scope. Thirteen supplementary passages are now named remarks; necessary method explanations, assumptions, qualifications and implementation fallbacks remain with the claims and procedures they support. A short remark was kept together across a figure-page break.

Automated preservation checks verify all 42 numbered equations, 161 unnumbered displays, six propositions, one lemma, 29 original tabular blocks, 26 TikZ pictures (591 coordinate blocks), 20 bibliography entries, and all 15 complete algorithm/subroutine bodies unchanged. Recorded values moved to tables were extracted from the previous source. No new numerical experiment was run. This is an editorial pass on those two rules, not a new mathematical proof audit.

The local PDF has 79 pages and compiles with pdfLaTeX/latexmk without warnings, undefined references, or overfull/underfull boxes. The new tables and remarks were checked visually, including the final pagination adjustment. The portable seven-file Overleaf bundle was rebuilt and checked; it has not been uploaded because the existing project is restricted in the available browser session. Evidence, source/PDF backups, the full change record, preservation checks and visual checks are in `/home/benamou/Documents/Codex/2026-10-05/dp-x20/work/numerical_prose_remarks_20261026`.

The built-in LaTeX compiler returned unknown status after the final source update. Compilation is verified by the separate clean local pdfLaTeX build. The source-editor open request was queued by the app.

Follow-up annotation, 26 October 2026: the zero-weight compatibility paragraph in Section 4.7 now states explicitly that each feasible cell momentum has the form `m^j = v_0 + c 1`, with `c` real. Only this sentence changed. The integrated-momentum convention agrees with the geodesic conservation equation; no factor of h is needed. The local 79-page PDF compiles cleanly and the edited page was checked visually. The portable bundle is refreshed; Overleaf remains unchanged. The native compiler returned unknown status. Audit: `work/explicit_momentum_20261026/` in the originating workspace.

Follow-up annotation, 26 October 2026: changed `nonmonotone` to `non-monotone` in Section 5.5. This is the only manuscript change. The local 79-page PDF compiles cleanly and page 36 was checked. The portable bundle is refreshed; Overleaf remains unchanged. Native compilation returned unknown status; local pdfLaTeX verified the build. Audit: `work/non_monotone_20261026/` in the originating workspace.

### 26 October 2026 — complete internal cross-reference audit

The user flagged Table 22 referring to (26) instead of (27) and requested all references checked. Its caption now explicitly cites (27) for the relative-minimum definition and (26) separately for the initial-data family. Two other references were corrected: Section 5.1 now points the time-refinement comparison to the results in Table 22, not the grid settings in Table 21; Appendix I.3 now points the Fourier normalization to Section 1.1, where it is defined, instead of Appendix C. Added `sec:grid-notation` for this reference.

Reviewed the 367 original internal-reference occurrences against their targets across the complete main text, captions, proofs and algorithms; the revised source contains 368 occurrences. There are no undefined references or duplicate labels. All three manually numbered algorithm-step references are correct. The 23 citation occurrences resolve to the 20 bibliography entries; external publication contents were not re-audited. Verified the compiled PDF destinations and pages for all 181 source labels, seven automatic plot legends and all 20 bibliography links. All formulas, theorem statements, table cells, plot source, bibliography and all 15 algorithm bodies are unchanged.

The local 79-page PDF compiles without warnings or box diagnostics; revised pages 32, 37 and 68 were checked visually. The native compiler returned unknown status, so compilation is verified with local pdfLaTeX. The portable bundle is refreshed; Overleaf remains unchanged because access is restricted. Audit catalogue, backups, change record and verification are in `work/reference_audit_20261026/` in the originating workspace.

Follow-up annotation, 26 October 2026: replaced the unexplained time-scale sentence in Section 5.6 by the DLSS equation after rescaling. Both sides carry the factor a_0 ell_delta^{-4}; cancellation of the density amplitude and the equality ell_delta^4 = delta^{2/r} are explicit. The separate assumption needed for the dip-time exponent is retained. Only this scaling paragraph changed; all numbered equations, tables, plots and labels are unchanged. The local 79-page PDF compiles without errors, warnings or box diagnostics; pages 38 and 39 were checked visually. The portable bundle is refreshed; Overleaf remains unchanged. Native compilation returned unknown status; local pdfLaTeX verified the build. Audit: work/dlss_time_scale_20261026/ in the originating workspace.

Follow-up annotation, 26 October 2026: clarified the DR conclusions. Figure 3 supports the intermediate-weight observation; Table 5 supports endpoint dependence of the tested weight attaining its common action-gap threshold in the fewest recorded iterations. Removed the broader target-accuracy dependence claim here and in Section 4.3 because this table uses one threshold. Replaced "slow frequency modes" with the small-angle mechanism in equation (11), explicitly restricted to the uniform geodesic at b=1. Spatially varying Hessians couple Fourier modes for nonuniform paths, so that explicit formula does not apply. The parameter discussion is now a separate paragraph from path validation. All equations, tables, plots and labels are unchanged. The 79-page local PDF compiles without errors, warnings or box diagnostics; pages 17, 41 and 42 were checked visually. The portable bundle is refreshed; Overleaf remains unchanged. Native compilation returned unknown status; local pdfLaTeX verified the build. Audit: work/dr_conclusions_20261026/ in the originating workspace.


### 26 October 2026 — relation of facts to the larger argument

The user requested a lasting writing rule against theoretical or numerical facts whose relation to the larger context is unclear. The rule is saved in `/home/benamou/writing-rules.md` and personal `/home/benamou/.codex/AGENTS.md`: explain the question, method choice, analysis, or interpretation supported by a fact when that connection is missing; a reference alone is insufficient. Remove facts with no useful role, retain useful secondary context in a motivated remark, and do not invent causal explanations or repeat formulas merely to add a connection.

Reviewed the complete main text and appendices and made 27 targeted prose revisions. The changes connect the uniform-path calculation to metric/grid effects, objective and density bounds to their validation roles, zero-weight conditions to stationarity and feasibility, refinement and solver comparisons to path sensitivity and vacuum evidence, cost tests to solver choice, and rescaling/relative estimates to unresolved minimum-density questions. The projection and Hessian appendices now state their role in the algorithms and local convergence analysis. Two layout adjustments keep introductory text together.

Preservation checks confirm all 42 numbered equations, 162 unnumbered displays, 33 tabular blocks, 26 TikZ pictures, six propositions, the lemma, all 15 procedure bodies, all labels, and the bibliography unchanged. The canonical and portable sources differ from their backups only by the recorded prose and layout replacements. No simulations were run, and this is not a new proof audit.

The final local PDF remains 79 pages and compiles without errors, warnings, undefined references, or box diagnostics. Revised pages were visually checked, including final pagination. Native compilation returned unknown status; the separate local pdfLaTeX/latexmk build verifies compilation. Canonical PDF and the seven-file portable bundle are current. Overleaf remains unchanged because access is restricted in the available browser session. Backups, changes, preservation checks, renderings, and final hashes are in `/home/benamou/Documents/Codex/2026-10-05/dp-x20/work/context_rule_20261026/`.


### 26 October 2026 — mock Numerische Mathematik review

The user requested a review process and explicitly confirmed that it should be a mock review. The five-page first-round report is `/home/benamou/Documents/Codex/2026-10-05/dp-x20/output/pdf/numerische_mathematik_mock_review.pdf`. Its recommendation is substantial revision before submission: clarify the central new contribution, control implemented proximal errors, strengthen the nonuniform spectral diagnostics, separate numerical effects in vacuum/minimum studies, compare entropic cost at common attained accuracy, and make the computational evidence portable. The report recognizes the existing caveats and does not treat them as new mathematical errors. These are review recommendations, not accepted manuscript revisions.

Independent dense small-grid checks reproduce the uniform-path spectral-radius formula over 18 grid/parameter cases; a separate feasible entropic example checks the square-completion identity. Errors are at floating-point roundoff. This is not a complete proof audit, an exhaustive novelty search, or a rerun of the reported experiments. Official journal scope and submission instructions and the cited LFP/Matthes et al. results were consulted. No manuscript or PDF changes, journal messages, or submission were made. Report source, selected-source transcript, checks, renderings, and verification are in `work/mock_review_20261026/` in the originating workspace.


### 26 October 2026 — revision after the mock review

The user authorized the revision. The canonical numerical_part_dr_ipm.tex now
has a focused contribution statement, a 165-word abstract, keywords and proposed
MSC codes. A new proposition proves first-order time consistency of the entropic
step for a fixed Fourier operator and positive old density by the implicit
function theorem. It supplies no uniform bound under joint refinement. Another
proposition bounds proximal pair error by the scalar first-order residual and
proves convergence with summable inner errors and exact affine projection.
Fixed binary64 tolerances are explicitly distinguished from that condition and
from the exact local LFP rate theorem.

PUBLIC/notebook/checked_prox.py now supplies bracketed residual-checked action
and entropy proximal solves, explicit zero branches and explicit failure on
cap/nonfinite/underflow. The DR notebook kernels use it and expose diagnostics.
Historical routines remain callable as _perspective_prox_legacy and prox_legacy;
archived figures/timings are not relabelled as checked results. Historical beta
and nonnegative-diffusivity reproduction drivers explicitly select those routines.

New evidence: 144 high-precision scalar comparisons and deliberate failure tests;
three paired geodesic runs at M63/N64/3000 iterations (unchanged zero sets, density
differences below 2e-12); four small-grid analytic spectra with fixed-space kernel
checks, finite-difference and fitting-window sensitivity; three entropic inputs
with three DR parameter values each and common interval gap target 1e-9. The
accepted IPM candidates and both rejected attempts are retained. IPM has smaller
total time on these three inputs; this is not a general speed result. All new
runs use one thread on logical CPU 0. Timings are single executions and include
explicit iteration versus total costs and a separate parameter-scan cost.

The transition table now reports both adjacent densities and diffusivities plus
the momentum-rate difference from existing arrays. The main contribution no
longer rests on continuum vacuum. The rescaled minimum table no longer suggests
a positive limiting constant: domain and discretization effects are not separated
by the existing data. No joint-refinement vacuum proof or controlled increasing-
domain minimum study was performed. The requested fixed-momentum mechanism and
all detailed implementation procedures remain, with their precise scope.

The versioned local reproduction archive is output/reproduction/signed-diffusive-
revision-20261026.zip in the originating Codex workspace. It contains code, raw
new candidates/multipliers, historical evidence, manifests, pinned dependencies,
validation commands and revision-response.txt. The fast validator passed after
relocation in a fresh Python 3.12 environment: 14 entropic candidates (including
rejections), three geodesic comparisons, four spectra and one baseline geodesic
interval evaluation. Historical comparison and eleven-case cached validation
commands also work from the relocated package. This is not a fresh rerun of all
historical experiments, nor a public archival deposit. Author metadata and
submission declarations are still to be supplied by the authors.

The verified local PDF has 85 pages, with no errors, warnings, undefined
references or overfull/underfull boxes. Critical revised pages were rendered and
checked. All previous numbered equations, plot blocks, bibliography entries and
labels remain; all 15 procedures remain, with the two proximal procedures revised
and legacy details retained as remarks. The native compiler still returns unknown
status. The local portable Overleaf bundle is current; the remote project remains
unchanged because access is restricted. Audit, backups, proof checks and build
records: work/revision_20261026 in the originating workspace.


### 26 October 2026 — authors and AI-assistance declaration

At the user's request, the active numerical rewrite now names Aymeric Baradat,
Jean-David Benamou and François-Xavier Vialard, in that order. The title-page
affiliations were checked against institutional sources: Baradat at Institut
Camille Jordan (Univ Lyon, CNRS, Université Claude Bernard Lyon 1); Benamou at
Inria Paris and CEREMADE (Université Paris Dauphine–PSL, CNRS); Vialard at LIGM,
Université Gustave Eiffel. Source URLs are recorded in
work/authors_ai_20261026/sources.json in the originating workspace.

A declaration before the appendices discloses OpenAI Codex assistance with
writing, mathematical arguments, numerical code, computational checks, tables
and figures from saved data. It retains author responsibility without claiming
that all outputs have already undergone independent human verification.
Corresponding-author designation and other submission declarations were not
invented. This is a metadata and disclosure edit; no mathematics, numerical
code, data, tables or plots were changed. The same additions were made to the
local portable Overleaf source. Remote Overleaf access remains restricted.
Build and archive verification records are in work/authors_ai_20261026.


### 26 October 2026 — disclosure placement, pseudocode tables and Overleaf access

The user requested the AI declaration immediately after the abstract. It is now
on page 1, before keywords, with unchanged wording and no duplicate declaration.
All 15 implementation procedures are now multipage pseudocode tables with input
and output rows, numbered steps, and repeated continuation headings. DR loops
and the entropic IPM fallback have explicit control flow; the latter was checked
against PUBLIC/ipm_clarabel/jko_clarabel.py, solve_step_robust. Arithmetic, solver
settings, historical kernels, safeguards and candidate modifications are retained.
The table, equation and algorithm reference numbers are unchanged. No solver code
or numerical data were changed. The rule was saved in ~/writing-rules.md and
~/.codex/AGENTS.md, and the user supplied matching updated personal instructions.

Local PDF: 87 pages, no compilation errors, warnings, undefined references or
overfull/underfull boxes. The first page and every algorithm page were visually
checked. The built-in compiler still returned unknown status; local latexmk
verified the build. Audit and backup: work/pseudocode_tables_20261026.

The user signed into Overleaf in the Codex browser, restoring access to project
6a68c6cafacffc1bad816abb. The old online project was backed up as
work/pseudocode_tables_20261026/overleaf-before-update.zip. Only the three changed
files in numerical part (source, PDF and README) were uploaded; the four figure
dependencies are byte-identical. Overleaf compiled successfully with zero errors
and warnings (85 pages online; 87 in the local build). Downloaded-source
verification confirms that all seven numerical-part files match the portable
local files and that every other project file is unchanged. The page-count
difference reflects different build environments; the sources match. Verification
is recorded in work/pseudocode_tables_20261026/online-verification.json.


### 26 October 2026 — merged numerical, convergence and time-refinement manuscript

At the user's request, created `numerical-rewrite/merged.tex` locally with title
“Metric applications of signed diffusive transport distance: geodesics and
entropic evolution”. Authors and affiliations are unchanged. The AI declaration
remains directly after the abstract. Part A retains the current numerical report;
B1 gives geodesic time convergence, B2 the conditional modified JKO limit; Part C
contains new time-refinement experiments. Detailed imported proofs are Appendices
J and K. The front matter, contents, bibliography, cross-references and notation
were integrated under ~/writing-rules.md. Main sections use A1–A6, B1–B2, C1–C4.

The proof sources are the current Overleaf exports in merged-evidence/sources/,
not the older local parent copies. The scalar and tensor actions both include
a factor 1/2; frozen-cost definitions and proof factors were adjusted consistently.
Continuous operators and measure nodes are distinguished from grid operators
and vectors. Geodesic convergence requires no density floor. The JKO theorem
retains its assumed floor uniform in the time step, gives subsequential L1 and
uniform weak convergence, and does not establish a joint space–time result.

New evidence: 25 local Clarabel trajectories and 2480 interval-checked steps,
smooth cosine and peaked p=16, epsilon=1e-3 initial profiles, five equal-step
time meshes and spatial grids up to M=128. Each step passed a 133-bit interval
upper gap <=1e-14. Radau references for the identical Fourier-grid ODE use
two tolerance levels. Saved candidates, multipliers, attempts, interval bounds,
reference arrays, versions, scripts and hashes are in merged-evidence/. The
smooth test shows approximately first-order time refinement. The peaked
final-time order approaches one, while maximum sampled path error decreases
more slowly over these meshes. Sampled minima approach the fixed-grid ODE
minima; no uniform continuum positivity conclusion follows.

The final local PDF has 112 pages, with zero compilation errors, warnings,
undefined references and overfull/underfull boxes. Critical front matter, new
results, and all imported proof pages were visually checked. The native compiler
returned unknown status; the delivered PDF was built and checked with local
latexmk/pdfLaTeX. A self-contained compilation bundle, including the four
external figures and the new evidence, is `numerical-rewrite/merged-bundle.zip`.
Historical Part A evidence remains in the existing reproduction package.
The new document was opened in the built-in source editor. This is a local
creation; the earlier Overleaf numerical source was not replaced by merged.tex.


### 26 October 2026 — separate geodesic and modified JKO time-refinement studies

The user identified that the first merged manuscript had new numerical time
refinement only for modified JKO. Added the missing geodesic study in merged.tex.
Part C now has C1 Geodesic time convergence and C2 Modified JKO time convergence,
with separate protocols, pseudocode tables, action/path definitions, result tables,
plots and conclusions. Abstract, introduction, contents and the Part A refinement
cross-reference now identify both studies. The existing JKO data are unchanged.

C1 contains 24 new primary conic solves: peaked and diffuse endpoint pairs,
M=63,127, N=16,32,64,128,256,512. Four independent finest-mesh solves tighten the
conic tolerance from 1e-12 to 1e-13. All 28 returned Solved and passed 40-decimal
interval action validation; no fallback was needed. The exact Fourier operator
and exact unit-mean normalization of stored endpoints define the interval-checked
problems. The conic assembly and candidate selection use the unchanged PUBLIC
geodesic backend, with explicit NumPy endpoint samples and a binary64 symbol
helper in the driver to avoid historical Torch imports. All clipping, mixtures,
normalizations, slacks, multipliers, solver settings and possible fallback branches
are retained in the evidence and described in the algorithm.

The minimum-action changes are positive even after accounting for both interval
action brackets. Successive action differences show approximately second-order
decay on the finer meshes. Common-node L1 path differences decrease in all four
series, but their measured orders vary. Peaked paths change more than diffuse
paths at the same M,N. At M=127, the largest peaked-path differences occur at the
first or last interior coarse time node. Candidate modifications and the finest
tolerance-repeat differences are smaller than the last time-refinement difference.
These are fixed-space numerical observations, not a joint convergence proof or
certificates for density paths, diffusivity, or vacuum.

New records: merged-evidence/run_geodesic_refinement.py, make_geodesic_figures.py,
kernels/geodesic_clarabel.py, kernels/geodesic_interval.py, geodesic-results/ and
figures/geodesic_time_convergence.pdf, geodesic_time_profiles.pdf. The same local
merged.tex and merged.pdf are updated; the source/evidence bundle and manifests
are regenerated. Audit and backups are in work/merged_geodesics_20261026 in the
originating Codex workspace. The original numerical report and Overleaf project
are unchanged by this local revision.

Final export: 116 pages, with zero errors, warnings, undefined references,
overfull or underfull boxes. New and affected pages were rendered and reviewed.
C1 starts on page 51 and C2 on page 55. The native compiler returned unknown;
the final PDF was built and verified with local latexmk/pdfLaTeX.


### 26 October 2026 — Radau reference clarification

At the user's page-55 annotation, defined Radau IIA as the fifth-order implicit
Runge--Kutta method used for the fixed-grid ODE comparison trajectory. The text
now explains the independent reference role and the two-tolerance sensitivity
check, with a citation to the official SciPy 1.15.3 documentation. Table 34 and
Algorithm C2.1 use consistent method names. No numerical records or solver code
changed. Updated merged.tex, the 116-page PDF, evidence manifests and local bundle.
The local LaTeX build has no errors, warnings, undefined references or box
warnings; pages 55--59 and 116 were visually checked. The native compiler status
was unknown. Audit and backups: work/radau_clarification_20261026.


### 26 October 2026 — connected abstract and sentence-flow rule

Revised only the abstract of merged.tex to connect the transport model and
solvers, the continuous-space time limits, and the numerical refinement studies.
The conditional JKO positivity assumption and separate spatial scope remain
explicit. Added the user's requirement that adjacent short sentences form a
connected argument to ~/writing-rules.md and ~/.codex/AGENTS.md. The AI declaration
remains after the abstract on page 1. The PDF remains 116 pages; only page 1
changed. The local build has no errors, warnings, undefined references, or box
warnings, and pages 1--2 were visually reviewed. The native compiler returned
unknown. Numerical evidence is unchanged; the local PDF, bundle and manifests
are current. Audit and backups: work/abstract_flow_20261026.


### 26 October 2026 — merged manuscript synchronized to Overleaf

At the user's request, uploaded the current merged manuscript to project
6a68c6cafacffc1bad816abb as numerical part/merged.tex and set it as the main
document. Added the local merged.pdf, README-merged.txt, and four new convergence
figure PDFs. The four existing figure dependencies are unchanged. All original
project files, including Main.tex and the standalone numerical report, remain
byte-identical to the downloaded pre-update backup.

The portable source differs from canonical merged.tex only by compatible lineno
loading, relative figure paths, and two large plot blocks moved to existing
figure-source files with an end-of-line comment. All 11 portable compilation
files match a fresh Overleaf source export. The revised abstract, Radau
clarification, and separate geodesic/JKO studies appear in the compiled online
PDF. Overleaf reports zero errors and warnings; its TeX Live 2026 build has
114 pages versus 116 locally. The canonical local PDF remains unchanged.

Portable bundle: output/overleaf-merged/merged-overleaf.zip in the originating
workspace. Preparation script, before/after project backups, downloaded online
PDF, source hashes, verification and screenshots: work/overleaf_merged_20261026.


### 26 October 2026 — conclusion on joint space–time convergence

Added an unnumbered concluding section, included in the contents, after Part C
and before the appendices. It identifies the missing convergence theorem for
the fully discrete Fourier-grid problems under simultaneous spatial and temporal
refinement. The four difficulties are positive spatial reconstruction and
conservation, geodesic action convergence and recovery near vacuum, modified JKO
compactness and a lower density bound uniform in both meshes, and uniform control
of mesh and optimization errors. It distinguishes this missing weak convergence
theorem from the stronger pointwise estimates needed for density minima and
one-sided diffusivity limits. No numerical evidence or solver code changed.

The canonical PDF now has 117 pages, with the conclusion on page 60 and the
appendices starting on page 61. Local latexmk/pdfLaTeX reports no errors,
warnings, undefined references or box warnings. Pages 3–5 and 59–61 were
rendered and checked. The native compiler returned unknown. Source, PDF,
evidence manifests and merged-bundle.zip are current.

Updated numerical part/merged.tex, merged.pdf and README-merged.txt on Overleaf.
A fresh source export matches all 11 portable files; every other project file
is unchanged. Overleaf reports zero errors and warnings. Its compiled PDF has
115 pages, with the conclusion on page 60; the different total pagination
reflects the existing local/online TeX difference. The online conclusion was
rendered and reviewed, and the browser preview is open at that page.
Backups, source comparisons, build logs, verification and screenshots are in
work/spacetime_conclusion_20261026 in the originating Codex workspace.


### 26 October 2026 — equal-mass identity in the Pinsker proof

At the user's annotation, expanded Appendix E.3 in merged.tex to show that
P and Q having equal total mass implies that their excess on A={i:P_i>Q_i}
equals their deficit on its complement. The proof now displays both sums before
splitting the absolute-value sum, and explicitly shows the quadrature factor
Delta x in the grid L1 norm. The range is stated as 0<q<p<=1. This clarifies the
factor 1/2; it does not change the inequality or any numerical results.

The local PDF remains 117 pages; the clarified proof is on page 81. Its build has
no errors, warnings, undefined references or box warnings. Pages 80–82 were
rendered and reviewed. The native compiler returned unknown. Canonical source,
PDF, evidence manifests and both local/portable bundles are current.

Overleaf numerical part/merged.tex and merged.pdf were updated. A fresh project
source export matches all 11 portable files, with every other project file
unchanged. The verified online build has 115 pages, zero errors and warnings,
and the revised proof on page 81. The downloaded online proof page was rendered
and reviewed. Audit: work/pinsker_mass_20261026 in the originating workspace.


### 28 October 2026 — notebooks cleaned; movies of density, log density and diffusivity

At the user's request, reviewed and cleaned `OT-GEODESIC.ipynb`, `OT-JKO.ipynb` and
`paper_notebook_tools.py` in `antidiffusive-optimal-transport/PUBLIC/notebook/` (linked from
`numerical-rewrite/notebooks/`), with `notebook/README.md`. The previous files are kept in the
Claude session scratchpad (`notebooks/backup-before/`).

New: movies with three panels per frame (density, log10 density, signed diffusivity), written by
`paper_notebook_tools.write_movie` (mp4 through ffmpeg, else gif) to `movies/` next to the
notebook; the panel view *Movie frame* shows one frame. Geodesic frame j is slab j at
t=(j+1/2)/N, with q^j and kappa^j=m^j/(h q^j) of the evaluation path (`feasible_nu` for a new DR
solve, else the stored path). JKO frame k shows nu^k and kappa^k=m^k/(tau_k nu^k); frame 0 has no
kappa. kappa is not drawn where the frame density is below 1e-10: on the saved DR geodesics,
0.08-0.35% of the nodes, where kappa depends on the 1e-12 mixture. The kappa axis is
+-1.05 max|kappa| over all frames by default; P98 (the rule of the paper's maps) and per-frame
axes are options. An independent recomputation of kappa agrees to 5e-8 (geodesics) and 7e-6
(JKO, from the legacy float32 frequencies of the solvers) in relative terms.

Fixes: exact zeros are omitted on logarithmic profiles; the minimum panels use logarithmic axes;
a JKO chain keeps its completed steps after an exception or an interrupt, and an interrupted DR
geodesic keeps its iterate; unknown parameters are rejected; the IPM geodesic requires an odd M;
the saved list includes the archives written by Save; Save applies to new results only; the panel
shows the parameters of the selected solver, a progress bar and the solver log. Default change:
the JKO NK gradient tolerance is 1e-10 instead of 1e-11, which stopped the default chain at step 5
(with 1e-10, 48 steps, gaps at most 1.6e-15). The notebooks are restructured and output-free;
`run_experiments.py` now records two figures per notebook. Checked by batch execution, by a test
of the panel in a Jupyter kernel and by edge-case tests of the movie writer.

The appendix *Interactive notebooks and implementation algorithms* of merged.tex still describes
the previous panel; it was not edited.


### 28 October 2026 — movies of the simulations

At the user's request, `code/notebook/make_movies.py` wrote 19 movies to `movies/` (13 MB, ignored by git), with
a still per simulation and `movies/README.md`. Each frame shows the density, its log10 and the signed diffusivity
(conventions of `paper_notebook_tools.movie_fields`). Simulations: the six saved runs (four DR geodesics, the DR
and IPM JKO flows with p=16 at M=1024) and seven new IPM solves, archived in `movies/runs/`: the peaked, box and
diffuse geodesics at M=255, N=128 (status Solved, 68-75 s each) and the four DLSS flows p=2,4,8,16 at M=512 with
96 steps on [1e-6,1e-2] (96 of 96 steps accepted, 212-243 s each, one thread). Each JKO flow also has a movie with
a per-frame diffusivity axis. The runs are not used by the manuscript.

### 29 October 2026 — notebook appendix updated

At the user's request, the appendix *Interactive notebooks and implementation algorithms* of `paper/merged.tex`
now describes the current panel (saved results, new solve with progress bar, interrupt and solver log, view,
movie; the Newton--Krylov entry of the panel is mentioned as not used in the paper), the runtime remark (ffmpeg,
batch driver), and a new subsection `app:notebook-movies` (frame content, diffusivity of `eq:kappa` and
m^k/(tau_k nu^k), vacuum threshold 1e-10 with the 0.08-0.35% share of the saved DR geodesics, rechecked, axis rules).
Paths follow the paper's `PUBLIC/...` convention. The rest of the manuscript still names the code repository
`antidiffusive-optimal-transport` (Section on source arrays); in this repository `PUBLIC` is `code/`.
117 pages, clean build. Not committed.

### 29 October 2026 — repository made self-contained and coherent

At the user's request ("tout cohérent et tout le code nécessaire dans le directory"): every path in `paper/merged.tex`
is now relative to the root of this repository (`code/`, `paper/`, `notebooks/`); the reproduction package is
`paper/dr-ipm-evidence/revision-20261026/` (the zip and its manifest sentence removed); the two companion notes were
copied from `antidiffusive-paper/v2` to `paper/notes/dr_geodesics/` and `paper/notes/jko_clarabel/` (one code path
updated in the JKO note; both build: 18 and 22 pages). Path breaks after hyphens allowed (`\UrlBreaks`). Code:
`code/results/refinement/heat_bench.py` and `space_refine.py` wrote to an old session scratch folder, now beside
themselves; `paper/dr-ipm-evidence/evidence_paths.py` falls back to `code/` instead of the old repository. Run hints
`PYTHONPATH=/home/benamou/.cache/pylib-clarabel` in docstrings were left unchanged: several of these files are hashed
in evidence manifests (geodesic_clarabel.py, jko_clarabel.py, jko_vacuum_survey.py, run_newton_benchmark_suite.py
still match). READMEs, AGENTS.md and .gitignore updated. Checked in a clean copy of the tracked and new files:
merged.tex 117 pages, no error, no undefined reference, no overfull box; `validate_saved.py` validated 14 entropic
candidates, 3 geodesic comparisons, 4 spectra; `run_experiments.py --experiment all` executed both notebooks.
Not committed.


### 30 October 2026 — style review of merged.tex

At the user's request ("Relire merged.tex avec writing-rules.md et signaler les passages à corriger, sans modifier le
texte"), a multi-agent review (14 section readers, 3 cross-cutting audits, a completeness critic; each finding checked by
an adversarial verifier) produced `paper/relecture-writing-rules-2026-10-30.md`: 628 points (107 major, 521 minor),
with PDF line numbers, quotes, problems and proposed corrections; 92 of 845 raw findings were rejected. merged.tex was not
modified. Main recurring issues: symbol collisions (e, rho, eta, epsilon, D_tau, E_{M,N}/G_{M,N}), objects used before
definition (the IPM candidate, V_up/D_lo, J_g), proof gaps to check (Prop. B.2 one direction, (G3) => Thm B1.2 without
(G1),(G2), quantifier order in (P), test functions up to t=0 in K.6), editorial history in the main text, numerical
sections without conclusions, incomplete captions. The report file is not committed.

### 31 October 2026 — accepted review corrections applied to merged.tex

The author accepted all 628 points of `paper/relecture-writing-rules-2026-10-30.md` ("tout accepter"). Original kept as
`paper/merged-avant-relecture.tex` (and `.pdf`). Procedure: one notation plan (86 symbol renames, 42 unified terms, macros
`\tfin`, `\spr`, `\gaprel`, `\ind`), then exact text replacements proposed part by part and applied by code (806
replacements, none failed), then a verification of every modified part against the original and the findings plus a
global rename check (107 further fixes applied; 3 were already covered). `paper/merged.tex` builds: 134 pages, no error,
no undefined reference, no overfull box. Difference PDF `paper/merged-diff.pdf` (latexdiff -t COLOR, tables, figures and
algorithms shown whole). 76 corrections were not applied or only in part; they are listed with reasons in
`paper/corrections-non-appliquees-2026-10-31.md` (moves across parts, data or citations not in the repository). The
Overleaf updated on 31 October (commit faed10d of the Overleaf project). Committed to GitHub the same day.

### 31 October 2026 — geodesic notebook: nonnegative diffusivity option and movies

At the user's request: `run_geodesic(..., diffusivity='nonnegative')` (DR and IPM; panel dropdown "diffusivity") solves the
geodesic with m >= 0, that is kappa >= 0 (Section A4.9). IPM: rows mu_code + s = 0, s >= 0 (code momentum sign reversed),
robust Clarabel settings, candidate path as in `paper/dr-ipm-evidence/nonnegative-diffusivity/experiment.py`, dual of
Appendix F.6 at the IPM seed. DR: the proximal map is applied to the momentum input projected on m >= 0 (code sign: <= 0);
no dual bound for DR (lower = NaN). Least-action momentum under m >= 0: m^j = v^j - min_i v^j_i. Checks: IPM M=63, N=64,
diffuse reproduces the recorded action 0.0010994574527705 to 4e-13 (relative gap 3.7e-9); DR 20000 iterations within 2.3e-4;
signed DR and IPM outputs bit-identical to the previous module. `OT-GEODESIC.ipynb`: new optional cell "Nonnegative
diffusivity" (RUN_NONNEGATIVE), executed in a test copy. `make_movies.py`: three movies
`movies/geodesic_{peaked,box,diffuse}_M255_N128_IPM_kappa-nonneg.mp4` (IPM AlmostSolved, relative gaps 6.3e-5, 1.1e-4,
3.4e-4; actions 6.2, 5.6 and 17.4 times the signed ones). Appendix I of merged.tex does not mention the option.
Same day: new geodesic data `case='convex'` (DR and IPM): profiles exp(-(x-x_c)^2/(2 s^2)) with s=0.10 (nu^0) and s=0.20
(nu^N), cushion 1e-2, centred at the grid centre x_c=(M-1)/(2M), so that both laws on [0,1) have the same first moment;
`_convex_endpoints` checks on each grid that the call functions satisfy C_{nu^N} >= C_{nu^0} (convex order). Movies
`geodesic_convex_M255_N128_IPM{,_kappa-nonneg}.mp4`: signed geodesic Solved, action 6.3243e-5, kappa in [-0.053, 0.015]
(anti-diffusion is used although the endpoints are in convex order); with kappa >= 0 AlmostSolved, action 7.7171e-5
(1.22 times the signed action, against 17.4 times for the diffuse pair, which is in the reverse order), relative gap
3.5e-4. Appendix I of merged.tex now mentions both options; the date of merged.tex is 31 October 2026.

### 2 November 2026 — constrained geodesics Solved; convex-order pair in Section A4.9

Notebook IPM with kappa >= 0: Clarabel equilibration is now disabled (`paper_notebook_tools.run_geodesic`). With it,
the M=255, N=128 runs stopped at AlmostSolved; without it all four movies `geodesic_{peaked,box,diffuse,convex}_M255_N128_
IPM_kappa-nonneg` are Solved (relative gaps 1.7e-8, 5.2e-9, about 1.1e-6, about 1.0e-7). M=63, N=64 diffuse: Solved,
action within 5e-13 of the recorded value.
Convex-order endpoints: the offsets x_i - (M-1)/(2M) are now computed as (2i-M+1)/(2M), whose binary64 values are
exactly antisymmetric. Before, the arrays were not exactly symmetric and, in exact arithmetic, their means differed by
about 2e-18 at M=63, so the pair was not exactly in convex order. Both convex movies were regenerated.
Section A4.9 (at the user's request, "short, same rigor"): rows of `tab:positive-cost` for the convex-order pair and
the reversed pair at (63,64) and (127,128), with interval enclosures (`paper/dr-ipm-evidence/nonnegative-diffusivity/
convex_order.py`, which also checks the convex order in exact rational arithmetic and writes the LaTeX macros pasted in
the preamble). E^+/E = [1.22022,1.22023] (convex order) and [17.43986,17.43987] (reversed) at (127,128); E is the same
for both pairs (time reversal). The two M=127 nonnegative runs stop at AlmostSolved with equilibration and were repeated
without it (Solved); the narrower enclosure is used. The convex order is now defined once (notation \le_{\rm cx}) at its
first use in Section A4.9 and used in Remark rem:martingale. The new passages were reviewed by three independent
reviewers with adversarial checkers (20 of 26 findings confirmed and applied, including consistency fixes of the
settings sentence of Appendix F.6 and of alg:positive-experiment). At the author's request, the numerical conclusions
now give the two ratios in one sentence (reviewed by one reviewer and one checker; 4 of 5 findings applied).
Same day, at the author's request: Figure fig:positive-diffusivity (Figure 12) has three rows (diffuse pair signed,
diffuse pair m >= 0, convex-order pair m >= 0), each with the density curves and the diffusivity map, one value scale
per row. New DR run for the convex-order pair with m >= 0 (beta=1e7, b=1, 18600 iterations, r_l=7.3e-11; DR-IPM density
difference 1.6e-8); tab:positive-agreement has a row for it. The selected IPM candidate of this pair has a uniform
mixture of weight 1e-10 (0 for the diffuse runs); the text now says so. Macros from analyse_plot.py
(data/figure_macros.tex). Reviewed by one reviewer and one checker: 5 findings applied.

### 2 November 2026 — four-page overview for applied mathematicians

At the author's request: `paper/overview/signed-diffusive-overview.tex` (English, 4 pages), with emphasis on the free
sign of the diffusivity. The independent review (49 findings, 41 confirmed and applied) found that the manuscript does
not support "signed diffusivity only works in the periodic setting" ([MRSS] treats the real line); the overview states
what the variational setting (kappa never prescribed) and the periodic setting (only the mass is conserved, G finite for
all probability endpoints, constant shift making m >= 0 feasible) provide. Figure 1 is a readable redraw of panels (a),
(b) of fig:geocolormaps (`make_overview_data.py`); Figure 2 is time_minima.pdf. Overleaf copy: `numerical part/overview/`
(portable: macros inlined, figures copied).


### 3 November 2026 — extended abstract in merged.tex

At the author's request, the abstract of `paper/merged.tex` was replaced by an unnumbered section "Extended abstract"
containing the overview `paper/overview/signed-diffusive-overview.tex` (five subsections, Table 1, Figures 1–2 loaded
from `paper/overview/`, macros from `overview/overview_macros.tex`). Adaptations to the manuscript: 𝖦 → 𝖦_𝓛; V → V_ext
(V is the action upper bound in Part A); (P) cited as `jko:eq:floor`; convex order defined in words (ψ^j are IPM
multipliers); labels prefixed `ea:`; Theorems A/B renamed I/II (Part B numbers its results B1.2, B2.1); pointers to
the body. Keywords/MSC moved before the extended abstract; the Declaration of AI assistance has its own heading. Line
numbering now starts at the extended abstract (no reset at the Introduction). One reviewer and one checker: 17 findings,
all confirmed; 16 applied to the extended abstract (certificate scope now lists the interval-certified computations and
excludes tab:dip, tab:isolatedsurvey, tab:inner, tab:innertime; b = 1 instead of "unit proximal parameter"; Theorem I
stated for the momentum-minimized functionals; ODE expanded; hypotheses on endpoints and ν^old). Not applied (outside
the change, author's decision): the Introduction repeats the extended abstract and redefines JKO, DR, DLSS, IPM, and
says "diffusion coefficient" once. Side observation of the checker: the certified lists at the end of Part A and in
the conclusions omit tab:geo-time-validation and sec:merged-refinement. The overview file itself is unchanged, so it
now differs from the extended abstract by these corrections.
Same day, at the author's request: the table of contents now follows the title, keywords and MSC (PDF pages 1–4); the
extended abstract (pages 5–9, line numbering starts at 1) and the Introduction (page 10) follow it, then Part A.
Overleaf (project 6a68c6cafacffc1bad816abb, `numerical part/merged.tex`) updated the same day through the signed-in
browser: the old abstract region was checked against the e911ec6 text by length and checksum before replacement; the
four overview macros are inlined; `\graphicspath` gained `{numerical part/overview/}{overview/}` and the two figures are
included by bare file name. Online build: 135 pages, 0 errors, 0 warnings. The uploaded `numerical part/merged.pdf` on
Overleaf was not replaced.

### 11–12 November 2026 — final.tex: co-author version, Figure 14 changes integrated

`paper/final.tex` is a copy of the Overleaf file `numerical part fx/merged.tex` (project 6a68c6cafacffc1bad816abb),
downloaded on 11 November; the co-author's version adds martingale sections to Part A. Into it were ported the
uncommitted 7 November changes of `merged.tex` for Figure 14 (`fig:positive-diffusivity`, Figure 12 in final.pdf):
the signed convex-order row of `tab:positive-agreement`, its four macros, the new paragraph on the signed
diffusivities of the convex-order pair, and the four-row caption. The macro block equals the generator output
`data/figure_macros.tex`; merged.tex still has the stale value `\OrderConvexSignedKappaMin` = -0.051 (generator:
-0.0510). The table-of-contents move of merged.tex was not ported. A review (3 reviewers, verifiers; the critic did not
run because of the usage limit) confirmed 14 of 15 findings; the corrections applied to final.tex are: unit-mass and
minimizer hypotheses of the sign argument (opening of the paragraph), the sign pattern as a formula, the error of kappa
stated as in `app:algorithm-positive`, IPM settings in the table caption, stopping tolerances in the figure caption,
"three other solutions", the link sentence on the real line; figure width .98\textwidth (float height). merged.tex
has the same wording problems and is unchanged. `paper/figures/` (untracked) holds links to the local figure PDFs
and copies of the two entropic plot sources, so that final.tex builds in paper/ (172 pages, no errors or warnings).
On Overleaf, final.tex resolves `nonnegative_diffusivity.pdf` in `numerical part/figures/` first; the four-row file
is not uploaded there. 12 November: the abstract of final.tex is replaced by an unnumbered section "Extended abstract". A first version
(dense, notation from the body) was rejected by the author: "too complex, too many math notations defined later; look at
../overview; think of it as advertising, like Oberwolfach reports". The second version follows the overview
(paper/overview/signed-diffusive-overview.tex): sections Diffusivity of either sign, Discretization, Main results, Computation
and certification, Numerical observations, Open questions; three displayed formulas; every symbol defined on the spot; no
\eqref into the body, only \cref pointers; no figure or table; about 2.9 pages (final.pdf pages 1-4). It adds to the overview
the joint space-time theorem (A1.6), the martingale results and the solver-dual check. The 0.52/M sign-transition count is in
final.tex (caption of fig:geocolormaps); an earlier note that it was absent was wrong. Line numbering starts at the extended
abstract; the Introduction no longer resets it. Review: one rule-by-rule self-review pass; no subagent review.

12 November, later edits of final.tex:
- Extended abstract: lines 43, 51 and 127/128 were clarified at the author's request (modified JKO step, the two martingale
  discretizations, martingale result). The Numerical observations now include the near-vacuum geodesics (sign changes
  within 0.52/M of density minima) and the decrease of the density minimum along the modified JKO scheme (dip time
  proportional to delta^(2/r)).
- AI declaration: "OpenAI Codex and Anthropic Claude".
- Proximal solvers. The author asked why the paper had two methods ("historical"/"unchecked" and "checked" kernels) and
  chose this structure:
  - The text presents one solver per problem, the one that produced the reported runs: Algorithm I.3 (18 Newton
    iterations on the cubic c(q)=(q+b)^2 g_0(q); zero outputs come from the clipping) and Algorithm I.10 (Newton in
    log q with the step test |g/g'|<1e-13, at most 100 iterations).
  - The residual-checked solvers (Algorithms I.4 and I.11) are a validation, in Remark B4.1 next to Table 7. They are
    used for Tables 7, 19 and 40 and are the notebook default.
  - The words "unchecked", "checked kernel", "archived" and "legacy" no longer describe methods. The file name
    historical_fine_comparison.json stays.
- On the author's request "remove all components that are there only because they were tested and replaced", these
  were removed:
  - the remark on the two companion notes in paper/notes/;
  - the caption list of six tested (beta,b) pairs of tab:positive-agreement, and its replacement clause, which a
    verifier found misleading because the runs had different iteration caps;
  - the note on saved runs that are not used, after Algorithm I.17;
  - the phrases "all eigenvalues are retained", which only answered an earlier eigenvalue cutoff.
- Kept on purpose: the rounded symbol L_round and its table (the certificates are for it), tab:reporteddual, the
  parameter studies, and the reports of rejected rescaled runs.
- Review: one reviewer and one verifier subagent. All 22 findings were confirmed; the corrections are applied.
- Code (author's choice 1, same day): the drivers of the reported DR runs default again to the solvers of the paper.
  - The DR modules have an option prox_solver:
    - LiftedDouglasRachford and ScaledDouglasRachford: "checked" (Algorithm I.4, default) or "newton18" (I.3);
    - JKOStepDR: "checked" (I.11, default) or "newton_step" (I.10);
    - flow_drs defaults to "newton_step".
  - The notebooks keep the residual-checked solvers.
  - Methods renamed: _perspective_prox_legacy -> _perspective_prox_newton18, prox_legacy -> prox_newton_step; the
    residual-checked bodies are _perspective_prox_checked and prox_checked; _perspective_prox and prox dispatch.
  - Drivers:
    - --prox-solver in run_geodesic_references.py (default newton18), jko_timing.py and jko_chain_check.py (default
      newton_step), and --prox-solver=NAME in run_drs_refine.py;
    - with a non-default solver, the output files of run_geodesic_references.py and run_drs_refine.py get a
      suffix, and the rows of jko_timing.py and jko_chain_check.py record the solver;
    - run_beta_sweep.py and nonnegative-diffusivity/experiment.py use newton18.
  - The frozen copy in revision-20261026/kernels/ is unchanged; its records use the key "legacy".
  - Test (scratchpad test_solver_choice.py, old code of HEAD against new code, small grids): all 14 arrays are
    bit-identical, for the default paths and for newton18/newton_step against the old kernels.
  - Not in the repository: the producers of the b-sweep arrays (bsweep_DIFFUSIVE_*_b1.npz) and of
    historical_fine_comparison.json.
- revision-20261026/README.txt still uses "legacy", "historical" and "mock review".
- Build: 175 pages, 0 errors, 0 undefined references, 0 overfull boxes.

### 13 November 2026 — final.tex: line 92, review rule, reference MSS26

- Extended abstract, PDF line 92: "unit proximal scale" meant b = gamma dx/(h beta) = 1, defined only in Section B2.
  The passage now states Proposition prop:constant in words: an exact formula for the convergence factor of the
  linearization at one value of the proximal parameter, a lower bound at every value, and a lower bound that tends to
  one under grid refinement at fixed DR parameters. It cites app:spectrum, because the limit is in the unlabeled remark
  after the proposition. The next sentence now names the linearization at the minimizer of the entropic step.
  Not changed: the Introduction (source line 496) still says "gives its exact convergence factor on the uniform
  geodesic" without the condition b = 1.
- Review rule (author's request): a separate review of changed passages, by a reviewer subagent and a verifier
  subagent, is now optional and runs only on request (~/.codex/AGENTS.md and AGENTS.md of this repository). By default
  only the check of each passage against the rules is done.
- New reference MSS26: D. Matthes, G. Savare, A. Schlichting, arXiv:2608.16792 (17 August 2026). It constructs a
  contraction semigroup (Hellinger distance) for DLSS in the variable u = sqrt(rho), on bounded convex domains with
  Neumann conditions, for every nonnegative integrable initial density, with a weak formulation that allows vacuum
  (their Theorem 4.14). It contains no numerical study. It is cited in the remark "Role of the positivity floor" of
  Part A2, with the open question whether the limits of the modified JKO scheme satisfy the periodic analogue of their
  conditions without (P), and in the remark "Related variational formulations" of Section B1 (their Euler step is a
  variational inequality, the entropic step is a convex minimization).
- Open, not started: Fischer's uniqueness theorem (CPDE 38 (2013), periodic conditions, d <= 3, class rho^{1/2},
  rho^{1/4} in L^2_loc(H^2)) may supply the uniqueness hypothesis of jko:thm:main for DLSS under (P). This requires
  showing that the limit lies in Fischer's class; (P) and the energy inequality give the Hessian of log rho in L^2, and
  an upper bound on rho or a bound on the Fisher information seems needed. Fischer is not cited; check the paper first.
- Build: 176 pages, 0 errors, 0 undefined references, 0 overfull boxes; the front matter ends on page 4.
- Title of final.tex (author's choice): "Martingale and signed diffusive optimal transport: geodesics and gradient flows"
  (\title and pdftitle). merged.tex and the README files keep the old title.
- Co-author changes integrated (13 November). The Overleaf file `numerical part fx/merged.tex` was downloaded again
  (doc 6af2c928760c87a4427c0a07). Compared with the 11 November download, it changes four places, merged into final.tex
  by a three-way merge (base: the 11 November download), with no conflict:
  - Part A1, subsection "Convergence of the coupling scheme for the geodesic problem": a new paragraph on the
    Dambis-Dubins-Schwarz time change, the strategy of the proof of the sharp upper bound;
  - Appendix L.8, proof of Theorem A4.6 (mart:c:thm:sharp-upper-bound): rewritten, cites [MR16, Theorem 1.1];
  - Appendix L.13, proof of Proposition A5.4 (mart:prop:pointwise): rewritten (two-atom minimizer K_{a,b}, extreme point,
    cites Pin12);
  - new reference MR16 (Marinelli, Roeckner, Expo. Math. 34 (2016)), last in the list.
  The co-author's text is unchanged. Overleaf still has the old title and none of the final.tex changes of 11-13 November.
- Build: 175 pages, 0 errors, 0 undefined references, 0 overfull boxes.
- Audit of the theory (author's request, 13 November): Part A with Appendices J, K, L; Part B propositions with
  Appendices A-G; claims of the extended abstract, Introduction and Conclusions. Seven reviewer subagents; every
  finding checked against the source. Report: `paper/audit-theory-2026-11-13.md`. final.tex not modified.
  - Major: the rate of prop:lfp for T_inf != 0 cites LFP17 Theorem 5.6(i), whose general statement fails
    (counterexample G=0, J=y^2/2+x^4+(x^2+y)_+^3: the projected error decays like 1/k^2, checked numerically);
    the case T_inf=0 (prop:constant, bounds under eq:constrained-hessian) is unaffected. A problem-specific repair
    is sketched in the report.
  - Major: the extended abstract (line 296) claims certified optimization errors for trajectories; the
    certificates are per step.
  - The two proofs rewritten by the co-author on 13 November: A4.6 correct ([MR16, Thm 1.1] applies); A5.4
    correct but the identity f**(0) = inf over centered laws is unproved (three-line fix in the report).
  - Main-text description of the entropic certificate (lines 2919-2921) uses D_tau and eq:gap (mass one); the
    computation uses D_{tau,varsigma} of app:mass.
- Corrections of the audit applied (author's request "apply all corrections in the simplest possible way",
  13 November). Seven agents edited private copies of final.tex in disjoint line ranges; the copies were merged
  by three-way merge without conflict. Previous version: `paper/final-avant-audit.tex`.
  - M1: the LFP17 rate is used only for T_inf = 0; for T_inf != 0, prop:lfp and the text claim no rate (no repair
    proof written). M2 and the summary-text items: applied. C1-C6 (certificate with D_{tau,varsigma}): applied.
  - Proof of A5.4: the identity f**(0) = inf over centered laws is now proved; proof of A4.6: the paragraph before it
    now describes the actual proof; stopping times renamed S_k.
  - Not applied: the Section 10 strengthenings; the unreferenced lemma mart:g:thm:sharp-triangle (co-author's, left
    for the author); a finite-horizon variant of (P); some symbol collisions across different proofs (listed in the
    report to the author: w, e_k, r of (G2), K, mu-bar, d, a, C, B, sigma in the BDG lemma, R_t versus R, the residual
    r_l, eta in geo:lem:joint-grid-liminf). Lines 4256, 7115, 7718 still write J_tau - D_tau for floating-point screens.
  - New symbols: hat c_T, hat tau_T (floor on [0,T+1]); \mathsf K, \mathsf J (JKO appendix); \mathsf k_eps, \mathsf a_j,
    eps_M, P_M^*, k', k_0, upsilon (geodesic appendix); G^+_{[0,T]} (continuous martingale value), S_k, \widehat R,
    \underline s, Omega_N, zeta (martingale appendix); L_0, \mathcal B, C'_tau (A5); varrho_i, \mathcal F, d_\partial
    (DR); \mathsf s (positive dual).
  - Build: 177 pages, 0 errors, 0 undefined references, 0 overfull boxes.
- Section 10 of the audit report applied (author's request, 14 November); the previous version is in the scratchpad only
  (final-avant-audit.tex is the version before all audit corrections).
  - Deleted the unreferenced lemma mart:g:thm:sharp-triangle and its subsection "A fourth-moment triangle inequality"
    (labels mart:g:eq:m4-sharp-triangle, mart:g:eq:m4-relaxed had no reference either).
  - eq:rate and prop:constant now hold for every M >= 3 with K = floor(M/2): app:spectrum treats each Fourier index
    separately; for even M the index -M/2 corresponds to the real eigenvector ((-1)^i) of L, eigenvalue -pi^2 M^2.
    Check: full matrix T for M = 4, 6, 8, 10, N = 2..5, six beta, b = 1, 0.3, 3 (288 cases): spr(T) equals
    max{1/2, 1 - sigma^2_{M/2,1}} at b = 1 to 2e-14; the general-b bound and the 2/3 bound hold in every case
    (scratchpad evenM/check.py). "Odd" removed in the extended abstract, the Introduction and the numerical conclusions.
    Unchanged: the odd-M circulant formula of app:geointerval and the odd-M input of the geodesic IPM algorithm.
  - app:lfp: for a positive geodesic, eq:constrained-hessian holds iff the minimizing density path is unique (proof in
    the text: kernel directions are flat rays, J is affine along them by 1-homogeneity; conversely strict local minimum
    and convexity). The open question is now stated as open uniqueness; the remark after prop:geodesic-existence
    points to it.
  - mart:rem:static-proxy: the identity liminf c^pi = c-bar_BB asked in [HT19, Section 6] (checked in arXiv:1707.01493v2,
    phrased there as a possible statement, for c as in their Theorem 3.1; |z|^4 satisfies it with p = 2) fails for the
    cost |y-x|^4 in dimension one: uniform partitions give 3 fB_N -> MB^2_1, while c-bar(a) = 3a^2 gives 3 MB^2_1;
    example MB^2_1(delta_0, N(0,1)) = 1. The paragraph opening Section A3 says so.
  - Build: 176 pages, 0 errors, 0 undefined references, 0 overfull boxes.

### 14 November 2026 — final.tex is the manuscript; merged files removed

At the author's request ("remove all merged files; we just keep final and update just the GitHub"):
- Removed from paper/: merged.tex, merged.pdf, merged-avant-relecture.tex/.pdf, merged-diff.pdf (tracked; last
  versions in commit 05dff73, which also records the uncommitted 7 November changes of merged.tex), and the untracked
  merged-diff.tex and build files. paper/merged-evidence/ is kept: final.tex cites it and reads four figures from it
  through paper/figures/.
- final-avant-audit.tex removed; its content is paper/final.tex in commit 772366a, the version to which the line
  numbers of the audit report refer.
- READMEs, AGENTS.md, notebooks/README.md, the evidence READMEs and two script comments now point to final.tex. The
  dated records (this file, the review of 30-31 October, merged-evidence/sources and MANIFEST.json) keep merged.tex.
- GitHub (origin/main) updated with commits 05dff73 (Figure 14 evidence, last merged.tex), ef258c4 (proximal-solver
  choice of the DR drivers, 12 November), 772366a (final.tex before the audit, paper/figures/), cc20ccc (audit and
  corrections) and the commit of this cleanup. Overleaf is not updated.

### 14 November 2026 — arXiv submission

- Submitted by the author on Saturday 14 November 2026: arXiv submission submit/8373604, status "submitted"; the arXiv
  identifier is assigned at announcement (expected Monday 16 November, evening US Eastern time). The author confirmed
  that both co-authors agreed to the posting of this version.
- Metadata: primary math.NA (shown as math.NA/cs.NA), cross-lists math.OC and math.PR; arXiv perpetual non-exclusive
  license 1.0; comments "175 pages, 23 figures, 44 tables"; MSC 49J45, 65K10, 65M12, 90C25; no report number, journal
  reference or DOI.
- Source sent: final.tex with technical changes only: \pdfoutput=1; the lineno package, its settings and the
  \linenumbers / \nolinenumbers commands removed (no line numbers in the preprint); \graphicspath reduced to figures/
  and the two Overleaf \IfFileExists inputs replaced by \input{figures/...}; figures/ holds copies (not links) of the
  six PDF figures and the two pgfplots data files. arXiv compiled it with pdfLaTeX, TeX Live 2025: 175 pages (176
  locally with TeX Live 2022), no errors, no undefined references, two underfull lines in the appendix of source
  records. The source can be downloaded from arXiv after announcement.
- final.tex: \date set to 14 November 2026.
- arXiv abstract (1919 characters, limit 1920):
  In signed diffusive transport, a path of probability densities $\rho_t$ on the circle and a momentum $m_t$ satisfy $\partial_t\rho=\partial_{xx}m$, and the cost of the path is the action $\int_0^1\int m^2/(2\rho)\,dx\,dt$. The diffusivity $m/\rho$ is an unknown of this variational problem and can take either sign. On the real line, the constraint $m\ge0$ gives the martingale Benamou-Brenier problem of Huesmann and Trevisan. We study geodesics and minimizing movements, which discretize gradient flows. For signed geodesics, we prove the $\Gamma$-convergence of the time-discrete problems for all probability endpoints, and of the fully discrete Fourier-grid problems as the space and time meshes tend to zero independently, without a positive lower bound on the densities. For a modified Jordan-Kinderlehrer-Otto (JKO) scheme on the torus, we prove convergence along subsequences to a weak solution of a fourth-order equation, the Derrida-Lebowitz-Speer-Spohn equation for the entropy in dimension one, under the assumption that the densities of the scheme stay above a positive constant on every finite time interval. In dimension one, the normalized minimum values of a discretization with nonnegative momentum and of a discretization by martingale couplings with a fourth-moment cost converge to the same martingale transport cost, and we identify the limit of the minimizing movements with nonnegative momentum for potential energies with bounded second and third derivatives. We compute geodesics and modified JKO trajectories by Douglas-Rachford splitting and by an interior-point method, and bound the optimization errors of selected solutions by dual lower bounds evaluated in interval arithmetic. The computed geodesics approach zero density near the points where the diffusivity changes sign, and along computed trajectories of the modified JKO scheme the density minimum can fall below its initial value.
