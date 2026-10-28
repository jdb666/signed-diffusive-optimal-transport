from pathlib import Path
import re,json,hashlib
ROOT=Path(__file__).resolve().parents[2]  # the paper folder
WORK=Path('/home/benamou/Documents/Codex/2026-10-05/dp-x20/work/merged_20261026')  # the originating Codex workspace; not in this repository
a=(ROOT/'numerical_part_dr_ipm.tex').read_text()
g=(ROOT/'merged-evidence/sources/ProofGeodesicConvergence.tex').read_text()
j=(ROOT/'merged-evidence/sources/ProofJKO.tex').read_text()
# Namespace every imported reference, preserving cross-references within each source.
def prefix(s,p):
 labels=set(re.findall(r'\\label\{([^}]+)\}',s))
 for label in sorted(labels,key=len,reverse=True):
  s=s.replace('{'+label+'}','{'+p+label+'}')
  s=s.replace('{'+label+',','{'+p+label+',').replace(','+label+'}',','+p+label+'}').replace(','+label+',',','+p+label+',')
 return s

def block(s,env,at=0):
 start=s.index('\\begin{'+env+'}',at)
 end=s.index('\\end{'+env+'}',start)+len('\\end{'+env+'}')
 return s[start:end],start,end

# Continuous actions carry a c subscript; L remains the numerical grid operator.
g=g.replace(r'\alpha,\beta',r'\alpha,\eta').replace(r'\alpha-\beta',r'\alpha-\eta').replace(r'P_s\beta',r'P_s\eta')
g=prefix(g,'geo:')
g=g.replace('\\A','\\Ac').replace('\\E_L','\\mathsf G_{\\Lc}')
g=g.replace('\\mathcal F_N','\\mathcal J_{\\mathrm g,N}').replace('\\mathcal F','\\mathcal J_{\\mathrm g}')
g=g.replace('\\E_{L,N}','\\mathsf G_{\\Lc,N}')
g=re.sub(r'(?<![A-Za-z\\])L(?![A-Za-z])',r'\\Lc',g)
g=re.sub(r'(?<![A-Za-z\\:-])M(?![A-Za-z])',r'\\mathsf W',g)
g=g.replace('\\beta','\\alpha_*').replace('\\tau','\\delta')
g=g.replace(r'^\alpha_*',r'^{\alpha_*}')
g=re.sub(r'(?<![A-Za-z\\])L(?=[mP])',r'\\Lc ',g)
g=g.replace(r'\nu_N',r'\mu_h').replace(r'\nu',r'\mu_h').replace('p(k)',r'\mathfrak p(k)').replace('p(-k)',r'\mathfrak p(-k)').replace('p(0)',r'\mathfrak p(0)')
g=g.replace('\\gamma^','\\zeta^')
g=g.replace('label=\\textup{(H\\arabic*)},ref=H\\arabic*','label=\\textup{(G\\arabic*)},ref=G\\arabic*')
# Retain theorem statements in B1 and place detailed arguments in Appendix J.
start=g.index('Let \\(\\T=')
end=g.index('\\subsection{Regularization and endpoint connectors}')
gmain=g[start:end]
gmain=gmain.replace('It is useful to distinguish this curve from its associated space--time\nmeasures','The associated space--time measures are')
gmain=gmain.replace('measures on \\(\\T\\).  For a finite positive measure', 'measures on \\(\\T\\), and \\(\\M(\\T)\\) the finite signed measures, with total variation denoted by $|m|$. For a finite positive measure')
gmain=gmain.replace('Thus \\(R\\) is a positive measure', 'Here $B_t=\\{x:(t,x)\\in B\\}$. Thus \\(R\\) is a positive measure')
lemma,ls,le=block(gmain,'lemma')
proof,ps,pe=block(gmain,'proof',le)
gmain=gmain[:ls]+gmain[pe:]
# Keep only the signed diffusive connection here; the Wasserstein model is already introduced.
rs=gmain.index('\\begin{remark}[The two principal examples]')
re_=gmain.index('\\end{remark}',rs)+len('\\end{remark}')
gmain=gmain[:rs]+r'''For $\Lc=\partial_{xx}$, the signed diffusive transport distance is normalized by
\begin{equation}\label{geo:eq:distance}
 \mathsf D(\mu^0,\mu^1)^2=2\mathsf G_{\Lc}(\mu^0,\mu^1).
\end{equation}
The factor $1/2$ in $\Ac$ is the same as in the grid action $\A$ of Part~A.
The field $m_t$ is a momentum per unit time. The discrete momentum below is integrated over a time cell.
''' + gmain[re_:]
gth,ts,te=block(g,'theorem')
gth=gth.replace('[Time-semidiscrete convergence]','[Geodesic time limit]')
gth=gth.replace(r'\(\mathcal J_{\mathrm g,N}\) \(\Gamma\)-converges to \(\mathcal J_{\mathrm g}\) on',r'the family \(\mathcal J_{\mathrm g,N}\) is equicoercive and \(\Gamma\)-converges to \(\mathcal J_{\mathrm g}\) on').replace(r'\(\mathcal X\).  The family is equicoercive, and',r'\(\mathcal X\). Its minimum values satisfy')
gproof,gps,gpe=block(g,'proof',te)
heat,hs,he=block(g,'proposition',gpe)
hproof,hps,hpe=block(g,'proof',he)
regularization=g[g.index('\\subsection{Regularization and endpoint connectors}'):g.index('\\subsection{The \\texorpdfstring')]
partb1=r'''\section{Convergence of geodesics}\label{sec:merged-geodesics}
The midpoint action in Part~A also defines a time discretization before any spatial grid is introduced.
Its convergence must account for singular endpoint measures and possible zero densities along the path.
The theorem below identifies the limiting minimum action and the cluster points of minimizing paths.

\subsection{Continuous action and midpoint discretization}
''' + gmain + r'''
\subsection{Convergence of actions and minimizing paths}
''' + gth + '\n' + heat + r'''
The detailed proofs are in \cref{app:merged-geodesics}.
No positive density lower bound is imposed in this geodesic theorem.
It gives uniform weak convergence of subsequences of paths and convergence of minimum actions, with no quantitative rate.
These conclusions do not imply pointwise convergence of density minima or diffusivity.

\begin{remark}[Spatial discretization]
The Fourier-grid problems in Part~A discretize space as well as time.
The theorem above leaves space continuous. Its application to a joint limit $h,\Delta x\to0$ requires spatial compactness and consistency estimates for that grid scheme.
\end{remark}
'''
appg=r'''\section{Proof of geodesic time convergence}\label{app:merged-geodesics}
The liminf argument uses weak compactness and lower semicontinuity of the perspective action.
The recovery sequence smooths the interior path and reconnects it to the prescribed endpoints with heat-semigroup paths.
This construction preserves the endpoints even when they are singular measures.

\subsection{Measure action and lower semicontinuity}
''' + lemma+'\n'+proof+'\n'+regularization+r'''
\subsection{Proof of \texorpdfstring{\cref{geo:thm:time-discrete-convergence}}{the convergence theorem}}
''' + gproof + r'''
\subsection{The periodic heat operator}
''' + hproof

# Reconcile the JKO action with A_c = 1/2 integral |dm/dnu|^2.
j=j.replace('\\Acal(\\nu,M)^{1/2}',r'\bigl(2\Ac(\nu,M)\bigr)^{1/2}')
j=j.replace(r'\frac12\Acal(\nu,M)',r'\Ac(\nu,M)')
j=j.replace(r'\Acal(\rho_n\dd x,M_n)',r'2\Ac(\rho_n\dd x,M_n)')
j=j.replace(r':=\inf\bigl\{\Acal(\nu,M):',r':=2\inf\bigl\{\Ac(\nu,M):')
j=j.replace(r'\displaystyle \int_{\Torus}|m|^2\dd\nu,',r'\displaystyle \frac12\int_{\Torus}|m|^2\dd\nu,')
j=j.replace(r'\left\{2\int_{\Torus}B:\dd M',r'\left\{\int_{\Torus}B:\dd M')
j=j.replace(r'-\int_{\Torus}|B|^2\dd\nu',r'-\frac12\int_{\Torus}|B|^2\dd\nu')
j=j.replace(r'\mathbb D^2(\mu_0,\mu_1)',r'\mathsf D^2(\mu_0,\mu_1)')
j=j.replace(r'\int_0^1\Acal(\rho_s\dd x,M_s)',r'2\int_0^1\Ac(\rho_s\dd x,M_s)')
j=j.replace('\\Acal','\\Ac').replace('\\Fcal','\\Ec')
j=re.sub(r'(?<![A-Za-z\\:-])M(?![A-Za-z])',r'\\mathsf m',j)
j=j.replace('\\item[(H1)]',r'\item[\textup{(E1)}]').replace('\\item[(H2)]',r'\item[\textup{(E2)}]').replace('\\item[(H3)]',r'\item[\textup{(E3)}]')
j=j.replace('(H1)--(H3)','(E1)--(E3)').replace('\\tag{F}','\\tag{P}')
j=j.replace(r'\nu',r'\sigma')
j=prefix(j,'jko:')
j=j.replace(r'We work on the flat torus $\Torus$, normalized so that $|\Torus|=1$.',r'Let $d\ge1$ and $\Torus=(\R/\mathbb Z)^d$, with normalized Lebesgue measure. We identify a density $\rho$ with the probability measure $\rho\,\dd x$ when it appears in a transport cost.')
j=j.replace('Exact metric JKO versus the two-slice scheme','Arrival-weighted step and metric JKO')
j=j.replace(r'|m|^2\dd\sigma',r'|v|^2\dd\sigma').replace(r'\mathsf m=m\sigma',r'\mathsf m=v\sigma').replace(r'm\in L^2',r'v\in L^2')
j=j.replace(r'\int_{\Torus}m:',r'\int_{\Torus}v:').replace(r'\int m:',r'\int v:').replace(r'forces $m=',r'forces $v=')
j=j.replace('The norm $|\\mathsf m|$ and the product $\\mathsf m:N$ are the Frobenius norm and product.',
'The norm $|\\mathsf m|$ and the product $\\mathsf m:N$ are the Frobenius norm and product.\n')
j=j.replace('The equality in the constraint is distributional.  Notice that', 'The equality in the constraint is distributional. The factor $2$ in this cost cancels the $1/2$ in $\\Ac$. Thus the one-step objective below has the same action normalization as \\eqref{eq:step}.\nThe cost')
j=j.replace('The cost\n$\\mathsf D_{\\fr}$ is generally asymmetric:', '$\\mathsf D_{\\fr}$ is generally asymmetric:')
# Avoid a second definition of the scalar DLSS equation.
one=r'''In one dimension this is
\[
  \partial_t\rho=-\partial_{xx}
  \bigl(\rho\,\partial_{xx}\log\rho\bigr).
\]'''
assert one in j
j=j.replace(one,'In one dimension this is \\eqref{eq:dlss}.')
mainj=j[j.index('Let $d'):j.index('\\subsection{The frozen cost and its first variation}')]
mainj=mainj.replace('So do the\nstandard power energies with exponent $m>1$, after a harmless normalization.','')
formal_start=mainj.index('Formally, in arbitrary dimension,')
formal_end=mainj.index('\\end{corollary}',formal_start)
mainj=mainj[:formal_start]+mainj[formal_end:]
# Use short internal headings for the two distinct ingredients of B2.
mainj=mainj.replace('We consider energies of the form',r'\subsection{Energy, time step and positivity assumption}'+'\nWe consider energies of the form')
mainj=mainj.replace('\\begin{theorem}[Continuous-space time-step limit]',r'\subsection{Limit equation and convergence}'+'\n'+r'\begin{theorem}[Continuous-space time-step limit]')
remarks=j[j.index('\\begin{remark}[Arrival-weighted step'):]
remarks=remarks.replace('The present proof\nestablishes consistency and convergence of this frozen scheme directly.', 'The theorem establishes convergence of this arrival-weighted scheme directly.')
partb2=r'''\section{Convergence of the modified JKO scheme}\label{sec:merged-jko}
The entropic step in Part~A freezes the action weight at the new density.
We analyze its continuous-space counterpart and retain a general energy to identify the limiting equation.
For the entropy used in the computations, the equation is DLSS.
The convergence statement is conditional on a density lower bound uniform in the time step.

\subsection{Arrival-weighted action}
''' + mainj + r'''
The proof in \cref{app:merged-jko} first obtains an action estimate and a quadratic Euler-equation defect that vanishes with $\tau$.
The positive lower bound converts the action estimate into an unweighted $H^2$ bound for the potential.
The Euler equation then gives strong compactness of the densities, which identifies the nonlinear limiting flux.
The theorem gives no convergence rate and does not establish its positivity assumption.

''' + remarks
appj=r'''\section{Proof of the modified JKO limit}\label{app:merged-jko}
Throughout this appendix, the energy assumptions \textup{(E1)--(E3)} and the positivity condition \eqref{jko:eq:floor} are those of \cref{sec:merged-jko}.
''' + j[j.index('\\subsection{The frozen cost and its first variation}'):j.index('\\subsection{What this theorem does and does not prove}')]

# Main document: retain all numerical bodies and appendices; update framing and numbering.
preamble=a[:a.index('\\begin{document}')]
preamble=preamble.replace('\\usepackage{booktabs,array,needspace,longtable}', '\\usepackage{booktabs,array,needspace,longtable,enumitem,etoolbox}')
preamble=preamble.replace(r'\title{Douglas--Rachford and interior-point methods\\for signed diffusive geodesics and entropic evolution}',r'\title{Metric applications of signed diffusive transport distance:\\geodesics and entropic evolution}')
preamble+=r'''
\theoremstyle{plain}
\newtheorem{theorem}[proposition]{Theorem}
\newtheorem{corollary}[proposition]{Corollary}
\theoremstyle{definition}
\newtheorem{definition}[proposition]{Definition}
\newcommand{\Ac}{\mathcal A_{\mathrm c}}
\newcommand{\Ec}{\mathcal E_{\mathrm c}}
\newcommand{\Lc}{\mathcal L}
\newcommand{\Pp}{\mathcal P}
\newcommand{\M}{\mathcal M}
\newcommand{\Pcal}{\mathcal P}
\newcommand{\Mcal}{\mathcal M}
\newcommand{\Torus}{\mathbb T^d}
\newcommand{\dd}{\mathrm d}
\newcommand{\fr}{\mathrm{fr}}
\newcommand{\weakto}{\rightharpoonup}
\newcommand{\DivDiv}{\operatorname{div}\operatorname{Div}}
\renewcommand{\thepart}{\Alph{part}}
\renewcommand{\thesection}{\Alph{part}\arabic{section}}
\renewcommand{\theHsection}{\Alph{part}.\arabic{section}}
\newcommand{\mainpart}[1]{\clearpage\setcounter{section}{0}\part{#1}}
\makeatletter
\patchcmd{\l@section}{1.5em}{2.5em}{}{\errmessage{TOC number-width patch failed}}
\renewcommand*\l@subsection{\@dottedtocline{2}{1.5em}{3.1em}}
\makeatother
\hypersetup{pdftitle={Metric applications of signed diffusive transport distance: geodesics and entropic evolution},pdfauthor={Aymeric Baradat, Jean-David Benamou, Francois-Xavier Vialard}}
'''
abstract=r'''\begin{abstract}
We study geodesics and entropic evolution associated with signed diffusive transport.
A quadratic perspective action couples density and momentum through a second-derivative conservation law.
On periodic grids, Douglas--Rachford splitting and conic interior-point methods solve the resulting convex problems.
Local spectral analysis guides the splitting parameters, and independent primal--dual bounds quantify optimization error.
In continuous space, the midpoint time-discrete geodesic action $\Gamma$-converges to the dynamic action; minimum values converge and cluster points of minimizing paths are geodesics.
For the modified Jordan--Kinderlehrer--Otto (JKO) scheme with the arrival density as action weight, a positive density lower bound uniform in the time step yields subsequential convergence to the associated fourth-order evolution equation.
Boltzmann entropy gives the Derrida--Lebowitz--Speer--Spohn equation.
Time-refinement experiments compare computed entropic trajectories with the evolution on each fixed spatial grid and track the density minimum.
The analysis and computations distinguish optimization accuracy, time discretization, and spatial approximation; no joint space--time convergence or uniform positivity theorem is asserted.
\end{abstract}
'''
disclosure=a[a.index('\\Needspace{9\\baselineskip}'):a.index('\\noindent\\textbf{Keywords:}')]
intro=r'''\noindent\textbf{Keywords:} signed diffusive transport; geodesics; $\Gamma$-convergence; entropic evolution; Douglas--Rachford splitting; primal--dual validation.\\
\textbf{Mathematics Subject Classification (2020):} 49J45; 65K10; 65M12; 90C25.

\clearpage
\section*{Introduction}\addcontentsline{toc}{section}{Introduction}
\linenumbers[1]
Signed diffusive transport connects probability densities through a second-derivative conservation law and a diffusion coefficient that may have either sign \cite{MRSS,MRSSdlss}.
Its dynamic formulation extends the action-based approach of Benamou and Brenier \cite{BB2000}.
The same action also defines variational time steps inspired by the Jordan--Kinderlehrer--Otto construction \cite{JKO98,AGS}.
We study the computation of geodesics and the convergence of an arrival-weighted entropic scheme.

Three distinct limits determine what the computations establish.
Solving a grid optimization problem accurately does not identify its limit as the time mesh is refined, and time convergence alone does not settle the spatial limit.
Part~A develops and validates the numerical methods.
Part~B treats continuous-space time convergence: the geodesic result permits singular endpoints, whereas the entropic result requires a uniform positive density lower bound.
Part~C tests time refinement on prescribed spatial grids and compares the observed minima with this assumption.

\begin{table}[htbp]
\centering\small
\begin{tabular}{@{}p{.23\linewidth}p{.69\linewidth}@{}}
\toprule
Notation & Meaning throughout the paper\\
\midrule
$M$, $\Delta x=1/M$ & Spatial node count and mesh size in the numerical problems.\\
$N$, $h=1/N$ & Number and length of geodesic time cells on $[0,1]$.\\
$\tau$, $T$ & Entropic evolution time step and observation horizon.\\
$L$, $\Lc$ & Grid Fourier operator and continuous spatial operator; $\Lc=\partial_{xx}$ for signed diffusive transport.\\
$\A$, $\Ac$ & Grid and measure actions, both with the normalization $1/2$.\\
$\E$, $\Ec$ & Grid entropy and continuous energy; $\Ec$ specializes to entropy when $V=W=0$ and $f=e$.\\
$\nu$; $\mu,\sigma$; $\rho$ & Grid density vector; probability measures; density with respect to Lebesgue measure.\\
\bottomrule
\end{tabular}
\caption{Notation linking the numerical and continuous formulations. Local algorithm parameters are defined in Part~A.}
\label{tab:merged-notation}
\end{table}

\clearpage\nolinenumbers
\setcounter{tocdepth}{2}
{\small\tableofcontents}
\clearpage\linenumbers
'''
bodya=a[a.index('\\section{Two discrete convex problems}'):a.index('\\appendix')]
bodya=bodya.replace('/home/benamou/BBD/antidiffusive-paper/numerical-rewrite/dr-ipm-evidence/figures/geodesic_colormaps.pdf','dr-ipm-evidence/figures/geodesic_colormaps.pdf')
bodya=bodya.replace('\\section{Conclusions and open questions}', '\\section{Numerical conclusions}')
bodya=bodya.replace('The reproduction package contains','The reproduction package for Part~A contains')
bodya=bodya.replace('The archive is a local reproduction package; no public repository identifier has been assigned.', 'The archive is a local reproduction package; no public repository identifier has been assigned. The additional time-refinement records for Part~C are described in \\cref{sec:merged-records}.')
bodya=bodya.replace('Neither this expansion nor fixed-step positivity controls the limit when the grid is refined and the density minimum tends to zero.', 'Neither this expansion nor fixed-step positivity controls the limit when the grid is refined and the density minimum tends to zero. The continuous-space limit under a uniform lower bound is stated in \\cref{sec:merged-jko}; \\cref{sec:merged-refinement} tests time refinement numerically.')
appendices=a[a.index('\\appendix')+len('\\appendix'):a.index('\\begin{thebibliography}')]
bib=a[a.index('\\begin{thebibliography}'):a.index('\\end{document}')]
partc=(WORK/'part_c.tex').read_text() if (WORK/'part_c.tex').exists() else r'''\section{Time refinement}\label{sec:merged-refinement}
\section{Reproducibility}\label{sec:merged-records}
'''
out=preamble+'\n\\begin{document}\n\\maketitle\n'+abstract+disclosure+intro+r'''\mainpart{Numerical methods and investigations}\label{part:numerical}
The numerical problems below approximate signed diffusive geodesics and arrival-weighted entropic evolution.
The solver analysis controls optimization on a prescribed grid; the time limits are treated separately in Part~B.

'''+bodya+r'''\mainpart{Time convergence}\label{part:convergence}
'''+partb1+'\n'+partb2+r'''\mainpart{Numerical study as the time step tends to zero}\label{part:time-study}
'''+partc+r'''\clearpage\part*{Appendices}\addcontentsline{toc}{part}{Appendices}
\appendix
\renewcommand{\theHsection}{appendix.\Alph{section}}
'''+appendices+'\n'+appg+'\n'+appj+'\n\\clearpage\n\\phantomsection\n\\addcontentsline{toc}{section}{References}\n'+bib+'\n\\end{document}\n'
# Resolve one source reference that was in a comma-separated list, and reject duplicates.
labels=re.findall(r'\\label(?:\[[^]]*\])?\{([^}]+)\}',out)
assert len(labels)==len(set(labels)),[x for x in labels if labels.count(x)>1]
(ROOT/'merged.tex').write_text(out)
(WORK/'merge-audit.json').write_text(json.dumps(dict(source_sha256=hashlib.sha256(a.encode()).hexdigest(),geodesic_sha256=hashlib.sha256((ROOT/'merged-evidence/sources/ProofGeodesicConvergence.tex').read_bytes()).hexdigest(),jko_sha256=hashlib.sha256((ROOT/'merged-evidence/sources/ProofJKO.tex').read_bytes()).hexdigest(),labels=len(labels),title='Metric applications of signed diffusive transport distance: geodesics and entropic evolution',new_source=str(ROOT/'merged.tex')),indent=2))
print('Written',ROOT/'merged.tex',len(out),'characters; unique labels',len(labels))
