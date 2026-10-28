from pathlib import Path
import re,json,hashlib,difflib,math
from decimal import Decimal,ROUND_CEILING
p=Path(__file__).resolve().parent;r=Path(__file__).resolve().parents[2];pub=r/'PUBLIC'/'ipm_clarabel'/'results'
s=(p/'before.tex').read_text();edits=[];sources={}
def load(f):
 sources[str(f)]=hashlib.sha256(f.read_bytes()).hexdigest();return json.loads(f.read_text())
def replace(old,new,why):
 global s
 assert s.count(old)==1,(why,s.count(old));s=s.replace(old,new);edits.append(why)
def span(start,end,new,why):
 a=s.index(start);b=s.index(end,a);replace(s[a:b],new,why)
def table(cols,head,rows,caption,label,small=True):
 return '\\begin{table}[htbp]\n\\centering'+('\\small' if small else '')+'\n\\begin{tabular}{@{}'+cols+'@{}}\n\\toprule\n'+head+'\\\\\n\\midrule\n'+'\n'.join(row+'\\\\' for row in rows)+'\n\\bottomrule\n\\end{tabular}\n\\caption{'+caption+'}\n\\label{'+label+'}\n\\end{table}\n\n'
def sci(x,up=False):
 if not x:return '$0$'
 exp=math.floor(math.log10(abs(x)));d=Decimal(str(x)).scaleb(-exp)
 if up:d=d.quantize(Decimal('.01'),rounding=ROUND_CEILING)
 else:d=round(d,2)
 if d>=10:d/=10;exp+=1
 return f'${d:.2f}\\cdot10^{{{exp}}}$'
# Remove numerical repetition around the existing geodesic comparison plots.
replace('The three reference values are approximately $0.001533846608712$, $0.001680444768141$, and $0.000063211324856$ for the peaked, box, and diffuse pairs.\nThe plots use the full stored precision.','The plots use the full stored precision of each reference value.','Remove reference-value list; references remain defined by the recorded solves')
span('For the peaked pair, the first saved DR checkpoint','The fastest method depends',table('lrr','Pair & DR seconds & IPM seconds',[
'Peaked & 0.40 & 0.76','Box & 1.02 & 0.82','Diffuse & 1.97 & 0.86'],r'First recorded attainment of $\eta(V)\le10^{-8}$ in the geodesic benchmark at $M=63$, $N=64$. DR uses $\beta=10^6$, $b=1$; its action is evaluated after iteration 1 and every 100 iterations. Its reported time is therefore an upper estimate of the first threshold crossing. IPM entries use runs whose final evaluated action meets the threshold and the median time of three runs. Timing inclusions and exclusions are specified above.','tab:geotarget'),'Tabulate objective-threshold times')
span('For the peaked pair at $M=255$, DR obtains','\\FloatBarrier\n\n\\subsection{Effect of the momentum weight',r'''For the peaked pair, DR attains comparable action gaps with less recorded time; for the diffuse pair, IPM attains smaller gaps (\cref{tab:geofine}).
The differing thread counts and attained gaps prevent a comparison at equal computational resources and accuracy.
The dense IPM factorization becomes costly as the spatial blocks grow.
DR uses Fourier and sine transforms with cost $O(MN(\log M+\log N))$ per iteration; its total cost also depends on the required iteration count.
''','Keep finer-grid conclusions without repeating table entries')
span('\\Cref{tab:betatarget} shows that the preferred value','\\begin{table}',r'''The preferred $\beta$ depends on the endpoint pair and target accuracy (\cref{tab:betatarget}).
The smallest final gaps reach the precision scale of the reference bound and do not distinguish the two intermediate values of $\beta$ reliably.

''','Remove beta-sweep narration of existing table')
span('Among the four tested values, $b=3$','\\begin{table}',r'''Among the tested values, $b=3$ gives the fastest late residual decay for each pair.
The fitted rate depends on the residual interval; early decay understates the cost of a small final residual.

''','Summarize proximal-parameter conclusion')
a=s.index('\\begin{table}',s.index('\\subsection{Effect of the proximal parameter}'));b=s.index('\\end{table}',a)+len('\\end{table}\n')
replace(s[a:b],table('llrrrr',r'Pair & Residual interval & $b=0.3$ & $b=1$ & $b=3$ & $b=10$',[
r'Peaked & $10^{-2}\ge r_\ell\ge10^{-4}$ & -- & 87 & -- & --',
r'Peaked & $10^{-5}\ge r_\ell\ge10^{-9}$ & 3272 & 1080 & 560 & 1890',
r'Peaked & $10^{-9}\ge r_\ell\ge10^{-12}$ & -- & 1629 & -- & --',
r'Box & $10^{-5}\ge r_\ell\ge10^{-9}$ & 4637 & 1431 & 1304 & 4336',
r'Diffuse & $10^{-5}\ge r_\ell\ge10^{-9}$ & 5674 & 1703 & 630 & 2096'],r'DR iterations per factor-ten residual decrease, fitted over the stated intervals, at $\beta=10^6$, $M=63$, $N=64$. Dashes mark comparisons not reported here. These finite-interval rates are not asymptotic convergence constants.','tab:drstep'),'Add early and late fits to the existing residual-rate table')
span('The number of iterations needed for a factor-ten residual decrease changes during a run.','A separate small-grid test','', 'Remove rate comparisons now in the residual-rate table')
# Same-grid and temporal path comparisons: one compact table with explicit definitions.
span('The values are $1.28\\cdot10^{-7}$','\\begin{figure}',r'''\Cref{tab:pathchecks} reports the path differences and the IPM densities at nodes where DR returns zero.
The computations agree on the reference grid, without certifying an exact minimizing path or its zero set.

''','Replace path-agreement numerical list with a table reference')
span('For the peaked pair, $\\Delta_{64}=','\\begin{figure}',r'''\Cref{tab:pathchecks} compares these temporal differences with same-grid solver agreement.
Time refinement changes the peaked path substantially more than changing the solver.
These computed-path differences assess grid sensitivity; they are not certified discretization errors.

'''+table('lrrrr',r'Pair & $\Delta_{\rm path}$ & IPM density at DR zeros & $\Delta_{64}$ & $\Delta_{128}$',[
r'Peaked & $1.28\cdot10^{-7}$ & $1.41\cdot10^{-9}$ & $8.14\cdot10^{-2}$ & $2.62\cdot10^{-2}$',
r'Box & $1.48\cdot10^{-7}$ & $7.79\cdot10^{-8}$ & -- & --',
r'Diffuse & $1.22\cdot10^{-7}$ & $3.60\cdot10^{-9}$ & $2.70\cdot10^{-4}$ & $1.10\cdot10^{-4}$'],r'Geodesic path checks. The first two numerical columns use $M=63$, $N=64$: $\Delta_{\rm path}$ is the maximum interior-time discrete $L^1$ difference between the normalized IPM candidate and the unmodified DR proximal density; the next column is the largest IPM density at a DR zero node. DR uses $\beta=10^6$, $b=1$, and relative residual below $10^{-12}$. The last two columns compare IPM paths at $N$ and $2N$ on common time levels, with $M=63$; no box refinement is reported. IPM action bounds are in \cref{tab:ipmvalidation}.','tab:pathchecks'),'Tabulate same-grid agreement and temporal sensitivity')
# Diffusivity transition: augment the existing table rather than recite its rows.
replace('Across these grids, the node separation decreases from $1/63$ to $1/255$, while $\\delta\\kappa_M$ stays close to $0.1$.\nThe smaller density at the two nodes decreases from $4.67\\cdot10^{-2}$ to $2.36\\cdot10^{-3}$.',r'The sign transition narrows under refinement while its size remains separated from zero; the adjacent densities decrease (\cref{tab:diffusivityobservation}).','Keep qualitative transition conclusion')
a=s.index('\\begin{table}',s.index('\\subsection{Density minima and diffusivity transitions}'));b=s.index('\\end{table}',a)+len('\\end{table}\n')
replace(s[a:b],table('rrrrrrr',r'$M$ & $x_{i_M}$ & $x_{i_M+1}$ & Minimum $q^{15}$ & $\delta\kappa_M$ & DR iterations & $e_\kappa$',[
r'63 & .539683 & .555556 & $4.668\cdot10^{-2}$ & .114779 & 9707 & $7.50\cdot10^{-8}$',
r'127 & .543307 & .551181 & $1.777\cdot10^{-2}$ & .107162 & 22770 & $4.70\cdot10^{-7}$',
r'255 & .545098 & .549020 & $2.356\cdot10^{-3}$ & .098764 & 42607 & $2.68\cdot10^{-6}$'],r'Positive-to-negative diffusivity transition near $x=0.55$ for the peaked geodesic, at $N=64$, cell $j=15$. The nodes are adjacent and the density column is their smaller IPM midpoint density. Here $e_\kappa=\max_{i\in\{i_M,i_M+1\}}|\kappa^{15}_{{\rm DR},i}-\kappa^{15}_{{\rm IPM},i}|$. DR uses $\beta=10^6$, $b=1$, and stops at relative residual below $10^{-12}$. Both momenta are recomputed by \eqref{eq:geovalue}; DR uses the $10^{-12}$ positive mixture in \cref{sec:geocompare}. Interval arithmetic at 40 decimal digits confirms the IPM signs for each saved candidate, without enclosing an exact minimizing path.','tab:diffusivityobservation'),'Include independent DR transition checks in the existing table')
span('\\Needspace{4\\baselineskip}\nIndependent DR runs reproduce this transition','\\begin{figure}',r'''The independent DR--IPM diffusivity differences are much smaller than the sign transition (\cref{tab:diffusivityobservation}).
The zero counts in \cref{tab:zeros} use the unmodified proximal outputs.

''','Remove transition-check numerical list')
replace('On each of the three grids $M=63,127,255$, the 104 sign transitions sampled at midpoint times $0.1\\le t\\le0.9$ lie within $0.52/M$ of a discrete local density minimum.\nThe positive IPM candidates therefore show a close correspondence between minima and sign transitions.',r'The sampled sign transitions lie close to local density minima on all three grids (\cref{fig:geocolormaps}).','Move transition-location diagnostics to the map caption')
replace('The IPM densities are strictly positive; these points are minima, not exact density zeros.}',r'The IPM densities are strictly positive; these points are minima, not exact density zeros. On each grid $M=63,127,255$, all 104 transitions sampled at midpoint times $0.1\le t\le0.9$ lie within $0.52/M$ of a discrete local density minimum.}','Put transition sampling and distance in the figure caption')
span('These are saved DR refinement runs, with $\\beta=10^6(N/64)^2$','The displayed densities',table('rrrrr',r'$M$ & $N$ & Iterations & Relative residual & Relative action gap',[
r'255 & 128 & 60000 & $2.2\cdot10^{-11}$ & $1.2\cdot10^{-10}$',
r'511 & 256 & 60000 & $5.9\cdot10^{-9}$ & $5.5\cdot10^{-8}$'],r'DR runs used for the finer peaked profiles in \cref{fig:geofine}. Both use $\beta=10^6(N/64)^2$, $b=1$, and stop at the iteration cap. The relative action gaps are floating-point estimates, not interval certificates or density-error bounds.','tab:geofineruns')+r'''The profiles are compared at a common iteration cap rather than a common action accuracy.

''','Tabulate finer-profile run quality')
replace('The constraint multiplies the optimal action by about $17.39$ at $(M,N)=(63,64)$ and $17.43$ at $(127,128)$.\nThese ratios compare the action minima, not solver times.',r'Nonnegative momentum raises the minimum action by about a factor of 17 on both grids (\cref{tab:positive-cost}).','Summarize sign-constraint action conclusion')
span('At $M=63$, $N=64$, IPM uses tolerances','For the action evaluation, DR uses',table('lrrrrr',r'Momentum & DR $\beta$ & DR iterations & IPM iterations & DR residual & Density difference',[
r'Signed & $10^6$ & 12800 & 21 & $9.41\cdot10^{-12}$ & $1.22\cdot10^{-7}$',
r'Nonnegative & $10^7$ & 105200 & 28 & $9.87\cdot10^{-11}$ & $2.29\cdot10^{-7}$'],r'Solver agreement for the diffuse pair at $M=63$, $N=64$. DR uses $b=1$ and relative-residual thresholds $10^{-11}$ (signed) and $10^{-10}$ (nonnegative); IPM tolerances are $10^{-11}$. The density difference is $\max_j\|\bar\nu_{\rm DR}^j-\bar\nu_{\rm IPM}^j\|_{1,M}$ for the action-evaluation candidates defined in the text. For nonnegative momentum, $\max_{j,i}|\kappa_{{\rm DR},i}^j-\kappa_{{\rm IPM},i}^j|\le2.66\cdot10^{-8}$. Residuals are rounded upward; density differences are rounded to three significant digits.','tab:positive-agreement'),'Tabulate sign-constraint solver counts and agreement')
span('The maximum over time of the DR--IPM discrete $L^1$ density difference is','\\Cref{fig:positive-diffusivity} shows',r'''The solvers agree closely for both signs of momentum (\cref{tab:positive-agreement}).
''','Remove solver-agreement numeric repetition')
# Baseline cost method details belong in a self-contained table caption.
span('\\Cref{tab:timing,fig:flowcost} compare iteration counts','\\begin{table}',r'''\Cref{tab:timing,fig:flowcost} compare complete baseline trajectories under the implemented stopping rules.
One DR iteration applies the proximal map and affine projection; one IPM iteration contains a conic Newton factorization.
The iteration counts therefore measure different work.

''','Replace long timing-method introduction with caption specifications')
replace('The count conventions and timing ranges are given in \\cref{fig:flowcost}.\nInterval validation is excluded.}',r'''The data are \eqref{eq:flowdata}, with $M=128$, $\varepsilon=10^{-3}$, one thread on one Intel i9-13950HX performance core, and five alternating runs per method. IPM counts only iterations from the density retained at each time step: there are 49 calls for $p=16,4$ and 48 for $p=8,2$; times include all calls. Times include initialization and, for IPM, matrix assembly, density normalization, \eqref{eq:elimination}, and floating-point acceptance-gap evaluation. Separate dual optimization and interval validation are excluded; validation adds approximately 5.4 seconds per IPM trajectory. DR stops at relative update norm $10^{-13}$. IPM uses tolerances $10^{-12}$ and acceptance gap $10^{-14}$ with the fallback in \cref{app:records}. The stopping rules are not a common error tolerance; \cref{sec:flowtests} gives the attained accuracy.}''','Make baseline timing caption self-contained')
span('IPM has the smallest median elapsed time for each exponent.','\\paragraph{Finer entropic profiles.}',r'''IPM is faster for each baseline exponent under these stopping rules (\cref{tab:timing}).
The records compare complete trajectories and do not contain intermediate objective histories.

'''+table('rrrrr',r'$\varepsilon$ & Maximum input contrast & IPM iterations & Seconds & Maximum $\eta$',[
 f'$10^{{{int(round(math.log10(v["eps"])))}}}$ & {sci(v["max_contrast_input"])} & {v["iterations_total"]} & {v["wall"]:.2f} & {sci(v["gap_ub_max"],True)}'
 for k,v in load(pub/'jko_chain_check_contrast.json').items() if k in ['m16_eps1e-05_new','m16_eps1e-06_new','m16_eps1e-07_new','m16_eps1e-08_new']],r'IPM contrast test for \eqref{eq:flowdata}, at $p=16$, $M=128$, with the baseline 48-step time grid. Input contrast is $\max_{1\le k\le48}(\max_i\nu_i^{k-1}/\min_i\nu_i^{k-1})$. Each time is one recorded complete-trajectory run, excluding interval validation. The last column bounds the gap of every retained step by outward-rounded interval evaluation; its displayed bounds are rounded upward. Counts include the retained solves. All steps have status \texttt{Solved}.','tab:flowcontrast')+table('rrr',r'$\varepsilon$ & DR iterations & Maximum DR--IPM $L^1$ difference',[
 f'$10^{{{int(round(math.log10(float(k[3:]))))}}}$ & {v["drs"]["iterations_total"]} & {sci(v["drs"]["l1_diff_vs_clarabel_max"])}' for k,v in load(pub/'jko_chain_check_nk.json').items()],r'DR check of the two contrast-test trajectories at $p=16$, $M=128$, on the same 48-step time grid as \cref{tab:flowcontrast}. The difference is $\max_k\|\nu_{\rm DR}^k-\nu_{\rm IPM}^k\|_{1,M}$ at saved time levels. The IPM candidates match those in the contrast test; these independent DR runs are not part of the five-run baseline timing benchmark.','tab:flowcontrastdr')+table('rrrl',r'$M$ & IPM iterations & Solver seconds & Status',[
 '128 & 32 & 0.033 & Solved','256 & 53 & 0.33 & Solved','512 & 51 & 2.5 & Solved','1024 & 60 & 29 & Solved','2048 & 79 & 374 & AlmostSolved'],r'Spatial-size test for the first entropic step of the $p=16$, $\varepsilon=10^{-3}$ baseline problem, with $\tau=10^{-6}$. Each row is one saved IPM run; seconds are the solver-reported solve time, excluding setup, matrix assembly, and separate interval validation. Each run uses QDLDL on one thread. These are fixed-step costs, not trajectory times. The $M=2048$ result has only a floating-point gap check.','tab:flowgridsize')+r'''On the tested moderate grid, IPM handles the increased contrast with little change in work, while DR requires more iterations (\cref{tab:flowcontrast,tab:flowcontrastdr}).
Larger spatial grids make the dense IPM factorization expensive (\cref{tab:flowgridsize}).
These results support using IPM for the moderate-grid minimum-density study; they do not establish a cost bound independent of grid size or contrast.


''','Tabulate contrast and grid-size costs; retain short evidence-based conclusions')
span('To display the evolution before and after the density minimum is attained','\\begin{figure}',r'''\Cref{fig:flowfine} resolves the decrease and subsequent recovery of the density minimum on a finer space--time grid.
Since both grids change, this is a profile comparison rather than an isolated discretization-error test.

''','Move fine entropic run diagnostics to its figure caption')
# Extend that caption with precise run and quality metadata, already established in the old text.
replace('\\caption{Finer entropic profiles for $p=16$, $M=1024$, and 384 DR time steps.',r'\caption{Finer entropic profiles for $p=16$, $\varepsilon=10^{-3}$, $M=1024$, and 384 DR time steps. Positive times are geometrically spaced from $10^{-6}$ to $10^{-2}$; all 385 densities are saved. The relative minimum is $0.2213$ at $t\simeq3.60\cdot10^{-5}$. The largest floating-point step gap and mass error are $1.8\cdot10^{-15}$ and $4.5\cdot10^{-16}$; the largest iteration count is 982, below the cap of 50000. The run uses the reference rounded Fourier operator.','Identify fine entropic profiles and their diagnostic scope in the caption')
# Time-grid definition table, refinement conclusions, and no speculative extrapolation.
span('We fix $p=16$ and $M=128$, and compare four grids','\\begin{table}',r'''We fix $p=16$, $M=128$, and compare the baseline grid with the three refinements in \cref{tab:dipgrids}, up to $t=2\cdot10^{-4}$.

'''+table('lrrr',r'Grid & First positive time & Consecutive-time ratio & Steps',[
r'Fine 1 & $10^{-8}$ & $10^{1/47}$ & 204',r'Fine 2 & $10^{-9}$ & $10^{1/94}$ & 500',r'Fine 3 & $10^{-10}$ & $10^{1/188}$ & 1186'],r'Time grids for the minimum-density refinement test. Each grid starts at zero, then uses geometric positive times. The counts are the saved numbers of steps through the end of the test interval. The baseline uses \eqref{eq:flowtimes}, restricted to this interval. Both the first step and the later steps change under refinement.','tab:dipgrids'),'Tabulate time-grid settings')
# Correct reference name if baseline equation differs: use stable section rather than an unverified equation label.
s=s.replace('The baseline uses \\eqref{eq:flowtimes}, restricted to this interval.','The baseline uses the time grid in \\cref{sec:flowtests}, restricted to this interval.')
span('\\Cref{tab:dip} shows smaller relative minima','A decrease of $\\varepsilon$ changes',r'''Time refinement reveals a larger decrease of the minimum and removes the nonmonotone baseline dependence on $\varepsilon$ (\cref{tab:dip}).
Doubling $M$ on the baseline time grid leaves the three displayed digits unchanged, suggesting that time resolution is the main limitation there.
This comparison does not certify spatial accuracy on the refined time grids.

''','Remove numerical extrapolation and retain the supported refinement conclusion')
replace('For zero orders $4,8,16$, the measured exponents are approximately $0.99,0.49,0.28$.\nThe scaling predicts $1,1/2,1/4$.\nThis agreement supports the scale but does not prove convergence of rescaled solutions.',table('rrr',r'Zero order $2r$ & Measured exponent & Predicted $2/r$',[
'4 & .99 & 1','8 & .49 & $1/2$','16 & .28 & $1/4$'],r'Power-law exponent of the recorded dip time as the floor $\delta$ decreases in the initial data \eqref{eq:isolated}. The measured exponents are fitted numerical estimates; the predicted exponent follows from \eqref{eq:inner} if the rescaled dip time remains of order one.','tab:dipscaling')+r'The measured dip times support the predicted scale (\cref{tab:dipscaling}); convergence of the rescaled solutions is not established.','Tabulate scaling exponents')
span('At $R=8$, twice the spatial resolution gives','\\subsection{Accuracy at the smallest entries}',table('rrr',r'Order $2r$ & Baseline time grid & Finer time grid',[
'4 & .8040 & .8033','8 & .2800 & .2737'],r'Time sensitivity of the rescaled relative minimum at $R=8$. The baseline uses 328 steps with first positive time $10^{-6}$; the finer grid uses 843 steps starting at $10^{-7}$. Doubling the baseline spatial resolution leaves the displayed baseline values unchanged. All entries are computed values, not certified limiting constants.','tab:innertime')+r'''Time error remains visible, especially for order 8 (\cref{tab:innertime}).
The finite-grid values in \cref{tab:inner} suggest positive local limits for the lower orders, but do not establish their existence, positivity, or dependence on the order.

''','Tabulate inner time refinement and remove repeated candidate-limit estimates')
span('In the retained checks, the log difference at the minimum ranges','A rigorous positive lower bound',table('lrrrr',r'Runs & $R$ & Relative minimum & Log difference & Failed gap tests',[
r'Retained checks & -- & -- & $10^{-8}$ to $3\cdot10^{-4}$ & 0',
r'Order 12 & 8 & .0132 & .03 & --',r'Order 16 & 4 & .0038 & .02 & --',r'Order 16 & 5 & -- & -- & 89'],r'Acceptance diagnostics for the rescaled computations. The log difference is $|\log(\nu_i/w_i(\chi))|$ at a minimum-density node, using \eqref{eq:gibbs}; the retained-check row gives the observed range. The last three runs are excluded from \cref{tab:inner}. The two displayed rejected minima have mass-normalized entries of order $10^{-12}$. Dashes mark diagnostics not reported here.','tab:innerchecks')+r'''The rejected high-order runs fail the density-representation or gap checks (\cref{tab:innerchecks}).
The higher-order limits therefore remain unresolved.

''','Tabulate rejected-run diagnostics')
replace('Independent IPM paths agree with the DR densities on the reference grid to less than $1.5\\cdot10^{-7}$ in discrete $L^1$ at each computed time.',r'Independent IPM and DR paths agree closely on the reference grid (\cref{tab:pathchecks}).','Avoid restating path-table numbers in the conclusion')
# Appendix numerical experiment also gets a full table instead of an aggregate numerical comparison.
replace('Eleven reach relative residual $r_\\ell<10^{-13}$.\nThe run with $M=31$, $\\beta=10^4$, and $b=0.1$ reaches the limit of 200000 iterations.',r'\Cref{tab:spectralchecks} records the attained stopping condition and the two factors for every run.','Reference the spectral-check table for stopping outcomes')
spec=load(r/'dr-ipm-evidence/data/spectral_comparison_check.json')['checks']
rows=[]
for row in spec:
 rows.append(f'{row["M"]} & $10^{{{int(math.log10(row["beta"]))}}}$ & {row["b"]:g} & {row["predicted"]:.7f} & {row["observed"]:.7f} & '+sci(row['difference'],True)+' & '+('Residual' if row['stopped_at_residual'] else 'Iteration cap'))
span('A factor near one means that little residual reduction','\\section{The weighted projection',r'''The filtered spectral factors track the measured late residual decay (\cref{tab:spectralchecks}).
The eigenvalue cutoff and finite fitting interval prevent interpreting this agreement as a convergence-rate bound.

'''+table('rrrrrrl',r'$M$ & $\beta$ & $b$ & $\widehat\rho_{\rm spec}$ & $\widehat\rho_{\rm obs}$ & Difference & Stop',rows,r'Numerical linearized-DR check for the peaked pair, with $N=16$. Factors use the eigenvalue cutoff and residual interval defined above. Differences are absolute and rounded upward. “Residual” means $r_\ell<10^{-13}$; the remaining run stops at 200000 iterations. The spectral cutoff can remove a contracting mode close to one.','tab:spectralchecks'),'Tabulate every local contraction-factor comparison')
gridrows=load(pub/'jko_scaling_new.json')['rows']
assert [(x['M'],x['iterations']) for x in gridrows if x.get('case')=='first' and x.get('variant_index')==0]==[(128,32),(256,53),(512,51),(1024,60),(2048,79)]
# Tighten a few other numerical comparisons that do not warrant new tables.
replace('The largest density change in the eleven checked runs is less than $9.1\\cdot10^{-14}$.\nThe endpoint normalization changes any entry by less than $1.6\\cdot10^{-15}$.\n','', 'Move normalization magnitudes into the validation caption')
replace('Independent checks of eleven IPM geodesics.','Independent checks of eleven IPM geodesics. The action-evaluation normalization changes any saved density entry by less than $9.1\\cdot10^{-14}$ and any endpoint entry by less than $1.6\\cdot10^{-15}$.','Include normalization diagnostic in the relevant caption')
replace('Fourth-order minima decrease to approximately 0.8 of their initial value.\nEighth-order and sixteenth-order minima decrease further as $\\delta$ decreases.',r'Higher-order minima decrease below their initial values, with deeper decreases as the positive floor is reduced.','Remove a survey value repeated in the rescaled discussion')
replace('The solvers agree closely for both signs of momentum','The solvers agree closely with and without nonnegative momentum','Clarify the signed versus nonnegative momentum comparison')
replace('First recorded attainment of $\\eta(V)\\le10^{-8}$ in the geodesic benchmark','Recorded times with $\\eta(V)\\le10^{-8}$ in the geodesic benchmark','Distinguish recorded run times from exact threshold crossing')
replace('The fixed-budget parameter sweep shows that intermediate momentum weights outperform both small and very large weights.\nThe preferred weight depends on the endpoint pair and target action accuracy.','The fixed-budget parameter sweep favors intermediate values of $\\beta$.\nThe preferred $\\beta$ depends on the endpoint pair and target action accuracy.','Name beta explicitly in the conclusion')
# Save permanent writing rule in the project instructions.
ag=(p/'before-agents.md').read_text();needle='## Files and continuity'
rule='- Report experimental numerical comparisons in tables with clear, self-contained captions. Keep the nearby text to the question, essential definitions and settings, and short conclusions supported by the tables. Do not narrate table rows, repeat lists of numbers in prose, or add speculative numerical extrapolations without a clear need. Preserve the distinction between solver agreement, optimization bounds, and discretization evidence.\n\n'
assert needle in ag
(p/'AGENTS.md').write_text(ag.replace(needle,rule+needle))
(p/'numerical_part_dr_ipm.tex').write_text(s)
(p/'changes.diff').write_text(''.join(difflib.unified_diff((p/'before.tex').read_text().splitlines(True),s.splitlines(True),fromfile='before.tex',tofile='numerical_part_dr_ipm.tex')))
(p/'changes.json').write_text(json.dumps({'scope':'Numerical exposition throughout the report','edits':edits,'new_solver_runs':0,'source_records':sources},indent=2)+'\n')
print('Edits:',len(edits),'Tables:',s.count('\\begin{table}'))
