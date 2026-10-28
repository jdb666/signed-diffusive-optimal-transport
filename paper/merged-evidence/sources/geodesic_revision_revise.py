from pathlib import Path
import json, hashlib

ROOT=Path(__file__).resolve().parents[2]  # the paper folder
W=Path(__file__).resolve().parent
source=ROOT/'merged.tex'
s=source.read_text()
assert s==(W/'before/merged.tex').read_text(), 'Source changed since backup; reconcile before editing.'
rows=json.loads((ROOT/'merged-evidence/geodesic-results/comparisons.json').read_text())
checks=json.loads((ROOT/'merged-evidence/geodesic-results/validation-summary.json').read_text())
assert len(rows)==20 and len(checks)==4
geo=(W/'geodesic_section.tex').read_text()
for tag,name in [('GENERATED_CONVERGENCE_TABLE','convergence-table.tex'),('GENERATED_VALIDATION_TABLE','validation-table.tex')]:
    geo=geo.replace('% '+tag,(ROOT/'merged-evidence/geodesic-results'/name).read_text().strip())
geo=geo.replace('% GEODESIC_CONCLUSIONS',(W/'geodesic_conclusions.tex').read_text().strip())

def replace(a,b):
    global s
    assert s.count(a)==1,(a[:100],s.count(a))
    s=s.replace(a,b,1)

replace('Time-refinement experiments compare computed entropic trajectories with the evolution on each fixed spatial grid and track the density minimum.',
        'At fixed spatial resolution, time-refinement experiments measure geodesic action and density-path differences, and compare modified JKO trajectories with the corresponding evolution equation on the grid.')
replace('Part~C tests time refinement on prescribed spatial grids and compares the observed minima with this assumption.',
        r'Part~C gives separate time-refinement studies for geodesics and modified JKO on prescribed spatial grids (\cref{sec:geo-time-study,sec:merged-refinement}).')
replace('These computed-path differences assess grid sensitivity; they are not certified discretization errors.',
        r'These computed-path differences assess grid sensitivity; they are not certified discretization errors. The systematic geodesic time-refinement study in \cref{sec:geo-time-study} extends this comparison to six time meshes on each of two spatial grids.')
replace(r'\mainpart{Numerical study as the time step tends to zero}\label{part:time-study}',
        r'''\mainpart{Numerical time convergence of geodesics and entropic evolution}\label{part:time-study}
The two problems have different time discretizations.
For geodesics, $h=1/N$ divides a path between two fixed endpoints on $[0,1]$.
For modified JKO, $\tau=T/n$ advances an initial density to a fixed final time $T$.
Each study fixes the spatial grid within a refinement series and reports optimization checks separately from time-mesh comparisons.
'''+geo)
replace(r'\section{Time-refinement protocol}\label{sec:merged-refinement}',
        r'\section{Modified JKO time convergence}\label{sec:merged-refinement}'+'\n'+r'\subsection{Initial data, time meshes and comparison evolution}')
replace('The present study tests the time approximation implemented in Part~A while holding the spatial operator fixed.',
        r'The present study refines the arrival-weighted entropic scheme \eqref{eq:step}, with the spatial operator, initial density and final time fixed in each series.')
replace(r'\section{Convergence at fixed spatial resolution}',r'\subsection{Trajectory differences and observed orders}')
replace(r'\section{Density minima and spatial sensitivity}',r'\subsection{Density minima and spatial sensitivity}')
a=s.index(r'\section{Evidence and remaining limits}\label{sec:merged-records}')
b=s.index(r'\clearpage\part*{Appendices}',a)
s=s[:a]+r'''\begin{remark}[Reproduction records]\label{sec:merged-records}
The local directory \nolinkurl{merged-evidence} contains both time-refinement studies, their solver snapshots, saved arrays, interval checks, and environment records.
The driver \nolinkurl{run_geodesic_refinement.py} records every geodesic candidate modification and tolerance repeat; \nolinkurl{run_time_refinement.py} records every modified JKO solver attempt and fallback.
The corresponding figure scripts generate the tables and plots from these records.
The continuous-space proof sources are retained in the same directory; Part~A retains the evidence described in \cref{app:records,app:notebooks}.
\end{remark}

'''+s[b:]
replace(r'The exact metric JKO step would contain $\mathbb D^2$.',r'The exact metric JKO step would contain $\mathsf D^2$.')
for text in ['The smooth-profile differences decrease at approximately first order',r'\begin{remark}[Relation to the positivity assumption]']:
    replace(text,'\\Needspace{8\\baselineskip}\n'+text)
assert '% GENERATED_' not in s and '% GEODESIC_CONCLUSIONS' not in s
source.write_text(s)
print(json.dumps(dict(source=str(source),new_geodesic_series=4,time_meshes_per_series=6,tighter_repeats=4,
                      source_sha256=hashlib.sha256(source.read_bytes()).hexdigest()),indent=2))
