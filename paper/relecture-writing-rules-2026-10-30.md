# Relecture de `merged.tex` selon `writing-rules.md`

30 octobre 2026. Manuscrit relu : `paper/merged.tex` du dépôt `signed-diffusive-optimal-transport`, version du
29 octobre (117 pages). Règles appliquées : `writing-rules.md` et la section « User's manuscript style requirements »
de `AGENTS.md`. Le texte n'a pas été modifié.

## Méthode

- **Relecture :** 14 relecteurs ont lu chacun une partie du texte, de la page de titre à la fin des annexes. Trois
  relectures transversales ont porté sur la notation et les termes, la structure et les affirmations, puis les
  nombres, tableaux et figures. Un critique de complétude a cherché ce qui avait été manqué.
- **Vérification :** chaque signalement a été vérifié par un second agent, chargé de le réfuter. Il devait aussi
  contrôler la correction proposée et le numéro de ligne du PDF.
- **Bilan :** sur 845 signalements, 92 ont été écartés et 753 retenus. Après fusion des doublons, il reste 628 points :
  107 majeurs et 521 mineurs.

## Comment lire ce rapport

- **PDF l.** est le numéro `lineno` du PDF actuel (`merged.pdf` du 29 octobre). **tex l.** est la ligne de `merged.tex`.
  « not found » signale un passage sans numéro de ligne dans le PDF : résumé, légendes de tableaux, algorithmes.
- **Majeur** : le lecteur peut mal comprendre la mathématique, une affirmation ou une quantité. **Mineur** : formulation
  ou style seulement.
- **Langue :** le problème et la correction proposée sont rédigés en anglais, comme l'article. La correction est soit un
  texte prêt à l'emploi, soit une action précise.
- **À relire avant usage :** les corrections proposées ont été contrôlées une fois, mais pas démontrées à nouveau.
  Relisez en particulier celles qui touchent un énoncé ou une démonstration.
- **Doublons :** deux points voisins peuvent encore concerner le même passage, vu sous deux angles.

## Problèmes récurrents

1. **Un même symbole pour plusieurs objets.** C'est la cause la plus fréquente des points majeurs.
   - $e$ désigne la densité d'entropie et l'erreur de Douglas–Rachford (PDF l. 160–166, 224).
   - $\rho$ désigne la densité et le rayon spectral (166–168).
   - $\eta$ désigne le facteur de taux, l'écart relatif d'action et la borne d'intervalle (390–396).
   - $\varepsilon$ désigne le poids de mélange $10^{-12}$ et le décalage des données initiales (404–407, 2017).
   - $D_\tau$ désigne la fonctionnelle duale et une différence de trajectoires (1047–1051).
   - $E_{M,N}$ (Partie A) est renommé $G_{M,N}$ (Partie C, 1002–1005).
   - Sont aussi concernés : $v$, $w$, $a$, $b$, $p$ (symbole de Fourier et exposant 16), $T$, $q^j$, $r_\ell$, $x/X$.
2. **Objets utilisés avant d'être définis, ou sous plusieurs noms.**
   - Le « candidat IPM » porte sept noms différents (467–474).
   - $V_{\rm up}$ et $D_{\rm lo}$ apparaissent dans le texte principal mais ne sont définis qu'en annexe (476–479).
   - $J_g$ et $J_{g,N}$ ne sont définis qu'en mots (877–881).
   - Autres cas : $z_\nu$ et $x_\nu$ (662–663), « relative update norm », $e_\kappa$, $\nu_N^j$.
3. **Énoncés et démonstrations, à examiner en priorité.**
   - **Prop. B.2 :** l'énoncé est une équivalence pour $\ell\ge\ell_0$. La démonstration ne traite qu'un sens, et
     n'explique pas comment la convergence $z^\ell\to z_*$ fournit $\ell_0$ (1401–1404).
   - **(G3) et Théorème B1.2 :** la proposition sur (G3) conclut que le Théorème B1.2 s'applique, sans rappeler (G1),
     (G2) et $G_L<\infty$ (889–891).
   - **Borne de Lipschitz :** elle est attribuée à la « stricte monotonie de $f'$ », alors qu'elle découle du théorème
     des accroissements finis et de $f''\ge m_{T,R}$ (2483–2484).
   - **Ordre des quantificateurs :** il est ambigu dans (P) (934–938) et dans l'extraction diagonale (2491–2495).
   - **(130) :** l'équation donne une convergence au sens des distributions sur $(0,T)$. K.6 l'emploie avec des
     fonctions test qui vont jusqu'à $t=0$ (2545–2546).
   - **$D$ :** elle est appelée distance sans preuve ni référence qu'elle est une métrique sur $\mathcal P(\mathbb T)$
     (846–847).
   - **Invariance d'amplitude :** elle est démontrée pour l'EDP, mais utilisée pour le pas discret (749–751).
   - **Écrêtage :** une déduction à son sujet n'est pas valide (tex l. 3706).
   - **Citations :** les Parties B1 et B2 ne contiennent aucune citation (820–987).
4. **Historique éditorial dans le texte principal.** On trouve « historical », « archived », « were revised »,
   « earlier kernel » (155–156, 440–445).
5. **Études numériques sans conclusion, ou avec une conclusion plus forte que les tableaux.**
   - Les zéros des sorties proximales (A4.6, 505–531) et le raffinement IPM (A4.5, 494–504) ne sont pas conclus.
   - « support the persistent sign separation » (570–572) affirme plus que ce que montrent les tableaux.
   - Le texte ne dit pas que $d$ n'a pas convergé en raffinement temporel (704–707).
   - DR et IPM sont comparés à cible égale, et non à précision atteinte égale (783–784).
   - L'étude C1 se termine sur ce qui n'est pas établi, sans dire ce qu'elle montre (1015–1029).
6. **Légendes incomplètes.** Les règles d'arrêt, les tolérances et les paramètres manquent dans plusieurs légendes,
   notamment celles des Tables 4, 13, 19, 21 et 28.
7. **Résumé et introduction.**
   - Le paragraphe du résumé sur les expériences ne donne aucun résultat observé.
   - L'introduction ne nomme ni Douglas–Rachford ni la méthode de points intérieurs, et n'énonce pas les théorèmes
     principaux (PDF l. 1–12).

## Répartition par section

| section | majeurs | total |
|---|---:|---:|
| Titre et résumé | 2 | 5 |
| Introduction | 2 | 7 |
| A1 Two discrete convex problems | 3 | 13 |
| A2 Douglas–Rachford splitting | 4 | 25 |
| A3 Interior-point methods and validation | 4 | 20 |
| A4 Signed diffusive geodesics: accuracy and profiles | 29 | 108 |
| A5 Entropic evolution: accuracy and density minima | 16 | 66 |
| A6 Numerical conclusions | 3 | 13 |
| B1 Convergence of geodesics | 3 | 13 |
| B2 Convergence of the modified JKO scheme | 4 | 18 |
| C1 Geodesic time convergence | 3 | 14 |
| C2 Modified JKO time convergence | 3 | 21 |
| Conclusions and space–time convergence | 1 | 7 |
| A Existence and positivity | 1 | 6 |
| B Proximal maps and DR convergence | 3 | 55 |
| C The weighted projection in Fourier coordinates | 0 | 4 |
| D DR spectrum at the uniform path | 5 | 22 |
| E Conic equivalence and dual error bounds | 0 | 13 |
| F Dual bounds for geodesics and rounded masses | 5 | 24 |
| G Rescaling near an isolated minimum | 0 | 2 |
| H Numerical conventions and source records | 2 | 16 |
| I Interactive notebooks and implementation algorithms | 5 | 63 |
| J Proof of geodesic time convergence | 2 | 39 |
| K Proof of the modified JKO limit | 7 | 54 |

## Répartition par règle (writing-rules.md)

| règle | points |
|---|---:|
| §1 Style de base | 191 |
| §3 Registre et formulation | 142 |
| §4 Définitions, notation, noms | 130 |
| §6 Mathématiques | 46 |
| §7 Résultats numériques, tableaux, figures | 35 |
| §5 Structure | 30 |
| AGENTS.md (règles propres au manuscrit) | 29 |
| §8 Affirmations et cohérence | 24 |
| §9 Références et données | 1 |

## Index des 107 points majeurs

Numéro du point (détail plus bas), ligne du PDF, début du problème.

- **1** — PDF l. not found (abstract, page 1) — The abstract paragraph on experiments says what is measured and what is not established, but gives no observed result.
- **2** — PDF l. not found (abstract) — In l.
- **6** — PDF l. 4-5 — The introduction (12 lines) does not name the numerical methods (Douglas--Rachford, interior-point), does not define 'arrival-weighted' before use in l.
- **7** — PDF l. 6-8 — The sentence announces three limits but does not name them.
- **13** — PDF l. 64-65 — Read with line 375, the sentence suggests that for constant $\kappa$ the sign of $\kappa$ determines the sign of the local density change.
- **14** — PDF l. 81-82 — "action weight" is a new term.
- **15** — PDF l. 90-92 — Lines 418--419 are self-contradictory as worded, precede Proposition A1.4, and "this distinction" has no antecedent.
- **26** — PDF l. 155-156 — Line 561 uses "the earlier fixed-iteration kernel used for the archived experiments" (editorial history) and does not state which reported results use the residual-checked solver and which u
- **27** — PDF l. 160-166 — The letter e already denotes the entropy density e(r) (tex l.
- **28** — PDF l. 166-168 — Table 1 declares ρ the density with respect to Lebesgue measure throughout the paper, and ρ has this meaning in (5), in Sec.
- **29** — PDF l. 224 — $e$ is the entropy density (line 393).
- **51** — PDF l. 301-307 — eta is introduced only implicitly in 'bounds the primal-dual gap by eta';
- **52** — PDF l. 304, 309-310 — Line 907 says each certificate concerns the problem with fixed nu^old, tau and L, while appendix lines 5765-5768 state that the entropic interval certificates concern the supplied rounded Fo
- **53** — PDF l. 320-339 — v is the √β-scaled momentum of the entropic DR (ll.
- **54** — PDF l. 338 — In (20), v_0^j=C(nu^{j+1}-nu^j) is the mean-zero part of the unscaled momentum m^j, whereas v^j=m^j/h in the preceding subsection;
- **71** — PDF l. 390-396 — η(V) in (21) is a relative geodesic action gap.
- **72** — PDF l. 404-407 — ε=10^{-12} is here the mixture weight of the action-evaluation path.
- **73** — PDF l. 416-417 — Algorithm I.7 takes the least-action candidate among: the clipped path;
- **74** — PDF l. Table 4 caption (after line 421, ~1038 of text file) — The caption does not identify which IPM run is reported when several tolerances meet $\eta(V)\le10^{-8}$, and it depends on the text ('specified above') for the timing conventions.
- **75** — PDF l. 427-433 — At line 1129, $D_{\rm ref}$ is redefined (final dual value of the timed IPM solve, not a separate run at $10^{-12}$) under the same symbol, 'final dual value' is ambiguous, 'Separate dual op
- **76** — PDF l. 440-445 — Lines 1173-1177 are written as revision history ('were revised', 'historical', 'archived', 'retroactively'), do not identify which figures and tables use the fixed-iteration scalar solver, a
- **77** — PDF l. 454-455 — Table 7 lists only beta=10^6 and 3*10^6, yet Fig.
- **78** — PDF l. 456-457 — 'The precision scale of the reference bound' is undefined and has no numerical value, and the values concerned are not named.
- **79** — PDF l. 458-463 — Section A4.4 finds b=3 fastest on the late residual interval for all three pairs, but the text does not say why the other DR experiments keep b=1, nor how this relates to the uniform-mode ra
- **80** — PDF l. 459-460 — The paper defines no fit ('fitted' appears only here and in the two captions).
- **81** — PDF l. 467, 473-474 — The object whose action is bounded and which is plotted and compared with DR is never defined in this section, and the section does not cite \cref{alg:geo-candidates}.
- **82** — PDF l. 475-479 — The main text does not say that every stored density array, endpoints included, is divided by its mean in exact arithmetic, so $E_{M,N}$ in the display refers to the normalized endpoints;
- **83** — PDF l. 476-479 — $V_{\rm up}$ and $D_{\rm lo}$ appear in the display but are defined only in \cref{app:geointerval};
- **84** — PDF l. 481-482 — No sentence states what Table 9 establishes.
- **85** — PDF l. 483-486 — 'Very small positive values' gives no number;
- **86** — PDF l. 494-504 — The subsection concludes only on the peaked pair under time refinement;
- **87** — PDF l. 498-499 — $\nu_N^j$ is undefined at this point and its subscript is read as a node index (\cref{sec:grid-notation});
- **88** — PDF l. 505-531 — The subsection asks whether the minimizer has vacuum (1547) but never states what Table 11 and Figs.
- **89** — PDF l. 514-516 — In \cref{sec:proximal-zeros} $q^j$ denotes the independent weight variable of $X^\ell$ (line 496), whereas line 348 defines $q^j:=(\nu^j+\nu^{j+1})/2$;
- **90** — PDF l. 519-525 — The paragraph states $\partial a(0,0)$ without saying what it is used for: it does not connect it to the zero branch of \eqref{eq:prox} that produces the exact zero weights of \cref{tab:zero
- **91** — PDF l. 534-535, 544-545 — (i) The nodes i_M and i_M+1 are adjacent by definition, so the transition width is 1/M by construction.
- **92** — PDF l. Table 12 caption (no line number; just before line 543, last column sentence) — e_kappa is defined only by 'the maximum DR--IPM diffusivity difference at these two nodes'.
- **93** — PDF l. 549-552 (text); Fig. 10 caption has no line number — In the Fig.
- **94** — PDF l. 561-574 — a is the action density (1) and b the proximal scale of Sec.
- **95** — PDF l. 570-572 — 'Support the persistent sign separation' is vague and stronger than Table 12, where min(kappa_L, -kappa_R) decreases from 0.0551 to 0.0457.
- **96** — PDF l. 594-597 — The paragraph does not state what \cref{fig:geofine} shows: no minimum density value or width on the two refined grids is given, nor whether the minima reach the mixture floor $10^{-12}$ of 
- **97** — PDF l. Table 13 caption, after line 589 (no line number) — The table does not identify 'Relative residual' with r_ell of Section A4.1.
- **98** — PDF l. 592-593 — Lemma F.1 assumes an abstract estimate with constants A_w and alpha_w and contains no h.
- **99** — PDF l. 625-627 — 'Outside the central region' is not defined, and 'the larger positive diffusivities' has no reference (larger than the signed solution, or than in the central region) and no value.
- **179** — PDF l. 645 — p(k)=-4π²k² is the Fourier symbol of L (l.
- **180** — PDF l. not found (caption of Fig. 13; text line 2135 of the PDF dump) — The caption uses 'recorded dip' before the dip time t_dip is defined in eq:dip (line 2797), without saying which quantity attains its minimum.
- **181** — PDF l. 662-663 — The symbols $z_\nu$ and $x_\nu$ are used without definition or reference (they are defined in the appendix algorithms I.9-I.10), 'normal component' and 'dual trial vector' are undefined labe
- **182** — PDF l. 663-665 — The stopping procedure behind Table 18 (DR interval check every 25 updates, acceptance at gap bound <=1e-9;
- **183** — PDF l. Table 19 caption (no lineno), pdf text line ~2214; text 675 — Table 19 compares DR stopped at relative update norm 1e-13 with IPM stopped at gap 1e-14, and the attained DR optimization gap is not reported, so the accuracy at which the timings are compa
- **184** — PDF l. 675 (text); Table 19 caption (no lineno) — The caption of Table 19 says 'DR stops at relative update norm $10^{-13}$' without the criterion of \cref{alg:jko-dr}, which is $\|Y-X\|_2\le\varepsilon_{\rm DR}\|Z\|_2$.
- **185** — PDF l. not found (Table 19 caption, no lineno; text near the line 'DR stops at relative update norm 10-13') — The caption of Table 19 says 'relative update norm' without defining it.
- **186** — PDF l. 679-681 (text); Table 21 caption (no lineno) — The caption of Table 21 gives neither the DR stopping rule and tolerance, nor beta and omega, nor whether 'DR iterations' are totals over the 48 steps, although the text at l.2707 compares t
- **187** — PDF l. Table 21 caption (no lineno), pdf text line 2266 — The caption and text of Table 21 do not state the DR stopping rule, proximal kernel and parameters for these runs, so the DR counts cannot be compared with Table 19.
- **188** — PDF l. 704-707 — The conclusion does not say that d has not converged under time refinement.
- **189** — PDF l. 722-724 — Part C calls the additive constant delta of (28) a 'floor', the same word as the uniform lower bound (P) of Part B (ll.
- **190** — PDF l. 727-740 — The rescaling (29)-(30) reuses letters that already name DR objects in Part A: T is the linearized DR matrix (10) and, by Table 1, the observation horizon (also ll.
- **191** — PDF l. 746-751 and Table 28 caption (after line 752) — The rescaled computations are incompletely specified: the solver, the node count per circle of length $R$, the discrete operator on that circle, the last time and ratio of the 328-step grid,
- **192** — PDF l. 749-751 — Appendix G proves amplitude invariance for the PDE (5).
- **193** — PDF l. 2539 of pdf text, Table 28 header (no lineno) — The caption of Table 28 omits the numerical thresholds for 'failed gap tests' and 'large discrepancies' (Table 30 shows retained runs at most $3\cdot10^{-4}$ and rejected runs at $0.02$ and 
- **194** — PDF l. 761-765 — In (31) w(χ) is a probability density on the grid.
- **245** — PDF l. 783-784 — The solvers were compared at the same target (eta<=1e-9), not at the same attained accuracy.
- **246** — PDF l. 785-791 — 'DR is useful for geodesics because its proximal map represents exact zero entries' uses an undefined 'useful', overstates the role of the zero entries, and the paragraph gives no outcome of
- **247** — PDF l. 820-987 — Sections B1 and B2 (l.
- **258** — PDF l. 846-847 — D is defined by D^2=2G_L and called a distance without a proof or a reference that it is a metric on P(T);
- **259** — PDF l. 877-881 — J_g and J_{g,N} are the functionals in the Γ-convergence statement of Theorem B1.2, yet they are defined only in words.
- **260** — PDF l. 889-891 — The proposition states only that (G3) holds, yet it concludes that Theorem B1.2 applies for arbitrary endpoints.
- **271** — PDF l. 934-938 — In (P) the quantifier 'for every sufficiently small tau' follows the display, so the reader cannot tell whether the threshold depends on T.
- **272** — PDF l. 934-938 — Theorem B2.1 is stated under the floor (P), and the text does not say whether (P) is known for any initial datum and energy, nor that the theorem is therefore conditional.
- **273** — PDF l. 956-957 — 'in this class' does not say which solutions are compared in the uniqueness hypothesis, and the preceding sentence repeats the first sentence of the theorem.
- **274** — PDF l. 964-967 — Sec.
- **289** — PDF l. 1002-1005 — G_{M,N} is the minimum value E_{M,N} of (2), already used in Part A (ll.
- **290** — PDF l. 1015-1029 — The geodesic study ends with a remark that lists what is not established.
- **291** — PDF l. 1016-1018 — No table or figure gives D_{2N}-V_N or the sign of V_{2N}-V_N (a_N is an absolute value), so the claim that every interval in \eqref{eq:geo-time-action-change} is positive, and hence that th
- **303** — PDF l. 3260 (Table 34 caption) — The inference is invalid: a positive entry below 10^{-300} is changed by the clipping, so positivity does not imply that clipping changed nothing.
- **304** — PDF l. 1047-1051 — D_τ(χ) is the dual functional (16) of the entropic step, used in (17), Table 18 and Algorithm I.12.
- **305** — PDF l. 1067-1068 — The claim concerns dependence on \tau, but the cited table (tab:merged-minima) contains only n=256;
- **324** — PDF l. 1083-1086 — 'their' refers to the grid problems, but Part B proves limits of the time-discrete problems in continuous space ($\mathsf G_{\Lc,N}$ and scheme (49)), not of the Fourier-grid problems of Par
- **331** — PDF l. 1181 — In \eqref{eq:perspective}, a is the action density a(q,m).
- **337** — PDF l. 1401-1404 — Prop.
- **338** — PDF l. 1501-1503 — The sentence cites Table 38 for update counts that are recorded only in Table 18 (tab:common-entropic, column Iter.).
- **339** — PDF l. 1524-1526 — The quantity in the column 'FD difference' is not defined.
- **396** — PDF l. 1636-1641 — The text of D.2 does not state that the angle theta of the panels (and of 'At $10^\circ$') is the mode angle theta_{k,n} of (eq:sigma) between the constraint line and the horizontal axis, no
- **397** — PDF l. 1636-1640 — The coordinates of the figure (horizontal along density/weight, vertical along scaled momentum, R=diag(1,r)) are in reverse order with respect to the basis e_1=w_n/||w_n||, e_2=(v_n-w_n)/||v
- **398** — PDF l. 1639-1647 — The symbols u^ell and v^ell are used as linearized errors of the proximal output and of the projection output without saying so or linking them to (eq:dr);
- **399** — PDF l. 1650 — "Proximal error" here means the linearized error u^ℓ=Re^ℓ of the proximal output x^ℓ relative to x_*.
- **400** — PDF l. 1653-1657 — (1) "The first proximal displacement" is u^1-e^1.
- **431** — PDF l. 1739 — a^j is a new symbol, colliding with the action density a, for the positive path selected by alg:geo-candidates (called 'saved positive candidate densities' at line 1333);
- **432** — PDF l. 1747 — In interval arithmetic, "interval midpoint" means the center of an interval.
- **433** — PDF l. 1750-1751 — In the same subsection, a^j_i is an entry of the density path (line 5516), so a_i reads as an entry of that path.
- **434** — PDF l. 1769-1771 — (eq:step), H_τ^*, J_τ, ν^* and Proposition prop:gap are defined only for ν^old∈P_M^+ and ν∈P_M (lines 398-405, 841-864).
- **435** — PDF l. 1836-1838 — Line 5684 defines V_+ as the exact action Σ_j h^{-1}A(q^j,m_+^j) of a path, and line 5692 reuses V_+ for a computed interval endpoint.
- **457** — PDF l. 1889-1891 — Not every entropic certificate uses the rounded reference symbol.
- **458** — PDF l. Table 40 caption, pdf.txt line 5166 (author lineno about 1892) — In this caption p(k) is the Fourier symbol and p=16 is the exponent of (eq:flowdata).
- **473** — PDF l. 2017-2018, 2031, Algorithms I.1 and I.3 — In consecutive subsections, ε=10^{-12} (the mixture weight, 5946) and ε=10^{-3} (the parameter of eq:flowdata, defaults table 5964) use the same symbol for two objects.
- **474** — PDF l. 2042 and Algorithm I.5 (p. 93-94) — In (eq:dr) and at line 530, lowercase x^ℓ, y^ℓ, z^ℓ are the scaled iterates, and uppercase X^ℓ=Q_β^{-1}x^ℓ, Y^ℓ=Q_β^{-1}y^ℓ are the physical outputs (line 5511 also uses X^ℓ for physical arr
- **475** — PDF l. Algorithm I.5, steps 3-4 (p. 93) — In sec:geodata (line 985), r_ℓ is the normalized residual ‖Y^ℓ-X^ℓ‖_β/‖Y^0-X^0‖_β, with ℓ starting at 0.
- **476** — PDF l. not numbered: Algorithm I.9, step 6 (after line 2075, before line 2076; text at merged-pdf.txt l. 5906) — Step 6 does not say that chi is replaced by -chi when D_tau(-chi) > D_tau(chi), so g = V - D_tau(chi) can be read with the original multiplier;
- **477** — PDF l. not numbered: Algorithm I.15, step 1 (merged.tex l. 6432) — 'The paper's negative inverse symbol' can be read either as the symbol 1/p(k) = -1/(4 pi^2 k^2) of C (negative) or as the negative of an inverse symbol;
- **536** — PDF l. 2203-2205 — Step 1 proves compactness (only a bound on liminf J_{g,N}(\mu_N), no convergence of \mu_N) and the liminf inequality (which assumes \mu_N\to\mu in X, used at line 6783), but the text does no
- **537** — PDF l. 2304 — The subsection opens a proof without saying which statement it proves: neither heading nor first sentence cites geo:prop:heat-semigroup-hypotheses, and the proof also establishes the finiten
- **575** — PDF l. 2422 — Proposition K.4 gives the Euler system only for steps where the floor (P) holds.
- **576** — PDF l. 2483-2484 — Strict monotonicity of f' does not give the Lipschitz bound |a-b|\le m_{T,R}^{-1}|f'(a)-f'(b)|.
- **577** — PDF l. 2491-2495 — The first sentence already claims one subsequence valid 'for every T>0'.
- **578** — PDF l. 2531-2532 — 'Initially', 'the weighted $L^2$ representative' and 'the flux argument' name nothing precise.
- **579** — PDF l. 2545-2546 — Equation (130) states convergence only in distributions on (0,T)×T^d, i.e.
- **580** — PDF l. 2555-2557 — The sentence 'Testing (107) and translating the time difference onto zeta shows that' hides a change of variables that produces the initial-datum term;
- **581** — PDF l. 2564-2566 — The proof's closing sentence 'If the weak solution is unique' does not name the class stated in the theorem (solutions with the regularity (52) and weak formulation (54));

## Tous les points, par section

Dans chaque section, les points majeurs viennent en premier, puis les points mineurs, dans l'ordre du texte.

### Titre et résumé

#### 1. PDF l. not found (abstract, page 1) — tex l. 218–221 — MAJEUR
*Règle :* writing-rules.md §7 Each numerical study ends with its conclusion; §4 define every object; §1 avoid ambiguous references

*Passage :*
```latex
The comparisons assess time-discretization effects with optimization accuracy checked separately.
They do not establish a joint space--time limit or the uniform density lower bound required by the JKO theorem.
```
*Problème :* The abstract paragraph on experiments says what is measured and what is not established, but gives no observed result. "the corresponding grid evolution" and "the JKO theorem" are ambiguous.

*Correction proposée :* We complement this analysis with time-refinement experiments at fixed spatial resolution, in which interval dual bounds control the optimization error separately. For geodesics, the differences between minimum actions on $N$ and $2N$ time cells decrease approximately quadratically in $h$. For the modified JKO scheme, we compare the computed trajectories with the solution of the ordinary differential equation $\dot u=-L(uL\log u)$ on the same grid: for a smooth positive initial density the differences decrease at approximately first order in $\tau$, and for a peaked initial density the maximum trajectory differences decrease more slowly. These experiments do not establish a joint space--time limit, nor the uniform positive density lower bound assumed in our convergence theorem for the modified JKO scheme.

#### 2. PDF l. not found (abstract) — tex l. 218–221 — MAJEUR
*Règle :* writing-rules.md §1 Base style; §4 (define objects); §7 (each numerical study ends with its conclusion); §5 (state the main contribution)

*Passage :*
```latex
These measure geodesic action and density-path differences, and compare modified JKO trajectories with the corresponding grid evolution.
```
*Problème :* In l. 219-220 'the corresponding grid evolution' does not name the spatially discretized DLSS equation, and 'with optimization accuracy checked separately' does not say how.

*Correction proposée :* Replace l. 219-220 by: 'These experiments measure the change of the minimum geodesic action and of the density path between successive time meshes, and the distance between modified JKO trajectories and the solution of the spatially discretized DLSS equation on the same grid. Interval primal--dual bounds measure the optimization error of each computed solution.' Do not add numerical orders unless each is checked against Part C tables. Severity minor.

#### 3. PDF l. not found (abstract) — tex l. 208–211 — mineur
*Règle :* writing-rules.md §1 Base style (short sentences must form a connected argument; 'The abstract is very abrupt'); §3 Register (no verbs of intention)

*Passage :*
```latex
We study geodesics for its quadratic perspective action and an entropic evolution obtained from a modified Jordan--Kinderlehrer--Otto (JKO) scheme.
```
*Problème :* In l. 211, 'Local spectral analysis guides the splitting parameters' gives an intention to an analysis, does not name the analysed object, and does not say that the exact convergence factor is obtained only for the uniform geodesic (eq. (11)), the entropic step getting a parameter rule only.

*Correction proposée :* Replace l. 211 by: 'A linearization of the DR iteration gives its exact convergence factor on the uniform geodesic and a rule for the splitting parameters of the entropic step; independent primal--dual bounds measure the optimization error.'

#### 4. PDF l. not found (abstract, page 1) — tex l. 211–211 — mineur
*Règle :* writing-rules.md §3 Register and wording (no personifying verbs, no vague wording); §1 name the precise quantity

*Passage :*
```latex
Local spectral analysis guides the splitting parameters, while independent primal--dual bounds quantify optimization error.
```
*Problème :* "guides" gives an analysis an intention. The sentence does not name the operator that is analysed (the DR iteration linearized at a minimizer) or what the analysis gives (a parameter rule). "independent" does not say independent of what, and "optimization error" does not say which error is bounded (the objective gap, and the discrete L1 density error).

*Correction proposée :* The spectral radius of the Douglas--Rachford iteration linearized at a minimizer explains slow convergence and gives the rule used to choose the splitting parameters. Dual lower bounds, evaluated in interval arithmetic independently of the solver output, bound the objective gap and, for the entropic problem, the discrete $L^1$ distance to the minimizing density.

#### 5. PDF l. not found (abstract, page 1) — tex l. 214–215 — mineur
*Règle :* writing-rules.md §4 Define every object before using it; §1 distinguish proved results and sufficient conditions

*Passage :*
```latex
For geodesics, we prove $\Gamma$-convergence of the midpoint action, convergence of minimum values, and convergence of subsequences of minimizing paths to geodesics.
```
*Problème :* The abstract uses "midpoint action" and "minimum values" without saying which action or which minimum. Only the first sentence of the finding applies; line 215 already presents the lower bound as an assumption.

*Correction proposée :* For geodesics, we prove that the time-discrete action, in which the momentum of each time cell is weighted by the average of the two endpoint densities of the cell, $\Gamma$-converges as the time step tends to zero; the minimum actions converge, and subsequences of discrete minimizing paths converge to geodesics.

### Introduction

#### 6. PDF l. 4-5 — tex l. 236–239 — MAJEUR
*Règle :* writing-rules.md §5 Structure ('The introduction names the numerical method'; 'State the main contribution'; 'Detailed summaries'); §4 (define terms before use) (aussi : writing-rules.md §5 The introduction names the numerical method; §5 State the main contribution; §1 avoid ambiguous references ("the result"))

*Passage :*
```latex
We study the computation of geodesics and the convergence of an arrival-weighted entropic scheme.
```
*Problème :* The introduction (12 lines) does not name the numerical methods (Douglas--Rachford, interior-point), does not define 'arrival-weighted' before use in l. 239, and does not state the main contributions (Theorems B1.2 and B2.1, the computational findings).

*Correction proposée :* Replace l. 239 by 'We compute signed diffusive geodesics and an arrival-weighted entropic scheme, in which the action of each time step is weighted by the density at the end of the step, and we study the limit of both time discretizations as the time step tends to zero.' Add a contribution paragraph naming: Douglas--Rachford splitting (Section A2) and Clarabel interior-point solver (Section A3); the interval primal--dual bounds; the main numerical observations with their section numbers (exact zeros of DR proximal outputs, Section A4.7; diffusivity sign changes at density minima, Section A4.8; entropic density minima, Sections A5.4-A5.6); Theorems B1.2 and B2.1 with their assumptions; and Part C. Quote numbers only after checking them in the tables.

#### 7. PDF l. 6-8 — tex l. 241–242 — MAJEUR
*Règle :* writing-rules.md §1 Short sentences must form a connected argument; name the precise quantity; §3 no personifying verbs (aussi : writing-rules.md §1 (name the precise quantity); §3 (no verbs of intention, no vague wording); §8 (no claim stronger than the evidence))

*Passage :*
```latex
Three distinct limits determine what the computations establish.
```
*Problème :* The sentence announces three limits but does not name them. The next sentence names only the time limit and the spatial limit, and "its limit" is ambiguous, so the reader must infer that the third limit is the convergence of the solver iterates on a fixed grid. "determine what the computations establish" gives the limits an agency.

*Correction proposée :* The computations involve three limits: the limit of the solver iterates at fixed spatial grid and time step, the limit $h\to0$ or $\tau\to0$ at fixed spatial grid, and the limit $\Delta x\to0$. An accurate solution of each grid problem gives no information on the limit of its minimizers as the time step tends to zero, and convergence in time at fixed $\Delta x$ gives no information on the limit $\Delta x\to0$.

#### 8. PDF l. 4-6 — tex l. 238–239 — mineur
*Règle :* writing-rules.md §3 No vague wording; §4 Define every object before using it

*Passage :*
```latex
The same action also defines variational time steps inspired by the Jordan--Kinderlehrer--Otto construction \cite{JKO98,AGS}.
We study the computation of geodesics and the convergence of an arrival-weighted entropic scheme.
```
*Problème :* "inspired by the JKO construction" does not say how the steps relate to a JKO step. The introduction does not define "arrival-weighted"; only the abstract does.

*Correction proposée :* The same action also defines a modified Jordan--Kinderlehrer--Otto (JKO) scheme \cite{JKO98,AGS}. Each step minimizes the entropy of the new density plus $\tau^{-1}$ times the action of one time cell, in which the momentum is weighted by the new density; a JKO step would use the squared transport distance instead. We study the computation of geodesics and the convergence of this modified JKO scheme.

#### 9. PDF l. not found (Tables 1 and 2) — tex l. 247–465 — mineur
*Règle :* AGENTS.md style: one stable term for each object; writing-rules.md §4 Symbol table (aussi : writing-rules.md §4 Symbol table (a short table); AGENTS.md style: one stable term for each object)

*Passage :*
```latex
$L$, $\Lc$ & Grid Fourier operator and continuous spatial operator; $\Lc=\partial_{xx}$ for signed diffusive transport.\\
```
*Problème :* Table 1 (l. 256) and Table 2 (l. 457) describe $L$ with different words; Table 1 (l. 258) uses $V$, $W$, $f$, $e$ before Part B defines them.

*Correction proposée :* Use one description of $L$ in both tables, e.g. 'periodic Fourier second-derivative operator on $\R^M$' (check that it matches the definition in Section A1). In l. 258 replace 'specializes to entropy when $V=W=0$ and $f=e$' by 'continuous energy of eq. (48)' (verify the equation number).

#### 10. PDF l. not found (Table 1, page 2) — tex l. 255–255 — mineur
*Règle :* writing-rules.md §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols

*Passage :*
```latex
$\tau$, $T$ & Entropic evolution time step and observation horizon.
```
*Problème :* Table 1 defines $T$ as the "observation horizon" "throughout the paper". Section A2.2 (line 574) defines $T=I-R+P(2R-I)$, the linearized DR matrix, which Sections A2.2--A2.4 and Appendices B and D use. Part C uses $T$ for the final time, and Section A5.6 uses it for a rescaled time. "observation horizon" is also a second name for the "final time" of Part C.

*Correction proposée :* Rename the final time, for instance $t_{\rm f}$, in Table 1 and Part~C (lines 3697--3698), and call it "final time" everywhere. Keep $T$ only for the DR matrix \eqref{eq:T}, and rename the rescaled time $T$ of Section A5.6.

#### 11. PDF l. not found (Table 1, page 2) — tex l. 258–258 — mineur
*Règle :* writing-rules.md §4 Define every object before using it; Different objects, different symbols (aussi : §4 Define every object before using it; §4 Symbol table; AGENTS.md style: use one stable term for each object)

*Passage :*
```latex
$\Ec$ specializes to entropy when $V=W=0$ and $f=e$.
```
*Problème :* $V$, $W$ and $f$ are not defined where Table 1 appears; they are defined in (E1)--(E2) of Section B2.2. In Part A, $V$ also denotes the evaluated geodesic action (line 996), so this entry gives $V$ a second meaning.

*Correction proposée :* $\Ec$ & Continuous energy of Section B2.2, with potential $V$, interaction kernel $W$ and internal-energy density $f$; $\Ec$ is the entropy when $V=W=0$ and $f=e$. Rename the action value $V$ of Section A4.1 (lines 959--1027), for instance $A_{\rm up}$.

#### 12. PDF l. 15-17 — tex l. 271–272 — mineur
*Règle :* AGENTS.md style: use one stable term for each object; writing-rules.md §3 no vague wording (aussi : writing-rules.md §3 (no vague wording); §1 (delete announcements); §5 Headings ('each naming its subject'))

*Passage :*
```latex
The numerical problems below approximate signed diffusive geodesics and arrival-weighted entropic evolution.
The solver analysis controls optimization on a prescribed grid; the time limits are treated separately in Part~B.
```
*Problème :* The iteration of problem (4) has several names: "modified Jordan--Kinderlehrer--Otto (JKO) scheme" (209, 215), "arrival-weighted entropic scheme" (239), "arrival-weighted entropic evolution" (271), "entropic step" (407, 733), "modified JKO" (245), and the subscript JKO in $H_{\rm JKO}$ (748). "The solver analysis controls optimization" is vague: it does not say what is bounded.

*Correction proposée :* Fix one name, for instance "modified JKO scheme" for the iteration and "modified JKO step" for problem (4). Define "arrival-weighted" once at (4) and use these names everywhere. Replace line 272 by: "Part~A analyses the convergence of the solvers and bounds the optimization error at fixed spatial grid and time step; Part~B treats the limit of the time-discrete problems as the time step tends to zero."

### A1 Two discrete convex problems

#### 13. PDF l. 64-65 — tex l. 375–376 — MAJEUR — A1.2 Action and discrete geodesics
*Règle :* writing-rules.md §3 Exact terms; §1 name the precise quantity; §3 no personifying verbs

*Passage :*
```latex
A variable coefficient does not determine the sign of the local density change from its sign alone.
```
*Problème :* Read with line 375, the sentence suggests that for constant $\kappa$ the sign of $\kappa$ determines the sign of the local density change. This is false, since $\partial_t\rho=\kappa\partial_{xx}\rho$ also depends on the sign of $\partial_{xx}\rho$. The sign of $\kappa$ determines only whether the equation is forward or backward parabolic. The sentence also gives the coefficient an agency and does not state the relation.

*Correction proposée :* For constant $\kappa$, $\partial_t\rho=\kappa\,\partial_{xx}\rho$ is the forward heat equation if $\kappa>0$ and the backward heat equation if $\kappa<0$. For variable $\kappa$, $\partial_{xx}(\rho\kappa)=\kappa\,\partial_{xx}\rho+2\,\partial_x\kappa\,\partial_x\rho+\rho\,\partial_{xx}\kappa$; the sign of $\kappa(x)$ gives the sign of the coefficient of $\partial_{xx}\rho$ at $x$, not the sign of $\partial_t\rho(x)$.

#### 14. PDF l. 81-82 — tex l. 406–408 — MAJEUR — A1.3 Entropic time steps
*Règle :* writing-rules.md §1 Write the relation behind a comparison; §4 define every object before using it; §5 motivate the construction

*Passage :*
```latex
The new density is the action weight in this problem.
We call \eqref{eq:step} the entropic step.
It is different from a minimizing movement that uses the full signed diffusive geodesic distance.
```
*Problème :* "action weight" is a new term. "It is different from a minimizing movement ..." states a difference without saying what differs. "the full signed diffusive geodesic distance" is not defined in Part A; it is $\mathsf D$ in Section B1.1. This passage defines the modified scheme studied throughout the paper, so the reader needs its exact relation to a JKO step.

*Correction proposée :* In \eqref{eq:step} the action is weighted by the unknown density $\nu$, the density at the end of the step (arrival weighting), and is evaluated on a single time cell. A JKO step for the signed diffusive distance $\mathsf D$ of Section B1.1 would minimize $\E(\nu)+\mathsf D(\nu^{\rm old},\nu)^2/(2\tau)=\E(\nu)+\tau^{-1}\mathsf G_{\Lc}(\nu^{\rm old},\nu)$, where $\mathsf G_{\Lc}$ is the minimum action over all paths. Problem \eqref{eq:step} replaces $\mathsf G_{\Lc}(\nu^{\rm old},\nu)$ by the single-cell action $\A(\nu,m)$ with $Lm=\nu-\nu^{\rm old}$. We call \eqref{eq:step} a modified JKO step.

#### 15. PDF l. 90-92 — tex l. 418–419 — MAJEUR — A1.3 Entropic time steps
*Règle :* writing-rules.md §8 Claims supported, without exaggeration; §1 avoid ambiguous references; §5 no detours (aussi : writing-rules.md §1 (delete announcements of later topics); AGENTS.md style: every sentence supports the nearby definition)

*Passage :*
```latex
A positive lower bound for each discrete minimizer need not remain positive under time refinement.
The experiments in \cref{sec:minimum,sec:inner} examine this distinction by tracking the computed density minima.
```
*Problème :* Lines 418--419 are self-contradictory as worded, precede Proposition A1.4, and "this distinction" has no antecedent. The intended point is that $\min_i\nu_i$ has no lower bound uniform in $M$, $\tau$ and the number of steps.

*Correction proposée :* Delete lines 418--419 and extend line 431: "Positivity holds for each fixed problem; the proposition gives no lower bound on $\min_i\nu_i^*$ uniform in $M$, $\tau$, $\nu^{\rm old}$ or the number of steps. \Cref{sec:minimum,sec:inner} record the relative minimum $d_{M,\mathcal T}$ of the computed trajectory, defined in \eqref{eq:dip}."

#### 16. PDF l. 20-21 — tex l. 278–278 — mineur
*Règle :* writing-rules.md §3 Formulas instead of verbal mathematics; no metaphors

*Passage :*
```latex
The entropic problem computes one step of evolution from a prescribed density by balancing an action cost against entropy.
```
*Problème :* "balancing an action cost against entropy" is a metaphor for minimizing the sum $\tau^{-1}\A(\nu,m)+\E(\nu)$ in (4).

*Correction proposée :* The entropic problem computes one time step from a prescribed density $\nu^{\rm old}$ by minimizing the entropy of the new density plus $\tau^{-1}$ times the action of the transition from $\nu^{\rm old}$.

#### 17. PDF l. 39-41 — tex l. 321–323 — mineur — A1.1 Grid and notation
*Règle :* §4 Define every object before using it; §1 Name the precise equation

*Passage :*
```latex
$L$ has zero mean output, so the conservation equation preserves total mass.
```
*Problème :* The subsection 'Grid and notation' refers to 'the conservation equation' and to 'this equation' before any conservation equation is written. The equation is first stated in (2), line 360. Lines 365-366 state the same mass-conservation fact again after (2).

*Correction proposée :* Delete lines 321-323. After the geodesic problem (\eqref{eq:geodesic}), replace lines 365-366 with: 'Since $\avg{Lu}=0$ for every $u$, the conservation equation $Lm^j=\nu^{j+1}-\nu^j$ gives $\avg{\nu^{j+1}}=\avg{\nu^j}$, so each feasible density and each midpoint weight has mass one. Because $\ker L=\R\one$, its solutions are $m^j=\C(\nu^{j+1}-\nu^j)+c^j\one$ with $c^j\in\R$; minimization of the action fixes $c^j$.'

#### 18. PDF l. 46-47 — tex l. 339–340 — mineur — A1.2 Action and discrete geodesics
*Règle :* writing-rules.md §1 Delete asides; AGENTS.md style: one stable term

*Passage :*
```latex
We call a zero density entry a vacuum entry.
This use of vacuum refers to the discrete problem unless we state a continuous limit.
```
*Problème :* The second sentence is an aside about later uses of the word. "a zero density entry" does not say whether it refers to $\nu$ or to the weight $q$, and the preceding sentence concerns $q_i=0$.

*Correction proposée :* Delete "This use of vacuum refers to the discrete problem unless we state a continuous limit." Keep "We call a zero density entry a vacuum entry."

#### 19. PDF l. 48-50 — tex l. 342–343 — mineur — A1.2 Action and discrete geodesics
*Règle :* writing-rules.md §1 Do not restate a formula in words; §3 no personifying verbs

*Passage :*
```latex
For a fixed nonzero momentum, the cost increases when the weight decreases.
The action treats positive and negative momentum in the same way; no sign constraint is imposed on momentum.
```
*Problème :* The sentence "For a fixed nonzero momentum, the cost increases when the weight decreases" restates the formula for $a(q,m)$ in words. The second sentence is acceptable but can state the consequence for $\kappa$.

*Correction proposée :* Delete the first sentence. Replace the second, placed after \eqref{eq:kappa}, by: "Since $a(q,-m)=a(q,m)$ and no sign constraint is imposed on $m$, the diffusivity $\kappa$ in \eqref{eq:kappa} can take either sign."

#### 20. PDF l. 54-55 — tex l. 351–352 — mineur — A1.2 Action and discrete geodesics
*Règle :* writing-rules.md §6 Detailed derivations, no skipped steps; §1 connected argument

*Passage :*
```latex
Time parametrizes the path on $[0,1]$.
Because $m^j$ is integrated over the cell, the action contains the factor $h^{-1}$ and conservation uses the density increment $\nu^{j+1}-\nu^j$.
```
*Problème :* "Time parametrizes the path on $[0,1]$" stands alone. The reason for the factor $h^{-1}$ is compressed into "because $m^j$ is integrated over the cell", and the step $h\,\A(q,m^j/h)=h^{-1}\A(q,m^j)$ is missing. Line 368 gives the related fact that $m^j/h$ approximates the momentum per unit time, but only after the problem is stated.

*Correction proposée :* The density $\nu^j$ approximates the path at time $t_j=jh\in[0,1]$, and $m^j$ approximates $\int_{t_j}^{t_{j+1}}m_t\,\dd t$, where $m_t$ is the momentum per unit time. Integrating $\partial_t\rho=\partial_{xx}m_t$ over $[t_j,t_{j+1}]$ gives $Lm^j=\nu^{j+1}-\nu^j$. Since $\A(q,\cdot)$ is quadratic, the action of cell $j$ is $h\,\A(q^j,m^j/h)=h^{-1}\A(q^j,m^j)$. Then delete line 368.

#### 21. PDF l. 69-70 — tex l. 382–382 — mineur — A1.2 Action and discrete geodesics
*Règle :* writing-rules.md §1 Name the precise quantity, equation, bound

*Passage :*
```latex
The proof in \cref{app:existence} uses a positive feasible path, compactness of the probability simplex, and an action bound on momentum.
```
*Problème :* "an action bound on momentum" does not state the bound.

*Correction proposée :* The proof in \cref{app:existence} uses a positive feasible path, compactness of $\mathcal P_M$, and the bound $\normone m\le\sqrt{2\A(q,m)}$ for $q\in\mathcal P_M$ with finite action, which follows from the Cauchy--Schwarz inequality.

#### 22. PDF l. 83-84 — tex l. 410–410 — mineur — A1.3 Entropic time steps
*Règle :* writing-rules.md §3 No vague wording; §5 connect facts to the larger argument

*Passage :*
```latex
The smooth equation associated with this step is the Derrida--Lebowitz--Speer--Spohn (DLSS) equation \cite{DLSS91,MRSSdlss}:
```
*Problème :* "associated with this step" does not say in which sense. Two senses are possible: formal consistency on a fixed grid (Proposition A1.5), or the continuous-space limit under (P) (Theorem B2.1 and Corollary B2.2).

*Correction proposée :* For smooth positive densities and with $L$ replaced by $\partial_{xx}$, one step of \eqref{eq:step} is consistent with the Derrida--Lebowitz--Speer--Spohn (DLSS) equation \cite{DLSS91,MRSSdlss} (Proposition A1.5). Corollary B2.2 identifies this equation as the continuous-space limit under hypothesis (P):

#### 23. PDF l. 101-103 — tex l. 422–437 — mineur — A1.3 Entropic time steps
*Règle :* AGENTS.md style: one stable term (symbol) for each object

*Passage :*
```latex
As $\tau\downarrow0$, the unique minimizing density in \eqref{eq:step} satisfies
```
*Problème :* The same minimizer of \eqref{eq:step} is written $\nu^*$ in Proposition A1.4, $\nu_\tau$ in Proposition A1.5, and $\nu$ ("minimizing successor") in Table 2.

*Correction proposée :* Write $\nu^*_\tau$ in both propositions, or state in Proposition A1.5 "the minimizing density $\nu_\tau=\nu^*$ of Proposition A1.4".

#### 24. PDF l. 106-109 — tex l. 442–444 — mineur — A1.3 Entropic time steps
*Règle :* writing-rules.md §1 Name the precise quantity (avoid "this bound"); §3 no vague wording

*Passage :*
```latex
Neither this expansion nor fixed-step positivity controls the limit when the grid is refined and the density minimum tends to zero.
```
*Problème :* "controls the limit when the grid is refined" does not say which quantity is uncontrolled; the constant in $O(\tau^2)$ depends on $M$ and $\nu^{\rm old}$ (line 440).

*Correction proposée :* Since the constant in $O(\tau^2)$ depends on $M$ and $\nu^{\rm old}$, Proposition A1.5 gives no estimate as $M\to\infty$ or as $\min_i\nu_i^{\rm old}\to0$.

#### 25. PDF l. 108-109 — tex l. 444–444 — mineur — A1.3 Entropic time steps
*Règle :* writing-rules.md §1 (delete announcements of later topics)

*Passage :*
```latex
The continuous-space limit under a uniform lower bound is stated in \cref{sec:merged-jko}; \cref{sec:merged-refinement} tests time refinement numerically.
```
*Problème :* The sentence announces Parts B and C inside the definition of the entropic step. The introduction already gives this roadmap.

*Correction proposée :* Delete the sentence 'The continuous-space limit under a uniform lower bound is stated in \cref{sec:merged-jko}; \cref{sec:merged-refinement} tests time refinement numerically.'

### A2 Douglas–Rachford splitting

#### 26. PDF l. 155-156 — tex l. 561–561 — MAJEUR — A2.1 The DR iteration and its outputs
*Règle :* writing-rules.md §1 Delete editorial history; §4 define every object; §5 algorithms include implementation adjustments that affect the reported results (aussi : writing-rules.md §1 (delete editorial history); §4 (standard names, no invented names))

*Passage :*
```latex
\Cref{alg:geo-prox} specifies the checked scalar solve and records the earlier fixed-iteration kernel used for the archived experiments.
```
*Problème :* Line 561 uses "the earlier fixed-iteration kernel used for the archived experiments" (editorial history) and does not state which reported results use the residual-checked solver and which use the 18-step Newton kernel (Remark I.2: all archived experiments except Tables 6 and 39 use the latter, without residual test), although this determines whether Proposition B.1 applies to them.

*Correction proposée :* The scalar equation is solved by safeguarded Newton iterations with the residual test of \cref{prop:prox-error} (\cref{alg:geo-prox}). Only the comparisons in \cref{tab:checked-prox,tab:spectralchecks} use this solver. All other geodesic DR experiments use a fixed number of 18 Newton iterations without residual test (\cref{alg:geo-prox} and the remark following it).

#### 27. PDF l. 160-166 — tex l. 566–576 — MAJEUR — A2.2 Slow DR convergence
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols; AGENTS.md style: do not explain a notation collision, remove it (aussi : writing-rules.md §1 (remove a notation collision by changing a symbol))

*Passage :*
```latex
Let $z_*$ be a DR fixed point, $x_*=\prox_{\gamma J}(z_*)$, and $e=z-z_*$ the auxiliary error.
```
*Problème :* The letter e already denotes the entropy density e(r) (tex l. 393), which Sec. A2.4 uses in φ=b a+ω e(ν) (13) (l. 741) and App. B.1 in f_ent (l. 4066). Here e becomes the auxiliary DR error, then e^+ (l. 576), the mode errors e^0=(1,0), e^1, e^2 of Fig. 1 and App. D.2 (ll. 710, 4876-4893), the proximal-output error e_ℓ in App. B.2 (l. 4116), which differs from the auxiliary error e^ℓ=z^ℓ-z_* of App. B.5 (l. 4223) only by the index position, the cell costs e_j (l. 6749), the basis vectors e_1,e_2 (l. 4812) and the unit vector e_m (l. 4368), in addition to Euler's number in e^{s}. In App. B.2 the reader cannot tell whether e_ℓ and e^ℓ are the same error.

*Correction proposée :* Write the auxiliary error as $\delta z=z-z_*$, so that (10) reads $\delta z^+=T\,\delta z$ and App. B.5 uses $\delta z^\ell=z^\ell-z_*$. Write the proximal-output error of App. B.2 as $\delta x^\ell$. Keep e only for the entropy density.

#### 28. PDF l. 166-168 — tex l. 577–577 — MAJEUR — A2.2 Slow DR convergence
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols (aussi : writing-rules.md §1 Name the precise quantity; §3 no vague wording; writing-rules.md §1 Remove a notation collision by changing a symbol; §4 Standard names only)

*Passage :*
```latex
If $\rho(T)<1$, where $\rho(T)$ is the largest modulus of an eigenvalue of $T$, the local error has a geometric bound with any factor $\rho(T)<\eta<1$.
```
*Problème :* Table 1 declares ρ the density with respect to Lebesgue measure throughout the paper, and ρ has this meaning in (5), in Sec. A4.8 (ll. 1811, 1833) and in all of Part B. In Part A, ρ also denotes the spectral radius ρ(T) (here, (11), App. B.5 l. 4262, App. D, Tables 38-39) and the simplex projection ρ^j of the DR density (ll. 1035-1038, repeated at l. 5946). Within Part A the same letter is therefore a spectral radius (Sec. A2), a grid array (Sec. A4.2) and a continuous density (Sec. A4.8).

*Correction proposée :* Define the spectral radius once as $\operatorname{spr}(T)$ and use it in (11), App. B.5, App. D and the tables. Write the simplex projection at l. 1035 as $\nu^j_{\rm proj}=\argmin_{y\in\mathcal P_M}\|y-y_\nu^j\|_2^2$ (and at l. 5946). Keep rho for continuous densities.

#### 29. PDF l. 224 — tex l. 741–743 — MAJEUR — A2.4 DR convergence for entropic steps
*Règle :* writing-rules.md §1 Remove a notation collision by changing a symbol, not by explaining it; AGENTS.md style (same rule)

*Passage :*
```latex
Here $e$ is the entropy density defined in \cref{sec:entropic-step}.
```
*Problème :* $e$ is the entropy density (line 393). It is also the DR error $e=z-z_*$ (line 566), with $e^+$ in (10) and $e^0$ in Fig. 1. Line 743 explains the collision instead of removing it. In (13) and in Section A2.4, both meanings are needed together.

*Correction proposée :* Rename the DR error $\delta z=z-z_*$, with $\delta z^+=T\delta z$ in \eqref{eq:T}, $\delta z^0$ in Figure 1 and the corresponding quantities (including $e_\ell$ of \cref{prop:prox-error}) in the appendices. Then delete "Here $e$ is the entropy density defined in \cref{sec:entropic-step}."

#### 30. PDF l. 110-115 — tex l. 467–472 — mineur
*Règle :* writing-rules.md §4 Define every acronym before use; §3 no vague wording; §3 no hedge without a number

*Passage :*
```latex
Each iteration combines a proximal step, which treats the objective and nonnegativity locally, with a projection onto the affine constraints.
Their outputs generally differ during the iteration and converge to the same minimizer.
```
*Problème :* DR is used without definition; "Their outputs" has no clear antecedent; "we adapt the affine projection" does not say what is adapted.

*Correction proposée :* We solve \eqref{eq:geodesic} and \eqref{eq:step} by Douglas--Rachford (DR) splitting. Each DR iteration first applies the proximal map of the objective, which includes the constraint $\nu\ge0$ and splits into independent problems at each node and time cell. It then applies the orthogonal projection onto the affine constraints to the reflected point $2x^\ell-z^\ell$; we compute this projection with Fourier and sine transforms (Appendix C). The proximal output and the projected output differ before convergence; with exact evaluations both converge to the same minimizer (Proposition A2.2).

#### 31. PDF l. 114-115 — tex l. 472–472 — mineur
*Règle :* writing-rules.md §3 (no hedge without a number); §1 (distinguish proved results)

*Passage :*
```latex
Their outputs generally differ during the iteration and converge to the same minimizer.
```
*Problème :* l. 472: 'generally differ' is a hedge without a number, and 'converge to the same minimizer' omits the assumptions of Proposition A2.2.

*Correction proposée :* 'The two outputs differ at a finite iteration. Under the assumptions of Proposition A2.2, both converge to the same minimizer.'

#### 32. PDF l. 124-125 — tex l. 496–496 — mineur — A2.1 The DR iteration and its outputs
*Règle :* writing-rules.md §3 No vague wording; exact terms

*Passage :*
```latex
The independent variable $q$ makes the action local; the projection onto $\K$ imposes its relation to the density.
```
*Problème :* "makes the action local" does not say what locality means here, namely that $F$ separates over entries. "its relation to the density" refers to $2q^j=\nu^j+\nu^{j+1}$ without naming it.

*Correction proposée :* With $q$ as an independent variable, $F$ is a sum of functions of single entries $\nu_i^j$ and of pairs $(q_i^j,m_i^j)$, so its proximal map is computed entry by entry; the projection onto $\K$ imposes $2q^j=\nu^j+\nu^{j+1}$.

#### 33. PDF l. 146-150 — tex l. 549–552 — mineur — A2.1 The DR iteration and its outputs
*Règle :* writing-rules.md §4 Define every object before use; §3 no vague wording; §1 distinguish proved results and conditions

*Passage :*
```latex
The fixed tolerances used in the numerical tests check individual calls; they do not satisfy an asymptotic summability claim.
```
*Problème :* Lines 549-552 do not state the consequence for the experiments: "they do not satisfy an asymptotic summability claim" is ill formed (a tolerance does not satisfy a claim), and the reader must infer that the computed iterates are not covered by Proposition A2.2 (exact proximal maps).

*Correction proposée :* The scalar equations are solved to finite accuracy. By \cref{prop:prox-error}, if the local scalar residuals $\varepsilon_\ell$ at iteration $\ell$ satisfy $\sum_\ell\varepsilon_\ell<\infty$, the conclusion of \cref{prop:drglobal} persists. The numerical tests stop each scalar solve at a fixed tolerance, which does not imply $\sum_\ell\varepsilon_\ell<\infty$; \cref{prop:drglobal} is therefore not established for the computed iterates.

#### 34. PDF l. 151-152 — tex l. 555–558 — mineur — A2.1 The DR iteration and its outputs
*Règle :* writing-rules.md §6 Say why a step is taken; no skipped steps

*Passage :*
```latex
For geodesics, the local action proximal map depends on
```
*Problème :* The text states that the proximal map depends only on $b=\gamma\dx/(h\beta)$ but omits the one-line computation that produces this combination.

*Correction proposée :* Since $a(q,\beta^{-1/2}\widetilde m)=\beta^{-1}a(q,\widetilde m)$ and $\A$ contains the factor $\dx$, we have $\gamma h^{-1}\A(q^j,\beta^{-1/2}\widetilde m^j)=\sum_i b\,a(q^j_i,\widetilde m^j_i)$ with $b=\gamma\dx/(h\beta)$. The proximal map of the action term thus splits into $MN$ two-dimensional maps $\prox_{b\,a}$, which depend on $\gamma$, $\beta$, $h$ and $\dx$ only through $b$.

#### 35. PDF l. 153 — tex l. 559–560 — mineur — A2.1 The DR iteration and its outputs
*Règle :* §4 Different objects, different symbols (aussi : writing-rules.md §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols)

*Passage :*
```latex
The nodal-density update is $\widehat\nu\mapsto\max(\widehat\nu,0)$.
```
*Problème :* The hat denotes Fourier coefficients (ll. 306-311, 615, App. C, App. F.4, Algorithms I.4 and I.10). Here, in (13), (25), App. B (ll. 4015-4143, 4280-4285, 4402) and Algorithms I.3 and I.9, the hat denotes proximal inputs; at l. 5565 and in Algorithms I.12 and I.14 a raw candidate density; at l. 6562 a regularized curve. App. C and Algorithm I.4 contain both meanings ($\widehat\nu_k^j$ and $\widehat a_{\nu,k}$, $\widehat\nu_{\rm in}$).

*Correction proposée :* Keep the hat for Fourier coefficients. Write proximal inputs as $\nu^{\rm in},q^{\rm in},m^{\rm in}$, as already done at l. 4666 for the Fourier blocks, and the raw candidate density of l. 5565 as $\nu^{\rm raw}$.

#### 36. PDF l. 161 — tex l. 567–567 — mineur — A2.2 Slow DR convergence
*Règle :* writing-rules.md §4 Standard names only; AGENTS.md style: one stable term for each object; define before use

*Passage :*
```latex
When the proximal map is differentiable at $z_*$, define its input derivative $R$ by
```
*Problème :* The matrix $R$ has two names, "input derivative" (lines 567, 4376, 4410, 4542) and "proximal derivative" (581, 749, 762, 4224). "Positive geodesic" (581) is not defined.

*Correction proposée :* "When the proximal map is differentiable at $z_*$, let $R=D\prox_{\gamma J}(z_*)$ be its Jacobian:". Use "the Jacobian $R$" at lines 581, 749, 762 and in the appendices. Replace "For a positive geodesic" by "If all nodal densities of the minimizing path are positive".

#### 37. PDF l. 172-174 — tex l. 582–584 — mineur — A2.2 Slow DR convergence
*Règle :* writing-rules.md §1 Do not restate a formula in words; §6 Say why a step is taken

*Passage :*
```latex
The identity $a(cq,c\widetilde m)=c\,a(q,\widetilde m)$ for $c>0$ shows that the action is linear along proportional changes of the pair.
```
*Problème :* "the action is linear along proportional changes of the pair" restates the homogeneity identity, and "therefore" skips the step from homogeneity to the zero eigenvalue. "positive action pair" is not defined; it means $q>0$.

*Correction proposée :* At $(q,\widetilde m)$ with $q>0$, put $s=\widetilde m/q$. Since $a$ is positively homogeneous of degree one, $\nabla a(cq,c\widetilde m)=\nabla a(q,\widetilde m)$ for $c>0$, and differentiating at $c=1$ gives $\nabla^2a(q,\widetilde m)\,(q,\widetilde m)^{\mathsf T}=0$. Hence the Hessian has the eigenvalue zero in direction $(1,s)$, which we call the flat direction of the pair.

#### 38. PDF l. 177-180 — tex l. 590–592 — mineur — A2.2 Slow DR convergence
*Règle :* writing-rules.md §3 No hedge without a number; §4 define every object; AGENTS.md style: one stable term

*Passage :*
```latex
A constraint-preserving error close to the flat directions receives little correction from either DR step.
```
*Problème :* "close to", "receives little correction" and "can decay slowly" are hedges without a quantity. "the flat subspace" is not defined. "constraint space", "constraint-preserving" and later "feasible direction" (621) are further names for $V_\beta$. "The relevant geometry" does not name the quantity, which is the angles between $V_\beta$ and the flat subspace.

*Correction proposée :* The flat subspace is $\ker(I-R)$; it contains the nodal-density perturbations and the flat directions $(1,s)$ of all action pairs. A vector $w\in V_\beta\cap\ker(I-R)$ satisfies $Tw=(I-R)w+P(2R-I)w=Pw=w$, so it is fixed by $T$. For the uniform path, \eqref{eq:rate} gives $\rho(T)=\cos^2\theta_{\min}$ when this exceeds $1/2$, which tends to one as the smallest angle $\theta_{\min}$ between $V_\beta$ and $\ker(I-R)$ tends to zero. These angles are measured in the scaled coordinates $(\nu,\widetilde m,q)$ and therefore depend on $\beta$.

#### 39. PDF l. 182-185 — tex l. 596–599 — mineur — A2.3 Choosing  and b
*Règle :* writing-rules.md §3 No vague wording; §1 do not restate a formula in words

*Passage :*
```latex
At a fixed minimizing path, $\beta$ and $b$ have distinct roles.
```
*Problème :* "have distinct roles" (line 596) is vague; the two following sentences already say what each parameter changes.

*Correction proposée :* At a fixed minimizing path, changing $\beta$ at fixed $b$ changes $V_\beta$ and the flat directions $(1,s)$ with $s=\sqrt\beta\,h\kappa$ in scaled coordinates. Changing $b$ at fixed $\beta$ changes only the factor $q/(q+b(1+s^2))$ and leaves $P$ and the flat directions unchanged. By \eqref{eq:b}, varying $\beta$ at fixed $b$ requires $\gamma=bh\beta/\dx$.

#### 40. PDF l. 190-191 — tex l. 605–606 — mineur — A2.3 Choosing  and b
*Règle :* writing-rules.md §3 No personifying verbs; §4 define before use

*Passage :*
```latex
The uniform geodesic isolates the effect of the grid and metric without density contrast.
```
*Problème :* "isolates the effect of the grid and metric" personifies the example and does not say what is computed. "density contrast" is used before $C=\nu_{\max}/\nu_{\min}$ is defined (line 764).

*Correction proposée :* At the uniform path all local blocks of $R$ are equal. Spatial Fourier and temporal sine transforms therefore reduce $T$ to small invariant blocks, and $\rho(T)$ depends only on $M$, $N$, $\beta$ and $b$.

#### 41. PDF l. 196-198 — tex l. 620–621 — mineur — A2.3 Choosing  and b
*Règle :* writing-rules.md §3 No hedge without a number; formulas instead of verbal mathematics

*Passage :*
```latex
An oscillatory density error can therefore satisfy conservation with very little scaled momentum.
```
*Problème :* "oscillatory density error" and "very little scaled momentum" are hedges, although the preceding formula gives the exact ratio. "the feasible direction" is a further name for $V_\beta$.

*Correction proposée :* Hence $|\widehat{\delta\widetilde m}_k^j|=\sqrt\beta\,|\widehat{\delta\nu}_k^{j+1}-\widehat{\delta\nu}_k^j|/(4\pi^2k^2)$. At fixed $\beta$, the scaled momentum of a perturbation in $V_\beta$ decreases as $k^{-2}$ relative to its density increment. Increasing $\beta$ increases this ratio, and therefore the angle between $V_\beta$ and the subspace $\delta\widetilde m=0$.

#### 42. PDF l. 199-200 — tex l. 623–624 — mineur — A2.3 Choosing  and b
*Règle :* AGENTS.md style: explain where each nontrivial assumption comes from and what it permits

*Passage :*
```latex
For odd $M$, the exact uniform-path calculation at $b=1$ gives
```
*Problème :* Line 624 restricts \eqref{eq:rate} to odd $M$ without saying why or whether the formula fails or is only unproved for even $M$ (the even case has an unpaired real Nyquist mode, lines 3685 and 6406).

*Correction proposée :* Add after \eqref{eq:rate}: "Appendix D assumes $M$ odd. [State here the reason, which should be the absence of the real Nyquist mode, and whether \eqref{eq:rate} holds or is only unproved for even $M$.] The geodesic tests of Section A4 use odd $M$ ($M=15$, $63$)."

#### 43. PDF l. 202-205 — tex l. 628–631 — mineur — A2.3 Choosing  and b
*Règle :* writing-rules.md §3 No hedge without a number; §1 do not restate a formula; §7 the text gives a short conclusion

*Passage :*
```latex
A small angle therefore gives slow convergence.
Increasing $\beta$ improves this rate until it reaches $1/2$; it does not cause a later deterioration in the uniform model.
```
*Problème :* "slow convergence", "improves this rate" and "later deterioration" restate \eqref{eq:rate} vaguely. "rate" here names the factor $\rho(T)$, which improves when it decreases. The sentence on Figure 1 (line 631) does not say what the figure shows.

*Correction proposée :* As $\theta_{\min}\to0$, $\cos^2\theta_{\min}\to1$, so $\rho(T)\to1$. Since $\theta_{\min}$ increases with $\beta$ (\cref{app:spectrum}), $\rho(T)$ is nonincreasing in $\beta$ and equals $1/2$ once $\cos^2\theta_{\min}\le1/2$. These are asymptotic factors, not error reductions guaranteed at each iteration. \Cref{fig:drangle} shows twenty linearized iterations at $\theta=10^\circ$, where $\cos^2\theta\approx0.97$ and $\|u^{20}\|_2\simeq0.551$, and at $\theta=45^\circ$, where $\cos^2\theta=1/2$ and $\|u^{20}\|_2\simeq9.6\cdot10^{-6}$.

#### 44. PDF l. 639 (Figure 1 caption, not line-numbered; page 11) — tex l. 708–712 — mineur — A2.3 Choosing  and b
*Règle :* writing-rules.md §7 Captions with formulas; AGENTS.md style: captions identify what each curve or point records

*Passage :*
```latex
Effect of the constraint angle in one uniform-path mode, with $b=1$.
```
*Problème :* The caption does not define $\theta$ (angle between the gray line and the horizontal axis) or say how the values $10^\circ$ and $45^\circ$ are chosen, nor relate $\theta$ to $\theta_{\min}$ of the text; "constraint angle" is vague.

*Correction proposée :* Linearized DR iteration in one Fourier--sine mode of the uniform path, $b=1$. Horizontal axis: unit direction in the $(\delta\nu,\delta q)$ plane, on which $R$ is the identity; vertical axis: scaled momentum $\delta\widetilde m$. Gray line: the constraint subspace of the mode, at angle $\theta$ to the horizontal axis; $\theta=10^\circ$ in (a) and $45^\circ$ in (b) [state whether these angles are prescribed or computed from $(M,N,\beta,k,n)$]. Both panels start from $\delta z^0=(1,0)$ and use the same scale. Blue dots: $u^\ell=RT^\ell\delta z^0$, $0\le\ell\le20$, joined in iteration order; $\|u^{20}\|_2$ is printed below each panel. These are linearized mode trajectories, not nonlinear geodesic solves.

#### 45. PDF l. 207-215 — tex l. 716–725 — mineur — A2.3 Choosing  and b
*Règle :* writing-rules.md §5 Headings name their subject; §1 do not restate a formula; §3 no hedge without a number; AGENTS.md style: distinguish proved results from heuristics

*Passage :*
```latex
This local rotation is exact, but its effect on the full nonuniform iteration is a geometric explanation, not a rate formula.
```
*Problème :* The heading "limits of increasing $\beta$" does not name the subject (rotation of the flat directions). Lines 721-724 use hedges without a quantity ("when $|s|$ is large", "become dominated", "can again be close", "receive little correction"), and the sentence "its effect ... is a geometric explanation" is ill formed. \eqref{eq:scaledkappa} repeats the definition of $\kappa$ in \eqref{eq:kappa}.

*Correction proposée :* Heading: "Nonuniform geodesics: rotation of the flat directions with $\beta$." In \eqref{eq:scaledkappa} write $s=\sqrt\beta\,h\kappa$ with $\kappa$ from \eqref{eq:kappa}. Replace lines 721-724 by: "The angle between $(1,s)$ and the momentum axis is $\arctan(1/|s|)$, which decreases as $\beta$ increases. Perturbations in $V_\beta$ satisfy $\delta\widetilde m^j=\sqrt\beta\,\C(\delta\nu^{j+1}-\delta\nu^j)+c^j\one$, so their scaled momentum also grows with $\beta$. In cells with large $|s|$ both directions approach the momentum axis, and the angle between $V_\beta$ and $\ker(I-R)$ may decrease. This is a heuristic explanation; we have no bound on $\rho(T)$ for nonuniform paths."

#### 46. PDF l. 215 — tex l. 726–726 — mineur — A2.3 Choosing  and b
*Règle :* §3 Register and wording (hedge without a number; verb giving intention to objects) (aussi : writing-rules.md §1 (delete announcements); §3 (no verbs of intention, no hedge without a number); writing-rules.md §3 No hedge without a number; no personifying verbs)

*Passage :*
```latex
The comparisons in \cref{sec:betasweep} favor intermediate values of $\beta$.
```
*Problème :* 'favor intermediate values of beta' names neither the tested values nor the criterion, and announces a later numerical result inside a theoretical remark.

*Correction proposée :* In \cref{sec:betasweep}, among the tested values of $\beta$, the smallest relative action gaps after 3000 iterations occur at $\beta=10^6$ or $\beta=3\cdot10^6$ (\cref{fig:betasweep}).

#### 47. PDF l. 216-219 — tex l. 728–731 — mineur — A2.3 Choosing  and b
*Règle :* writing-rules.md §3 No hedge without a number; §7 each numerical study ends with its conclusion; §1 name the precise quantity

*Passage :*
```latex
Increasing $b$ strengthens the local contraction perpendicular to each flat direction, but can produce oscillations in the DR iteration.
It need not improve convergence.
```
*Problème :* Lines 728-731 do not state what is measured or found: "strengthens", "can produce oscillations", "need not improve convergence" and "compare this dependence" are unquantified, and the subsection "Choosing $\beta$ and $b$" ends without the values used in Section A4.

*Correction proposée :* Increasing $b$ decreases the factor $q/(q+b(1+s^2))$ perpendicular to each flat direction. In the uniform mode at $\theta=45^\circ$, $b>1$ gives oscillating DR trajectories and $b=1$ leaves less error after twenty iterations than $b=3$ or $10$ (\cref{app:drillustrations}). In the nonuniform tests of \cref{sec:drtests}, at $\beta=10^6$, $b=3$ gives the fewest iterations per factor-ten residual decrease over $10^{-5}\ge r_\ell\ge10^{-9}$ among $b\in\{0.3,1,3,10\}$ for the three endpoint pairs (\cref{tab:drstep}). Action: add one sentence giving the values of $\beta$ and $b$ used in the other tests of Section A4 and the reason for this choice.

#### 48. PDF l. 227-231 — tex l. 748–752 — mineur — A2.4 DR convergence for entropic steps
*Règle :* writing-rules.md §6 Detailed derivations, no skipped steps; §3 no hedge without a number; AGENTS.md style: one stable term

*Passage :*
```latex
At the minimizer, these blocks give $\|T\|_2<1$, which is stronger than $\rho(T)<1$ because $\rho(T)\le\|T\|_2$.
```
*Problème :* Lines 750-752 state $\|T\|_2<1$ without the argument, and "the contraction factor can still approach one as the minimum density decreases" does not name the factor or the mechanism.

*Correction proposée :* Since $\nabla^2\phi$ is positive definite, each block $(I+\nabla^2\phi)^{-1}$ of $R$ is symmetric with eigenvalues in $(0,1)$, so $\|2R-I\|_2<1$. With $T=\tfrac12[I+(2P-I)(2R-I)]$ and $\|2P-I\|_2=1$, this gives $\|T\|_2\le\tfrac12(1+\|2R-I\|_2)<1$, hence $\rho(T)\le\|T\|_2<1$. The bound tends to one when $\min_i\nu_i\to0$, because the largest eigenvalue of $\nabla^2\phi(\nu_i,v_i)$ is at least $\omega/\nu_i$, so the smallest eigenvalue of $R$ tends to zero.

#### 49. PDF l. 232-234 — tex l. 754–757 — mineur — A2.4 DR convergence for entropic steps
*Règle :* writing-rules.md §3 No vague wording; formulas instead of verbal mathematics

*Passage :*
```latex
Balancing its two entries gives
```
*Problème :* "Balancing its two entries" does not state the condition imposed. "entropic metric" (line 754) is a new name for the norm \eqref{eq:metric} with weight $\beta$.

*Correction proposée :* To choose $\beta$ for the entropic step, consider uniform density and zero momentum, where $\nabla^2\phi=\diag(\omega,b)$. Setting $b=\omega$, that is $\beta=1/\tau$, gives $\nabla^2\phi=\omega I$, and then $v=m/\sqrt\tau$.

#### 50. PDF l. 242-245 — tex l. 769–771 — mineur — A2.4 DR convergence for entropic steps
*Règle :* writing-rules.md §1 Avoid ambiguous references; §4 Standard names only; §1 write the relation behind a comparison

*Passage :*
```latex
The exact local rate uses the actual minimizing density and momentum; the contrast formula is not a bound for every nonlinear entropic solve.
```
*Problème :* "It" (line 770) has no clear antecedent. "sufficient iteration count for a fixed error reduction" does not give the count. "the contrast formula" is an invented name. "is not a bound for every nonlinear entropic solve" does not say what is not bounded.

*Correction proposée :* \Cref{app:entropicbalance} obtains $\omega=\sqrt{\nu_{\min}\nu_{\max}}$ by minimizing over $\omega>0$ the upper bound on $\|T_{\rm model}\|_2$ derived there. With this $\omega$, $\lceil(\sqrt C+1)\ln10\rceil$ iterations of $\delta z\mapsto T_{\rm model}\delta z$ reduce $\|\delta z\|_2$ by a factor ten. The bound $\sqrt C/(1+\sqrt C)$ concerns $T_{\rm model}$, which uses $\nu^{\rm old}$ and zero momentum; it is not a bound on $\|T\|_2$ at the minimizer $(\nu^*,m^*)$ of the nonlinear entropic step.

### A3 Interior-point methods and validation

#### 51. PDF l. 301-307 — tex l. 899–903 — MAJEUR — A3.3 Interval validation and its scope
*Règle :* §4 Define every object before use; AGENTS.md style: state which solver quantity is being used

*Passage :*
```latex
Their difference bounds the primal--dual gap by $\eta$.
```
*Problème :* eta is introduced only implicitly in 'bounds the primal-dual gap by eta'; the candidate density and the multiplier chi at which the dual bound is evaluated are not identified, and the reason for normalizing to mass <nu^old> (feasibility of the conservation equation) is not given. The symbol eta also denotes the relative gap eta(V) of (comparison-gap).

*Correction proposée :* Let $\widehat\nu$ be the density returned by the solver and $\chi$ the multiplier obtained from its equality multipliers (\cref{app:records}). In 133-bit interval arithmetic with outward rounding, set $\nu=\avg{\nu^{\rm old}}\,\widehat\nu/\avg{\widehat\nu}$, so that $\avg\nu=\avg{\nu^{\rm old}}$ and the momentum \eqref{eq:elimination} is feasible. Enclose $J_\tau(\nu)$ and $D_\tau(\chi)$, and let $\eta_\tau$ be the upper endpoint of the enclosure of $J_\tau(\nu)-D_\tau(\chi)$. By \eqref{eq:gap}, $J_\tau(\nu)-H_\tau^*\le\eta_\tau$. (If $\eta_\tau$ is adopted, rename it in lines 905-918 and in the tables that use this eta.)

#### 52. PDF l. 304, 309-310 — tex l. 900–907 — MAJEUR — A3.3 Interval validation and its scope
*Règle :* §8 Claims and consistency; AGENTS.md (attach numerical claims to the operator convention); §4 one name per object

*Passage :*
```latex
It treats the previous density $\nu^{\rm old}$, time increment $\tau$, and operator symbol as exact data.
```
*Problème :* Line 907 says each certificate concerns the problem with fixed nu^old, tau and L, while appendix lines 5765-5768 state that the entropic interval certificates concern the supplied rounded Fourier symbol, not p(k)=-4 pi^2 k^2. The main text never says this, so the reader takes L to be the exact operator. 'previous density' (line 900) is also a second name for the 'prescribed density' (lines 278, 2062) and the 'supplied old density' (line 3070).

*Correction proposée :* The validation treats the stored arrays $\nu^{\rm old}$ and $\widehat\nu$, the time increment $\tau$ and the Fourier symbol supplied to the solver as exact data. For the entropic certificates this symbol is the rounded symbol of \cref{tab:operator-rounding}, not $p(k)=-4\pi^2k^2$; each certificate therefore concerns \eqref{eq:step} with $L$ replaced by the operator of that symbol. Use 'prescribed density' for $\nu^{\rm old}$ in all sections.

#### 53. PDF l. 320-339 — tex l. 924–957 — MAJEUR — A3.4 Conic form for the geodesic comparison
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols; AGENTS.md style: never rely on the reader to infer a change in meaning

*Passage :*
```latex
Set $v^j=m^j/h$.
```
*Problème :* v is the √β-scaled momentum of the entropic DR (ll. 511, 737) and, from l. 1945 and Algorithms I.3-I.5 (l. 6026), of the geodesic DR, which Secs. A2.1-A2.3 write m̃ (ll. 505, 582, 610). In (14) v=m/√τ. Here v^j=m^j/h, while (15) and (20) define v_0=C(ν-ν^old) and v_0^j=C(ν^{j+1}-ν^j) as unscaled momentum components (m^j=v_0^j+c_j1); by l. 935, v^j=h^{-1}v_0^j+c^j1, so v_0^j is not v^j at any index. In Part B, v=dm/dσ (l. 3343). The reader cannot tell from the letter whether v is scaled by √β, by 1/h, by 1/√τ, or not scaled.

*Correction proposée :* Reserve v for the sqrt(beta)-scaled momentum. Write the cell momentum rate as $w^j=m^j/h$, with the same symbol as at l. 1810 (see finding 15), and the mean-zero momentum as $m_0^j=\C(\nu^{j+1}-\nu^j)$ in (15), (20) and App. F.6.

#### 54. PDF l. 338 — tex l. 953–955 — MAJEUR — A3.5 Action evaluation for a prescribed path
*Règle :* §1 Remove a notation collision by changing a symbol; AGENTS.md style: one stable term/symbol for each object

*Passage :*
```latex
v_0^j=\C(\nu^{j+1}-\nu^j),\qquad
```
*Problème :* In (20), v_0^j=C(nu^{j+1}-nu^j) is the mean-zero part of the unscaled momentum m^j, whereas v^j=m^j/h in the preceding subsection; the free constant is c^j (scaled) at line 935 and c_j (unscaled, c_j=h c^j) here. The letter m_0 is already used for another object (lines 4711-4712).

*Correction proposée :* Rename $v_0$ to a symbol used nowhere else, for example $w^j=\C(\nu^{j+1}-\nu^j)$, in \eqref{eq:geovalue} and in lines 846-851, 957, 1701-1704, 1935-1938 and 5660-5665 (grep first); write $c_\star^j$ for the constant, $c_\star^j=-\avg{w^j/q^j}/\avg{1/q^j}$, $m^j=w^j+c_\star^j\one$, and keep $v$ only for scaled momenta ($v^j=m^j/h$).

#### 55. PDF l. 247-248 — tex l. 775–775 — mineur
*Règle :* writing-rules.md §3 No personifying verbs, no vague wording; §4 define acronyms before use

*Passage :*
```latex
The conic formulation provides a second solver for the signed diffusive problems and multipliers for independent objective bounds.
```
*Problème :* Line 775 gives a formulation the role of a solver ("provides a second solver"), "independent objective bounds" does not say independent of what, and the acronym IPM, used from Section A4 on, is not defined anywhere.

*Correction proposée :* We also write both problems as conic programs and solve them by an interior-point method (IPM). The IPM solutions are computed independently of DR, and the IPM dual multipliers are used in the objective bounds of \cref{sec:certificate}.

#### 56. PDF l. 267-268 — tex l. 822–823 — mineur — A3.1 Equivalent conic problem
*Règle :* writing-rules.md §1 Short sentences must form a connected argument; §5 connect facts to the larger argument

*Passage :*
```latex
No positive lower bound on $\nu$ has been added to the problem.
The scaling $m=\sqrt\tau\,v$ removes the explicit factor $\tau^{-1}$ from the action.
```
*Problème :* The paragraph ends with two isolated statements. The text does not relate the absence of a lower bound on $\nu$ to anything. The effect of $m=\sqrt\tau\,v$ belongs at line 802, where the substitution is made.

*Correction proposée :* At line 802: "Set $m=\sqrt\tau\,v$, so that $\tau^{-1}\A(\nu,m)=\A(\nu,v)$, and $z_i=\nu_i^{\rm old}$." Replace line 822 by: "The cones impose only $\nu\ge0$; the positivity of the minimizer $\nu^*$ follows from \cref{prop:positive}, not from an added constraint." Delete line 823.

#### 57. PDF l. 269-273 — tex l. 826–830 — mineur — A3.1 Equivalent conic problem
*Règle :* §1 Base style (remove a notation collision by changing a symbol); AGENTS.md style: use one stable term for each object (aussi : writing-rules.md §3 No unexplained jargon; §5 Tools are explained; §6 Say why a step is taken)

*Passage :*
```latex
It also uses a positive scaling $s_i=\sqrt{\nu_i^{\rm old}}$ at each node.
```
*Problème :* s=m̃/q is the slope of the flat direction (ll. 582, (12), 4232, 4492). Here s_i=√ν_i^old is a node scaling with S=diag(s_i); Algorithm I.12 and Table 41 call the same scaling d_i=√ν_i^old (l. 6301), so one object has two names. s is also the dual exponent s(χ) (31), the log-density s=log q (l. 4074, Algorithm I.9), the negative part s_- (l. 5673), the Clarabel slack s in Ax+s=b (l. 6157) and a semigroup time (ll. 3234-3245).

*Correction proposée :* Write the node scaling as $d_i=\sqrt{\nu_i^{\rm old}}$ and $D=\diag(d_i)$, as in Algorithm I.12, and the scaled matrix as $D^{-1}LD$. Keep s for the slope.

#### 58. PDF l. 275-276 — tex l. 833–834 — mineur — A3.1 Equivalent conic problem
*Règle :* writing-rules.md §3 No hedge without a number; §1 write the relation behind a comparison (aussi : §3 hedge without a number; §1 write the relation behind a comparison)

*Passage :*
```latex
The spatial-size test in \cref{tab:flowgridsize} shows approximately cubic growth in solve time.
```
*Problème :* "approximately cubic growth in solve time" gives no exponent and no range of $M$, and the table does not support it as stated: total solve time grows by factors 10, 7.6, 11.6, 12.9 at successive doublings of $M$ (an exponent of 2.9 to 3.7), while per IPM iteration the factors are 6.0, 7.9, 9.9, 9.8.

*Correction proposée :* Each IPM iteration factorizes a system containing the dense $M\times M$ matrix $L$, at cost $O(M^3)$. In \cref{tab:flowgridsize}, from $M=128$ to $M=2048$ the solver time grows from 0.033 s to 374 s, by factors between 7.6 and 12.9 at each doubling of $M$; per IPM iteration the factors lie between 6 and 10.

#### 59. PDF l. 275-276; 298-300 — tex l. 833–895 — mineur — A3.1 Equivalent conic problem
*Règle :* §5 Methods and experiments in separate sections (aussi : §3 No hedge without a number; §1 name the precise quantity; §3 vague wording; §4 tables self-explanatory)

*Passage :*
```latex
The baseline check in \cref{tab:reporteddual} detects violations at the precision considered here.
```
*Problème :* Section A3 states results measured in later experiments: the cubic growth in solve time (l.834, from Table 22 of Section A5.2) and the baseline dual check of Table 3 (l.881), whose baseline trajectories are defined only in Section A5.1; 'detects violations at the precision considered here' also gives no number.

*Correction proposée :* In Section A3.2 keep the method statement ('A solver-reported dual objective is not a lower bound when conic constraints hold only up to a residual; we therefore evaluate \eqref{eq:dual}, a lower bound for every multiplier in exact arithmetic'). Move the Table 3 sentence and the solve-time growth statement to Sections A5.1 and A5.2, or give forward references and the count of violations found.

#### 60. PDF l. 278-279 — tex l. 838–839 — mineur — A3.2 Objective upper bound and dual lower bound
*Règle :* §1 Base style (name the precise quantity); §4 define every object before use

*Passage :*
```latex
For the entropic problem \eqref{eq:step}, we evaluate a feasible candidate and the dual functional \eqref{eq:dual}.
```
*Problème :* The passage does not say what the 'feasible candidate' is (a density? a density-momentum pair? which solver output?). 'Evaluate a candidate' does not say which quantity is evaluated (J_tau(nu), defined only in the next paragraph). 'its objective error' has an ambiguous 'its'. Both (16) and (17) are cited before they are defined.

*Correction proposée :* For the entropic problem \eqref{eq:step}, let $\nu\in\mathcal P_M$ be an approximate minimizing density. The reduced objective $J_\tau(\nu)$ defined below is an upper bound on $H_\tau^*$, and the dual functional $D_\tau(\chi)$ in \eqref{eq:dual} is a lower bound for every $\chi$. \Cref{prop:gap} converts the computable difference $J_\tau(\nu)-D_\tau(\chi)$ into bounds on $J_\tau(\nu)-H_\tau^*$ and on $\normone{\nu-\nu^*}$.

#### 61. PDF l. 282-285 — tex l. 846–854 — mineur — A3.2 Objective upper bound and dual lower bound
*Règle :* §6 Detailed derivations, no skipped steps; §1 do not restate a formula; §1 remove a notation collision by changing a symbol

*Passage :*
```latex
All feasible momenta have the form $v_0+c\one$.
```
*Problème :* Lines 846-854 skip the justification of the feasible set (ker L = R1, avg(nu-nu^old)=0) and of the formula for c, whereas the analogous formula is justified at line 957. The symbol v_0 denotes an unscaled momentum although v denotes the scaled momentum m/sqrt(tau) at line 802 and v^j=m^j/h at line 924. Line 854 states the feasibility only vaguely instead of naming the needed hypothesis.

*Correction proposée :* For $\nu>0$, set $w_0=\C(\nu-\nu^{\rm old})$ (use a symbol that does not collide with $\widehat m_0$ of lines 4711-4712 or with the scaled $v$). If $\avg\nu=\avg{\nu^{\rm old}}$, then $Lw_0=\nu-\nu^{\rm old}$; since $\ker L=\R\one$, the feasible momenta are $w_0+c\one$, $c\in\R$. The map $c\mapsto\A(\nu,w_0+c\one)$ is a strictly convex quadratic, and its minimizer gives \eqref{eq:elimination}: $m=w_0+c\one$, $c=-\avg{w_0/\nu}/\avg{1/\nu}$. Replace line 854 by: 'The momentum $m$ is feasible in exact arithmetic when $\avg\nu=\avg{\nu^{\rm old}}$.'

#### 62. PDF l. 288-289 — tex l. 856–861 — mineur — A3.2 Objective upper bound and dual lower bound
*Règle :* §3 Formulas instead of verbal mathematics; §1 name the precise quantity

*Passage :*
```latex
Adding a constant to $\chi$ leaves $D_\tau$ unchanged, so restricting the dual search to mean-zero multipliers does not change its best lower bound.
```
*Problème :* The invariance D_tau(chi+c1)=D_tau(chi) holds only because <nu^old>=1 and L1=0; neither is stated, and 'multiplier' does not say of which constraint (the conservation equation Lm=nu-nu^old). 'dual search' and 'its best lower bound' are informal.

*Correction proposée :* For a multiplier $\chi\in\R^M$ of the conservation equation $Lm=\nu-\nu^{\rm old}$, define \eqref{eq:dual}. Since $\avg{\nu^{\rm old}}=1$ and $L\one=0$, $D_\tau(\chi+c\one)=D_\tau(\chi)$ for every $c\in\R$. Hence $\sup_\chi D_\tau(\chi)=\sup_{\avg\chi=0}D_\tau(\chi)$, and the multipliers used below are centered.

#### 63. PDF l. Table 3 (after line 300) — tex l. 884–895 — mineur — A3.2 Objective upper bound and dual lower bound
*Règle :* §4 Tables are self-explanatory; AGENTS.md style: captions identify what each column records; §5 methods and experiments in separate sections

*Passage :*
```latex
Baseline steps & Reported dual above primal upper bound & Largest excess\\
```
*Problème :* The headers do not state that the first two columns count steps and that the third is a difference; the caption does not say on which scale the excess is measured (H_tau, or the conic objective M(H_tau-1)) nor how the reported dual is converted, and 'a feasible primal objective' does not name J_tau(nu).

*Correction proposée :* Headers: 'Steps' & 'Steps with reported dual $>$ upper bound' & 'Largest excess'. Caption: add 'The columns count the baseline steps, count the steps whose solver-reported dual objective, converted to the scale of $H_\tau$, exceeds an interval upper bound on $J_\tau(\nu)$ at the accepted density, and give the largest difference (reported dual minus upper bound). Since $J_\tau(\nu)\ge H_\tau^*$, a positive difference shows that the reported value is not a lower bound on $H_\tau^*$.' State the scale of the excess after checking it against the records of \cref{app:records}.

#### 64. PDF l. 316-318 — tex l. 917–920 — mineur — A3.3 Interval validation and its scope
*Règle :* §3 No vague wording, no hedge without a number; §5 connect facts to the larger argument (aussi : §3 Formulas instead of verbal mathematics)

*Passage :*
```latex
This bound resolves entries of order one but gives no relative accuracy for an entry of size $10^{-10}$.
```
*Problème :* 'resolves entries of order one' and 'no relative accuracy' do not state the relative error, and the remark does not say why eta=1e-16 is chosen.

*Correction proposée :* For example, $M=128$ and $\eta=10^{-16}$, comparable to the gap bounds of \cref{tab:baseline-validation}, give $\|\nu-\nu^*\|_\infty\le 1.8\cdot10^{-6}$. For an entry $\nu_i^*=1$ this is a relative error of at most $1.8\cdot10^{-6}$. For an entry $\nu_i^*=10^{-10}$, the bound exceeds the entry by a factor $1.8\cdot10^{4}$ and determines neither its value nor its positivity.

#### 65. PDF l. 321-331 — tex l. 925–943 — mineur — A3.4 Conic form for the geodesic comparison
*Règle :* AGENTS.md style: use one stable term for each object; §4 Different objects, different symbols

*Passage :*
```latex
For each cell and node, introduce an epigraph variable $\zeta_i^j\ge a(q_i^j,v_i^j)$.
```
*Problème :* The geodesic action epigraph is ζ here and θ in Algorithm I.6 (ll. 6137-6156); the entropic action epigraph is t_i in (14) and θ_i in Algorithm I.12 (l. 6309). ζ also names the subgradient component in (22) (also App. B.3 and l. 4405), the ratio ζ=v/q (ll. 4417-4422), test functions (ll. 3446, 7449-7486, 7738) and the curve ζ^ℓ (l. 6967). θ also names the angles θ_min, θ_{k,n} (l. 623, App. D), an eigenvalue (l. 4474), a reduction factor (l. 4574) and the simplex threshold of Algorithm I.1.

*Correction proposée :* Use one symbol for the action epigraph in (14), (19) and Algorithms I.6 and I.12, for example $t_i^j$, and keep theta for angles. Rename the subgradient component of (22) so that zeta is not reused.

#### 66. PDF l. 326, 337-339 — tex l. 935–957 — mineur — A3.4 Conic form for the geodesic comparison
*Règle :* AGENTS.md style: use one stable term for each object

*Passage :*
```latex
c_j=-\frac{\avg{v_0^j/q^j}}{\avg{1/q^j}},\qquad
```
*Problème :* The free constant of time cell j is written c^j at l. 937 and c_j in (20) and l. 957, whereas every other cell quantity carries the cell index as a superscript.

*Correction proposée :* Write $c^j$ in (20) (ll. 954-955) and at l. 957, and in Algorithm I.6 if it uses c_j.

#### 67. PDF l. 327-329 — tex l. 939–941 — mineur — A3.4 Conic form for the geodesic comparison
*Règle :* §3 Formulas instead of verbal mathematics; §3 no verbs giving intentions to objects; §4 define terms

*Passage :*
```latex
The range and kernel of $L$ make these affine constraints equivalent to the original conservation law.
```
*Problème :* The equivalence of the displayed constraints with the conservation law is asserted in words ('range and kernel ... make'), without using ker L = R1 and avg(nu^{j+1}-nu^j)=0; 'closed action at zero' is not defined in the main text; the identity hA(q,v)=h^{-1}A(q,m) follows from v=m/h and quadratic homogeneity in the momentum, not from the minimization over zeta alone.

*Correction proposée :* For $\nu^j,\nu^{j+1}\in\mathcal P_M$, $\avg{\nu^{j+1}-\nu^j}=0$, so $L\C(\nu^{j+1}-\nu^j)=\nu^{j+1}-\nu^j$. Since $\ker L=\R\one$, the solutions of $Lm^j=\nu^{j+1}-\nu^j$ are $m^j=\C(\nu^{j+1}-\nu^j)+hc^j\one$, $c^j\in\R$, that is, the displayed constraint for $v^j=m^j/h$. For fixed $(q^j,v^j)$, the minimum of $h\dx\sum_i\zeta_i^j$ under \eqref{eq:geocone} is $h\A(q^j,v^j)$, which equals $h^{-1}\A(q^j,m^j)$ because $v^j=m^j/h$. At $q_i^j=0$, \eqref{eq:geocone} forces $v_i^j=0$ and $\zeta_i^j\ge0$, which is the closed action $a(0,0)=0$.

#### 68. PDF l. 330-334 — tex l. 943–947 — mineur — A3.4 Conic form for the geodesic comparison
*Règle :* §1 Short sentences must form a connected argument; §4 standard names only / different objects, different symbols (aussi : writing-rules.md §5 (methods and experiments separate; side material as remarks; algorithms in pseudocode))

*Passage :*
```latex
The recorded implementation minimizes $\sum_{j,i}\zeta_i^j$ and multiplies the reported objective by $h\dx$.
```
*Problème :* The epigraph variable is called zeta in this subsection and theta in Algorithm I.6; xi is introduced here only to point to the algorithm; 'recorded implementation' and 'inverse-operator constraints' are vague, the latter an invented name for the formulation with C instead of the constraint L m = nu^{j+1}-nu^j.

*Correction proposée :* \Cref{alg:geo-ipm} solves this conic problem with Clarabel; it minimizes $\sum_{j,i}\zeta_i^j$ and multiplies the optimal conic value by $h\dx$ to obtain the action. Use $\zeta$ also in \cref{alg:geo-ipm} (instead of $\theta$), and introduce the code variable $\xi=-m/h$ only there. Replace 'the inverse-operator constraints displayed above' by 'the constraints on $v^j$ displayed above, which involve $\C$ instead of $L$'.

#### 69. PDF l. 339-340 — tex l. 958–958 — mineur — A3.5 Action evaluation for a prescribed path
*Règle :* §3 Exact terms (say exactly what a technique achieves) (aussi : §4 Define every object before using it; AGENTS.md style: define acronyms before use)

*Passage :*
```latex
This calculation permits the same action evaluation for DR and IPM density arrays.
```
*Problème :* 'permits' is vague, and 'the same action evaluation' suggests that DR and IPM paths are treated identically. In fact the density paths come from different constructions (projection plus a single mixture for DR; Algorithm I.7's candidate search for IPM).

*Correction proposée :* Since \eqref{eq:geovalue} depends only on the density path, it gives the least action of any positive unit-mass path; \cref{sec:geocompare} applies it to the paths built from the DR and IPM outputs.

#### 70. PDF l. 340-342 — tex l. 959–961 — mineur — A3.5 Action evaluation for a prescribed path
*Règle :* §4 Different objects, different symbols (aussi : writing-rules.md §1 (remove a notation collision by changing a symbol); §4 Define every object before using it)

*Passage :*
```latex
The primal value $V=\sum_j h^{-1}\A(q^j,m^j)$ and the dual value $D_G(\chi)$ from \cref{app:geodual} satisfy
```
*Problème :* V is the action of an admissible path (ll. 959, 996, 1019-1056, Tables 4-5). V_β=S_β-x_* is the direction space of the constraints (l. 571, App. B.4-B.6); V is the external potential of ℰ_c (l. 3363 and Table 1 'V=W=0'); V is the input of the weighted proximal map (l. 4167); V is the entropic objective in Algorithms I.8, I.12, I.14 (ll. 6215, 6340, 6410).

*Correction proposée :* Keep V for the primal action value. Write the direction space as $\mathcal S_\beta^0$ and the external potential as $V_{\rm ext}$.

### A4 Signed diffusive geodesics: accuracy and profiles

#### 71. PDF l. 390-396 — tex l. 1017–1027 — MAJEUR — A4.2 Convergence in iterations and elapsed time
*Règle :* §1 Base style (remove a notation collision by changing a symbol; name the precise quantity); §4 Different objects, different symbols (aussi : §1 Name the precise quantity; §4 define every object; §1 Remove a notation collision by changing a symbol; §4 different objects, different symbols)

*Passage :*
```latex
\eta(V)=\frac{V-D_{\rm ref}}{D_{\rm ref}}.
```
*Problème :* η(V) in (21) is a relative geodesic action gap. η is already the geometric rate factor ρ(T)<η<1 (l. 577, App. B.5), and l. 903 defines η as the absolute interval gap bound of one entropic step, used in (18), in the remark at l. 918 and in the column 'Maximum η' of Table 20. Further meanings: η_IPM^up (l. 1340), η=√C/(1+√C) (l. 4572), the decision value η(r) with η_acc, η_win (Algorithm I.13), η_ℓ (l. 6815), a curve or measure in d_X(μ,η) and d_{-(r+2)}(α,η) (ll. 3259-3266, where α is also a measure), a test function (ll. 7146-7168, 7664) and the mollifier η_ε (l. 7593). The column 'Maximum η' of Table 20 cannot be identified as the absolute or the relative gap from the table alone.

*Correction proposée :* Reserve eta for the absolute gap bound of l. 903. Write (21) as $\operatorname{gap}_{\rm rel}(V)=(V-D_{\rm ref})/D_{\rm ref}$ and use the same name for the relative gaps $\eta_{\rm IPM}^{\rm up}$ and $g_N$. Write rate factors as $c\in(\operatorname{spr}(T),1)$. Label the Table 20 column 'Maximum absolute gap bound'.

#### 72. PDF l. 404-407 — tex l. 1036–1041 — MAJEUR — A4.2 Convergence in iterations and elapsed time
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols

*Passage :*
```latex
\bar\nu^j=(1-\varepsilon)\rho^j+\varepsilon\one,
```
*Problème :* ε=10^{-12} is here the mixture weight of the action-evaluation path. From (26) ε is the offset of the entropic initial data (10^{-3} to 10^{-8}) in Tables 18, 20, 21, 25, 38, Figs. 13-16 and the notebook table (l. 5964); App. I.3 (l. 5946) then reintroduces 'ε=10^{-12} is the weight of the mixture' in the same appendix where l. 5964 sets ε=10^{-3}. Algorithm I.1 writes the same mixture weight with another glyph, ϵ=10^{-12} (ll. 5981-5993), while ϵ_i are inner tolerances (Algorithms I.3, I.9) and ϵ is a mixture parameter in App. A.3 (l. 3959); ε_ℓ bounds residuals (l. 4109), ε_DR is a tolerance (Algorithms I.5, I.10), and ε is generic in Part B proofs.

*Correction proposée :* Write the mixture weight as $\varepsilon_{\rm mix}=10^{-12}$ at ll. 1038-1041, 5946 and in Algorithms I.1 and I.7, where epsilon also appears with a second glyph. Keep epsilon for the offset of (26).

#### 73. PDF l. 416-417 — tex l. 1057–1057 — MAJEUR — A4.2 Convergence in iterations and elapsed time
*Règle :* AGENTS.md style: state which solver quantity is used and describe the operation explicitly; §8 claims and consistency

*Passage :*
```latex
For IPM, \cref{alg:geo-candidates} selects a positive unit-mass density path, and \eqref{eq:geovalue} recomputes its momentum.
```
*Problème :* Algorithm I.7 takes the least-action candidate among: the clipped path; mixtures with the uniform path and with the linear interpolation for 25 weights 10^{-k/2}, 8<=k<=32; and the slack path. The DR path uses one mixture with epsilon=1e-12. The DR and IPM values of V in Figure 2 and Tables 4-5 are therefore obtained by different, asymmetric constructions, and the main text does not say so (line 958 even says 'the same action evaluation').

*Correction proposée :* For IPM, \cref{alg:geo-candidates} clips the final density iterate at zero and renormalizes each interior row; it then forms mixtures with the uniform path and with the linear interpolation, with weights $10^{-k/2}$, $8\le k\le32$, adds the slack path when all slacks are positive, and keeps the candidate of least action, computed with \eqref{eq:geovalue}. The DR path uses the single weight $\varepsilon=10^{-12}$, so the two values of $V$ come from different path constructions.

#### 74. PDF l. Table 4 caption (after line 421, ~1038 of text file) — tex l. 1064–1077 — MAJEUR — A4.2 Convergence in iterations and elapsed time
*Règle :* §4 Tables are self-explanatory; AGENTS.md style: captions identify what each entry records (aussi : §4 tables self-explanatory; AGENTS.md style: captions with sampling, aggregation and stopping tolerances)

*Passage :*
```latex
IPM entries use runs whose final evaluated action meets the threshold and the median time of three runs. Timing inclusions and exclusions are specified above.
```
*Problème :* The caption does not identify which IPM run is reported when several tolerances meet $\eta(V)\le10^{-8}$, and it depends on the text ('specified above') for the timing conventions.

*Correction proposée :* Elapsed time to reach $\eta(V)\le10^{-8}$, $M=63$, $N=64$. DR ($\beta=10^6$, $b=1$): time at the first checkpoint (iteration 1 or a multiple of 100) with $\eta(V)\le10^{-8}$, an upper estimate of the first crossing. IPM: median over three runs of the run with [state the rule, e.g. the largest stopping tolerance among $10^{-4},10^{-6},10^{-8},10^{-10}$ whose final $\eta(V)\le10^{-8}$, and give it for each pair]; setup and factorization included, matrix assembly and evaluation of $V$ excluded; the computation of $D_{\rm ref}$ is excluded for both methods.

#### 75. PDF l. 427-433 — tex l. 1129–1135 — MAJEUR — A4.2 Convergence in iterations and elapsed time
*Règle :* §1 Name the precise quantity; §4 one symbol for one object; §3 no verbs giving intentions to objects

*Passage :*
```latex
For these grids, $D_{\rm ref}$ in \eqref{eq:comparison-gap} is the final dual value of the listed IPM solve.
```
*Problème :* At line 1129, $D_{\rm ref}$ is redefined (final dual value of the timed IPM solve, not a separate run at $10^{-12}$) under the same symbol, 'final dual value' is ambiguous, 'Separate dual optimizations' is undefined, and the text does not say that the IPM entry of $\eta(V)$ is that solve's own primal-dual gap.

*Correction proposée :* For these grids, take $D_{\rm ref}=D_G(\chi)$ of \eqref{eq:geodual}, with $\chi$ obtained by the multiplier conversion of \cref{alg:geo-ipm} from the final iterate of the listed IPM solve, and use it for both methods on the same pair and grid. The IPM entry of $\eta(V)$ is therefore the relative primal-dual gap of that solve, and the difference between the DR and IPM entries equals $(V_{\rm DR}-V_{\rm IPM})/D_{\rm ref}$. Since the runs are not stopped at a common accuracy, \cref{tab:geofine} gives for each run its final $\eta(V)$ and its time. Use a distinct symbol (e.g. $D_{\rm ref}^{\rm fine}$) or say that this redefines $D_{\rm ref}$. Delete 'Separate dual optimizations are excluded' or define it.

#### 76. PDF l. 440-445 — tex l. 1172–1177 — MAJEUR — A4.2 Convergence in iterations and elapsed time
*Règle :* §1 Delete editorial history; §8 implementation matches the text; §1 name the precise object (aussi : writing-rules.md §1 (delete editorial history); §5 (side material as remarks); §8 (implementation matches the text); §4 (standard names))

*Passage :*
```latex
The archived figures and timing tables retain their original kernels; this check does not retroactively certify every earlier proximal call.
```
*Problème :* Lines 1173-1177 are written as revision history ('were revised', 'historical', 'archived', 'retroactively'), do not identify which figures and tables use the fixed-iteration scalar solver, and give no ratio for 'higher recorded cost'.

*Correction proposée :* \Cref{fig:geocompare,fig:betasweep,fig:drbcomparison} and \cref{tab:geotarget,tab:geofine,tab:betatarget,tab:drstep} use the fixed-iteration scalar solver (Remark 'Historical geodesic kernel' following \cref{alg:geo-prox}). \Cref{tab:checked-prox} compares it, after 3000 DR iterations, with the residual-checked solver of \cref{alg:geo-prox} (explicit zero branch, safeguarded Newton steps, residual test of \cref{prop:prox-error}): the zero sets coincide, the final densities differ by at most $1.64\cdot10^{-12}$ in maximum norm, and the residual-checked solver takes $1.3$ to $2.0$ times longer. This comparison concerns these three runs and does not bound the error of each proximal call in the other experiments.

#### 77. PDF l. 454-455 — tex l. 1205–1227 — MAJEUR — A4.3 Effect of the momentum weight
*Règle :* §8 consistency between text, tables and figures; §7 tables (aussi : §8 Consistency between sections, claims supported by results; §1 name the precise quantity)

*Passage :*
```latex
\Cref{tab:betatarget} identifies the weights that reach the target accuracy and their computational cost.
```
*Problème :* Table 7 lists only beta=10^6 and 3*10^6, yet Fig. 3(b) shows that the peaked pair at beta=3*10^5 ends at gap 2.75e-10, below 1e-8. The stored sweep (data/beta_sweep.json) gives its first saved evaluation <=1e-8 at iteration 1600, 1.30 s. The table is incomplete, and the sentence claims it lists every weight that reaches the target.

*Correction proposée :* Add the row 'Peaked & $3\cdot10^5$ & 1600 & 1.30' to \cref{tab:betatarget}, or restrict the sentence: 'For $\beta\in\{10^6,3\cdot10^6\}$, \cref{tab:betatarget} gives the first saved iteration with relative gap at most $10^{-8}$ and its time.'

#### 78. PDF l. 456-457 — tex l. 1207–1207 — MAJEUR — A4.3 Effect of the momentum weight
*Règle :* §3 No hedge without a number; §8 no claim stronger than the evidence (aussi : §3 vague wording; §1 name the precise quantity)

*Passage :*
```latex
The smallest final gaps reach the precision scale of the reference bound and cannot be ranked reliably.
```
*Problème :* 'The precision scale of the reference bound' is undefined and has no numerical value, and the values concerned are not named.

*Correction proposée :* The binary64 evaluation of $\eta(V)$ has an estimated absolute error $\delta=\dots$ [value and source]. The final values for the peaked pair at $\beta=10^6$ and $3\cdot10^6$ ($2.00\cdot10^{-11}$ and $1.98\cdot10^{-11}$) differ by less than $\delta$ and are not ordered by this test.

#### 79. PDF l. 458-463 — tex l. 1272–1278 — MAJEUR — A4.4 Effect of the proximal parameter
*Règle :* §8 Consistency between sections; §5 When a choice removes the reason for a construction, give the remaining reason; §7 Each numerical study ends with its conclusion

*Passage :*
```latex
Among the tested values, $b=3$ gives the fastest late residual decay for each pair.
```
*Problème :* Section A4.4 finds b=3 fastest on the late residual interval for all three pairs, but the text does not say why the other DR experiments keep b=1, nor how this relates to the uniform-mode ranking b=1 before b=3 of Appendix D.2 (l. 5064), and the numerical conclusions do not mention b.

*Correction proposée :* After line 1277, state the reason for keeping b=1 in the other DR experiments (to be supplied by the authors), state whether those experiments were repeated with b=3, and add that the uniform-mode ranking of \cref{app:drillustrations} concerns one mode after twenty iterations and does not apply to these nonuniform paths. Add one sentence on b to the numerical conclusions.

#### 80. PDF l. 459-460 — tex l. 1275–1275 — MAJEUR — A4.4 Effect of the proximal parameter
*Règle :* §4 Define every object before use; §7 precise test descriptions

*Passage :*
```latex
\Cref{tab:drstep,fig:drbcomparison} compare the fitted iteration counts for a factor-ten residual decrease over $10^{-5}\ge r_\ell\ge10^{-9}$.
```
*Problème :* The paper defines no fit ('fitted' appears only here and in the two captions). The reader cannot tell how the reported counts are computed (least-squares slope of log10 r_l against l, or a first-passage ratio) or on which iterations (every iteration, or the saved ones).

*Correction proposée :* Define the procedure before the table, for example: 'Let $\ell_a$ and $\ell_b$ be the first iterations with $r_\ell\le10^{-5}$ and $r_\ell\le10^{-9}$. The count reported in \cref{tab:drstep} is $(\ell_b-\ell_a)/4$, the number of iterations per factor-ten decrease of $r_\ell$ over this interval.' (Adapt to the procedure actually used, e.g. a least-squares slope of $\log_{10}r_\ell$ against $\ell$, and state which iterations are used.)

#### 81. PDF l. 467, 473-474 — tex l. 1324–1333 — MAJEUR — A4.5 Validated IPM geodesics and density profiles
*Règle :* §4 Define every object before using it; AGENTS.md style: one stable term for each object

*Passage :*
```latex
The action calculation uses the saved positive candidate densities, normalized to unit mass, and the momenta in \eqref{eq:geovalue}.
```
*Problème :* The object whose action is bounded and which is plotted and compared with DR is never defined in this section, and the section does not cite \cref{alg:geo-candidates}. It has seven names: 'corrected candidates' (1324), 'saved positive candidate densities' (1333), 'IPM candidate densities' (1372), 'this positive candidate' (1377), 'positive unit-mass candidates' (1462), 'normalized IPM candidate' (1494) and 'plotted positive candidates' (1538). From these names the reader cannot tell that the path is obtained from $\nu_{\rm raw}$ by clipping and row normalization, by a mixture $(1-\epsilon)\nu_{\rm clip}+\epsilon B$, or from the slack path.

*Correction proposée :* Before the defects (after line 1326), add: "Let $\nu_{\rm IPM}$ be the positive unit-mass density path that \cref{alg:geo-candidates} selects from the raw IPM output (clipped path, positive mixture, or slack path); we call it the IPM candidate." Then use only 'IPM candidate' at lines 1324, 1333, 1372, 1377, 1462, 1494 and 1538, and delete the later definition 'let $\nu_{\rm IPM}$ be this positive candidate' at line 1377.

#### 82. PDF l. 475-479 — tex l. 1335–1341 — MAJEUR — A4.5 Validated IPM geodesics and density profiles
*Règle :* 1 Remove a notation collision by changing a symbol; 3 No unexplained jargon (aussi : 1 Do not restate a formula in words; 5 Connect facts to the larger argument)

*Passage :*
```latex
For the action bounds, the normalized binary64 input densities define exact unit-mass data.
```
*Problème :* The main text does not say that every stored density array, endpoints included, is divided by its mean in exact arithmetic, so $E_{M,N}$ in the display refers to the normalized endpoints; the term 'binary64' is used where line 980 says 'double precision'.

*Correction proposée :* Each stored double-precision density array $a^j$, $0\le j\le N$, is treated as exact real data and replaced by $\bar\nu^j=a^j/\avg{a^j}$, which has unit mass in exact arithmetic (\cref{app:geointerval}). In the display, $E_{M,N}$ is the minimum of \eqref{eq:geodesic} for the endpoints $\bar\nu^0,\bar\nu^N$.

#### 83. PDF l. 476-479 — tex l. 1337–1341 — MAJEUR — A4.5 Validated IPM geodesics and density profiles
*Règle :* 4 Define every object before using it; 1 Name the precise quantity

*Passage :*
```latex
At 40 decimal digits, outward-rounded interval arithmetic encloses the action above and the analytic dual value below:
```
*Problème :* $V_{\rm up}$ and $D_{\rm lo}$ appear in the display but are defined only in \cref{app:geointerval}; 'the action' and 'the analytic dual value' do not name $V$ and $D_G(\chi)$.

*Correction proposée :* Let $V$ be the action of the IPM candidate with momenta \eqref{eq:geovalue}, and let $D_G(\chi)$ be the dual value \eqref{eq:geodual} at $\chi^j=-\C\psi^j$, where $\psi^j$ is the centered IPM equality multiplier of time level $j$. Interval arithmetic with 40 decimal digits and outward rounding encloses $V$ and $D_G(\chi)$; $V_{\rm up}$ is the upper endpoint of the enclosure of $V$ and $D_{\rm lo}$ the lower endpoint of the enclosure of $D_G(\chi)$.

#### 84. PDF l. 481-482 — tex l. 1344–1370 — MAJEUR — A4.5 Validated IPM geodesics and density profiles
*Règle :* §7 Each numerical study ends with its conclusion; §5 Connect facts to the larger argument (aussi : §7 Check results that look wrong and explain them)

*Passage :*
```latex
\Cref{tab:ipmvalidation} separates interval action bounds from floating-point constraint diagnostics on the raw solver arrays.
```
*Problème :* No sentence states what Table 9 establishes. The text also does not say what role $\delta_{\rm mass}$ and $\delta_{\rm cons}$ play, since the action bounds use the modified candidate and not the raw arrays. The reader is left to read eleven rows and draw a conclusion alone.

*Correction proposée :* After the reference to the table add: "For all eleven runs, $\eta^{\rm up}_{\rm IPM}\le4.7\cdot10^{-8}$, so the action of each IPM candidate is within this relative distance of the minimum $E_{M,N}$ for the normalized endpoints; the raw arrays satisfy unit mass and conservation to $\delta_{\rm mass}\le1.7\cdot10^{-15}$ and $\delta_{\rm cons}\le4.5\cdot10^{-11}$. The defects describe the solver output and do not enter the interval bounds."

#### 85. PDF l. 483-486 — tex l. 1372–1375 — MAJEUR — A4.5 Validated IPM geodesics and density profiles
*Règle :* §3 No hedge without a number; §8 No claim stronger than the evidence; §1 Connected argument (aussi : §3 hedge without a number)

*Passage :*
```latex
All three paths develop very small positive values in their interior, despite positive endpoints.
The logarithmic panels show these values without a display floor.
Finite IPM iterates do not identify exact zeros of a minimizing density.
```
*Problème :* 'Very small positive values' gives no number; the sentences are not linked; the text does not say whether these values come from the raw IPM density or from a positive mixture selected by \cref{alg:geo-candidates}.

*Correction proposée :* Replace the three sentences by: "\Cref{fig:ipmgeoprofiles} shows the IPM candidates at the nine times $t=j/N$, $j=0,N/8,\ldots,N$. At interior times the smallest entries are of order [value read from the saved arrays, per pair] although both endpoints are positive. Interior-point iterates keep the density slacks strictly positive, so these values do not show whether the minimizer vanishes at these nodes." Report the smallest interior entry of each pair, and the selected candidate type and its maximal change from the raw density, in \cref{tab:ipmvalidation}.

#### 86. PDF l. 494-504 — tex l. 1470–1481 — MAJEUR — A4.6 IPM paths under grid refinement
*Règle :* 7 Each numerical study ends with its conclusion

*Passage :*
```latex
\subsection{IPM paths under grid refinement}\label{sec:ipmgeorefine}
```
*Problème :* The subsection concludes only on the peaked pair under time refinement; the spatial refinement of Figure 6 is neither quantified nor interpreted, and the diffuse pair is not discussed.

*Correction proposée :* Add a measure of the change under spatial refinement (for example the maximal $L^1$ difference of the candidates at common times for $M=63,127,255$), or state that none is computed. End the subsection with a conclusion of the form: "Doubling $N$ reduces $\Delta_N$ by the factors $\Delta_{64}/\Delta_{128}$ of \cref{tab:pathchecks} for the peaked and diffuse pairs; under spatial refinement [observed change]."

#### 87. PDF l. 498-499 — tex l. 1475–1478 — MAJEUR — A4.6 IPM paths under grid refinement
*Règle :* 1 Remove a notation collision by changing a symbol; 4 Define every object before using it

*Passage :*
```latex
\Delta_N=\max_{0\le j\le N}\normone{\nu_N^j-\nu_{2N}^{2j}}.
```
*Problème :* $\nu_N^j$ is undefined at this point and its subscript is read as a node index (\cref{sec:grid-notation}); it denotes the IPM candidate computed with $N$ time steps.

*Correction proposée :* Let $\nu_{(N)}^j$ be the density at time $j/N$ of the IPM candidate computed with $M=63$ and $N$ time steps. On the common time levels, $\Delta_N=\max_{0\le j\le N}\normone{\nu_{(N)}^j-\nu_{(2N)}^{2j}}$.

#### 88. PDF l. 505-531 — tex l. 1546–1705 — MAJEUR — A4.7 Zero entries in proximal outputs
*Règle :* §7 Each numerical study ends with its conclusion; §5 Connect facts to the larger argument

*Passage :*
```latex
The counts describe the stored proximal iterates and do not certify the zero set of an exact minimizer.
```
*Problème :* The subsection asks whether the minimizer has vacuum (1547) but never states what Table 11 and Figs. 7--8 show. All three DR outputs have exact zeros (61, 59, 26 entries). For the diffuse pair, the smallest positive entry is $2.3\cdot10^{-4}$, ten orders of magnitude above zero, while for the peaked and box pairs positive entries reach $10^{-14}$. These differences are not interpreted, and the subsection ends with the compatibility condition without returning to the question.

*Correction proposée :* Add after the table: "All three DR outputs contain exact zero density entries (\cref{tab:zeros}), and the IPM density at these entries is at most $7.8\cdot10^{-8}$ (\cref{tab:pathchecks}). For the diffuse pair the smallest positive entry is $2.3\cdot10^{-4}$, so the zero entries are separated from the positive entries. For the peaked and box pairs, positive entries of order $10^{-14}$ occur, so at residual $r_\ell<10^{-12}$ exact zeros cannot be distinguished from small positive values. These observations are consistent with a discrete minimizer with vacuum entries; they do not prove it."

#### 89. PDF l. 514-516 — tex l. 1557–1558 — MAJEUR — A4.7 Zero entries in proximal outputs
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols; §3 No hedge without a number

*Passage :*
```latex
At termination, the arrays $q^j$ and $(\nu^j+\nu^{j+1})/2$ are close but need not be identical.
```
*Problème :* In \cref{sec:proximal-zeros} $q^j$ denotes the independent weight variable of $X^\ell$ (line 496), whereas line 348 defines $q^j:=(\nu^j+\nu^{j+1})/2$; the 'midpoint defect' $|q^j-(\nu^j+\nu^{j+1})/2|$ therefore reads as identically zero. 'close' is not quantified in the sentence and the reason the arrays differ is not stated.

*Correction proposée :* In $X^\ell$ the weight, written $q_X^j$, is an independent variable; the relation $2q^j=\nu^j+\nu^{j+1}$ is imposed by the projection onto $\K$ and holds for $X^\ell$ only up to the residual $r_\ell$. The last column of \cref{tab:zeros} gives $\max_j\|q_X^j-(\nu_X^j+\nu_X^{j+1})/2\|_\infty$ over cells with two interior endpoints, at most $4.3\cdot10^{-14}$. Use the same notation in the caption of \cref{tab:zeros} and in the table header.

#### 90. PDF l. 519-525 — tex l. 1688–1698 — MAJEUR — A4.7 Zero entries in proximal outputs
*Règle :* §5 Connect facts to the larger argument; §1 Name the precise equation; §1 Remove a notation collision (aussi : writing-rules.md §5 (methods and experiments in separate sections; side material as remarks); §7 (each numerical study ends with its conclusion))

*Passage :*
```latex
At $(q,m)=(0,0)$, this gradient is undefined; stationarity must instead use the convex subdifferential
```
*Problème :* The paragraph states $\partial a(0,0)$ without saying what it is used for: it does not connect it to the zero branch of \eqref{eq:prox} that produces the exact zero weights of \cref{tab:zeros}; the gradient display for $q>0$ is not used; $\zeta$ is already the epigraph variable $\zeta_i^j$ of the conic formulation.

*Correction proposée :* At a zero midpoint weight the action density $a$ is not differentiable, so the proximal map \eqref{eq:prox} involves its convex subdifferential $\partial a(0,0)=\{(\alpha,\varsigma)\in\R^2:\alpha+\tfrac12\varsigma^2\le0\}$, where $(\alpha,\varsigma)$ is a subgradient when $a(q,m)\ge\alpha q+\varsigma m$ for all $(q,m)$ (\cref{app:drmaps} proves this with $\varsigma$ written $\zeta$). Since $\prox_{ba}(\widehat q,\widehat m)=(0,0)$ if and only if $(\widehat q,\widehat m)/b\in\partial a(0,0)$, this set is the zero branch $2b\widehat q+\widehat m^2\le0$ of \eqref{eq:prox}, which produces the exact zero weights counted in \cref{tab:zeros}. (Delete the gradient display, or rename $\zeta$ in \eqref{eq:vacsubdiff} and in \cref{app:drmaps}.)

#### 91. PDF l. 534-535, 544-545 — tex l. 1709–1719 — MAJEUR — A4.8 Density minima and diffusivity transitions
*Règle :* §8 No claim stronger than the evidence; §3 Exact terms (aussi : §8 no claim stronger than the evidence; §3 hedge without a number)

*Passage :*
```latex
The sign transition narrows under refinement while its size remains separated from zero; the adjacent densities decrease (\cref{tab:diffusivityobservation}).
```
*Problème :* (i) The nodes i_M and i_M+1 are adjacent by definition, so the transition width is 1/M by construction. 'Narrows' reports the grid spacing, not a property of the computed path. (ii) 'Remains separated from zero' (also line 1709: 'the diffusivity values on either side remain separated from zero') suggests a lower bound independent of M. Table 12 shows a decrease instead: kappa_L = 0.05513, 0.05226, 0.04574 and delta kappa_M = 0.1148, 0.1072, 0.0988 for M = 63, 127, 255. Three grids cannot give an M-independent c_kappa, which is exactly the hypothesis of (eq:signbound) and Lemma F.1.

*Correction proposée :* "On each grid, the sign change of $\kappa^{15}$ lies between the adjacent nodes $i_M,i_M+1$, at distance $1/M$. On the three grids, $\min(\kappa_L,-\kappa_R)\ge0.045$, $\delta\kappa_M$ decreases from $0.115$ to $0.099$, and $q_L$ decreases from $4.7\cdot10^{-2}$ to $2.4\cdot10^{-3}$ (\cref{tab:diffusivityobservation}). These three grids do not determine whether $\min(\kappa_L,-\kappa_R)$ stays above a positive constant as $M\to\infty$." Change or delete line 1709 accordingly.

#### 92. PDF l. Table 12 caption (no line number; just before line 543, last column sentence) — tex l. 1732–1738 — MAJEUR — A4.8 Density minima and diffusivity transitions
*Règle :* AGENTS.md style: state which solver quantity is being used; §4 Define every object before using it (aussi : AGENTS.md style: state which solver quantity is used; §1 delete editorial history; §4 define every object; writing-rules.md §1 (delete editorial history); §4 (tables are self-explanatory); §1 Delete asides and editorial history; §4 Define every object; AGENTS.md style: name the precise quantity)

*Passage :*
```latex
The last column is the maximum DR--IPM diffusivity difference at these two nodes.
```
*Problème :* e_kappa is defined only by 'the maximum DR--IPM diffusivity difference at these two nodes'. The text does not say which DR arrays give kappa_DR (proximal output, or action-evaluation density $\bar\nu$ with momentum from \eqref{eq:geovalue}), nor which DR runs (beta, b, stopping rule) are used for M=63,127,255.

*Correction proposée :* Before the table, add: "Let $\kappa^{15}_{\rm DR}$ be computed by \eqref{eq:geovalue} and \eqref{eq:kappa} from the DR arrays named here [state: proximal output or action-evaluation densities $\bar\nu$] on the same grid, and set $e_\kappa=\max_{i\in\{i_M,i_M+1\}}|\kappa^{15}_{{\rm DR},i}-\kappa^{15}_{{\rm IPM},i}|$." Give in the caption the DR parameters and stopping rule of each run, or a reference to the table that lists them.

#### 93. PDF l. 549-552 (text); Fig. 10 caption has no line number — tex l. 1789–1805 — MAJEUR — A4.8 Density minima and diffusivity transitions
*Règle :* §3 No hedge without a number; §8 Claims supported by results in the paper; §7 Precise test descriptions (aussi : §3 hedge without a number)

*Passage :*
```latex
The sampled sign transitions lie close to local density minima on all three grids (\cref{fig:geocolormaps}).
```
*Problème :* In the Fig. 10 caption, the quantity 'within 0.52/M of a discrete local density minimum' does not say how the distance is measured (in x, in the same cell j?), whether 104 is per grid, or why only 0.1<=t<=0.9 is sampled. Only M=255 is displayed although the claim covers three grids.

*Correction proposée :* In the caption, replace the last sentence by: "On each grid $M=63,127,255$, consider the sign transitions at midpoint times $0.1\le t\le0.9$ (104 per grid). The distance in $x$ from each transition to the nearest discrete local minimum of $q^j$ in the same cell is at most $0.52/M$." State the reason for excluding $t<0.1$ and $t>0.9$, and say that only $M=255$ is displayed. Verify the count 104 against the stored script before writing it.

#### 94. PDF l. 561-574 — tex l. 1816–1836 — MAJEUR — A4.8 Density minima and diffusivity transitions
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols (aussi : §1 Delete asides; §3 Formulas instead of verbal mathematics; §1 Remove a notation collision by changing a symbol)

*Passage :*
```latex
Suppose two positive-density nodes $a,b$ satisfy $\kappa(a)\ge c_\kappa>0$ and $\kappa(b)\le-c_\kappa$.
```
*Problème :* a is the action density (1) and b the proximal scale of Sec. A2. Here a, b are grid nodes, so (23) contains q(a), w(a), and l. 1835 then uses a(ρ,w) as the action density. The letters have many further meanings: cone coordinates (a,b,c) (ll. 786, 6139, 6303); a bound a in |log(ν_i/w_i)|≤a (ll. 3048, 3075, 5466); a=ν^old (l. 3990); the stored action-evaluation path a^j (ll. 5516-5520) and DR rows a^j (l. 5981); projection inputs (a_ν,a_v,a_q) (ll. 6066, 6264); the exact input mass a (ll. 5548-5576, 6408); a_N=|V_2N-V_N| (58); a_0 (l. 2949); a=1.05 max|κ| (l. 5947); a semigroup time a (ll. 6577-6659, 7084); a,b∈[c_T,R] (l. 7559); intervals [a_i,b_i] (ll. 5535, 5689, 6455); nodes a_M,b_M (l. 5582); b as a test function (l. 6508), the right side b of Ax+s=b (l. 6157) and b_ν (l. 6408).

*Correction proposée :* Name the nodes $x_+,x_-$ with $\kappa(x_+)\ge c_\kappa$ and $\kappa(x_-)\le-c_\kappa$, and rewrite (23) as $q(x_+)+q(x_-)\le|w(x_+)-w(x_-)|/c_\kappa$. Reserve a and b for the action density and the proximal scale.

#### 95. PDF l. 570-572 — tex l. 1828–1828 — MAJEUR — A4.8 Density minima and diffusivity transitions
*Règle :* §3 No hedge without a number; §8 No claim stronger than the evidence (aussi : §3 Formulas instead of verbal mathematics; AGENTS.md style: name the precise bound)

*Passage :*
```latex
The present three grids have $h=1/64$ and support the persistent sign separation, but they do not establish it along an infinite refinement sequence.
```
*Problème :* 'Support the persistent sign separation' is vague and stronger than Table 12, where min(kappa_L, -kappa_R) decreases from 0.0551 to 0.0457. The sentence also suggests that the continuity estimate applies to these grids. At h=1/64, M=255 and c_kappa=0.0457, the a priori bound 1/(c_kappa h sqrt(3M)) is about 51, far above the tabulated densities. The observed decrease of q_L+q_R comes from the measured |w_L-w_R|, not from the estimate.

*Correction proposée :* "On the three grids with $h=1/64$, $\min(\kappa_L,-\kappa_R)\ge0.045$ (\cref{tab:diffusivityobservation}). The bound $1/(c_\kappa h\sqrt{3M})$ is about 51 at $M=255$ and does not explain the tabulated densities. These grids do not determine whether $\min(\kappa_L,-\kappa_R)$ stays above a positive constant as $M\to\infty$."

#### 96. PDF l. 594-597 — tex l. 1853–1874 — MAJEUR — A4.8 Density minima and diffusivity transitions
*Règle :* §7 Each numerical study ends with its conclusion; §3 No hedge without a number (aussi : writing-rules.md §7 (each numerical study ends with its conclusion); §3 (no vague wording))

*Passage :*
```latex
They illustrate persistence of narrow minima, without verifying the hypotheses of a joint-refinement vacuum result.
```
*Problème :* The paragraph does not state what \cref{fig:geofine} shows: no minimum density value or width on the two refined grids is given, nor whether the minima reach the mixture floor $10^{-12}$ of $\bar\nu$. The only conclusion, 'illustrate persistence of narrow minima', has no number.

*Correction proposée :* Add a conclusion from the stored arrays: the minimum of $\bar\nu^j_i$ over $i$ at the nine plotted times for $(255,128)$ and $(511,256)$ (in a column of Table 13 or in the caption), and say whether these minima stay above the floor $10^{-12}$. Then state: "The minima of the coarser peaked path persist at these two refinements; this does not verify the hypotheses of \cref{lem:vacuumcriterion}."

#### 97. PDF l. Table 13 caption, after line 589 (no line number) — tex l. 1859–1865 — MAJEUR — A4.8 Density minima and diffusivity transitions
*Règle :* §4 Tables are self-explanatory; AGENTS.md style: write numerator, denominator and normalization (aussi : §1 numerator, denominator, normalisation of a comparison; §4 tables self-explanatory)

*Passage :*
```latex
$M$ & $N$ & Iterations & Relative residual & Relative action gap\\
```
*Problème :* The table does not identify 'Relative residual' with r_ell of Section A4.1. 'Relative action gap' has no stated reference value: (eq:comparison-gap) needs a dual value D_ref, and no IPM or dual computation is reported at (255,128) or (511,256). The reader cannot tell what the gap 5.5e-8 compares. The scaling beta = 10^6 (N/64)^2 is not explained.

*Correction proposée :* Column heads: "$r_\ell$ (Section A4.1)" and "$\eta(V)$, \eqref{eq:comparison-gap}". In the caption, state the reference $D_{\rm ref}$ used on each grid (dual value of which computation), or state that the gap is computed otherwise. Add the reason for $\beta=10^6(N/64)^2$, or a reference to where it is justified.

#### 98. PDF l. 592-593 — tex l. 1870–1870 — MAJEUR — A4.8 Density minima and diffusivity transitions
*Règle :* AGENTS.md style: name the precise bound, avoid ambiguous references

*Passage :*
```latex
The continuity estimate in \cref{lem:vacuumcriterion} is proportional to $h^{-1}$; its adjacent-node bound decays only when $h\sqrt M\to\infty$.
```
*Problème :* Lemma F.1 assumes an abstract estimate with constants A_w and alpha_w and contains no h. The h^{-1} estimate (A_w = 1/(sqrt(3) h), alpha_w = 1/2) and the adjacent-node bound 1/(c_kappa sqrt(3M) h) are derived after the lemma, in Appendix F.4, and neither appears in the main text. 'Its adjacent-node bound' therefore has no visible referent, and a reader who looks in Lemma F.1 finds no h.

*Correction proposée :* "The adjacent-node bound $q(y_L)+q(y_R)\le1/(c_\kappa h\sqrt{3M})$, obtained from \eqref{eq:signbound} and the momentum estimate of \cref{app:vacuumcriterion}, tends to zero as $M\to\infty$ only if $h\sqrt M\to\infty$."

#### 99. PDF l. 625-627 — tex l. 1998–1999 — MAJEUR — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §3 No hedge without a number; §1 Write the relation behind a comparison; §7 Each numerical study ends with its conclusion (aussi : §1 write the relation behind a comparison; §3 vague wording)

*Passage :*
```latex
Outside the central region, the nonnegative solution reaches the larger positive diffusivities shown on the separate scales in \cref{fig:positive-diffusivity}.
```
*Problème :* 'Outside the central region' is not defined, and 'the larger positive diffusivities' has no reference (larger than the signed solution, or than in the central region) and no value. The subsection also lacks a conclusion that relates the factor $E^+/E\approx17.4$ to the diffusivity profiles.

*Correction proposée :* Replace by the recorded values, for example: "The signed solution has $\max_{j,i}|\kappa_i^j|=\dots$; the nonnegative solution has $\max_{j,i}\kappa_i^j=\dots$, attained for $x\in[\dots]$ (\cref{fig:positive-diffusivity})." (numbers to be read from the stored solutions.) End the subsection with a conclusion stating what the constraint $m\ge0$ does to the profile of $\kappa$ and to the action (factor $17.4$ at $M=63$, $N=64$).

#### 100. PDF l. 348-350 — tex l. 967–969 — mineur
*Règle :* §1 Delete asides; §3 no vague wording

*Passage :*
```latex
Density and diffusivity profiles use a common path-time color scale; line styles distinguish grids in refinement comparisons.
```
*Problème :* The third sentence states a plotting convention that does not support the question of the section and is repeated in the captions of the profile figures.

*Correction proposée :* Delete the sentence 'Density and diffusivity profiles use a common path-time color scale; line styles distinguish grids in refinement comparisons.' after checking that each profile figure caption states its color and line-style convention.

#### 101. PDF l. 352-357 — tex l. 972–979 — mineur — A4.1 Data, residual and action evaluation
*Règle :* §3 Formulas instead of verbal mathematics; §7 precise test descriptions; §4 define before use

*Passage :*
```latex
The diffuse pair uses Gaussian profiles centered at $1/2$, with standard deviations $0.20$ and $0.10$.
```
*Problème :* The text does not say which profile of each pair defines nu^0 and which defines nu^N, and the diffuse profiles are described in words ('ordinary difference ... followed by periodic extension') instead of a formula.

*Correction proposée :* State for each pair which profile gives $\nu^0$ and which gives $\nu^N$ (check the order against the code). Replace the diffuse description by $f(x)=\exp\bigl(-(x-\tfrac12)^2/(2s^2)\bigr)$ for $x\in[0,1)$, extended periodically, with $s=0.20$ and $s=0.10$ for the two endpoints.

#### 102. PDF l. 353 — tex l. 974–974 — mineur — A4.1 Data, residual and action evaluation
*Règle :* §4 Different objects, different symbols

*Passage :*
```latex
The peaked pair uses $f(x)=\exp(-d_{\T}(x,x_c)^2/(2\sigma^2))$, with $\sigma=0.025$ and centers $x_c=1/4,3/4$.
```
*Problème :* Table 1 declares σ a probability measure 'throughout the paper', as in Part B (ll. 3337-3357). Here σ=0.025 is a Gaussian width. σ is also σ_{k,n}=sin θ_{k,n} (App. D), the objective scale of Algorithm I.12 and Table 41, a time reparametrization (ll. 6591-6633) and a signed zero-mass measure (l. 7447).

*Correction proposée :* Write the width as a number: $f(x)=\exp(-d_{\T}(x,x_c)^2/(2\cdot0.025^2))$.

#### 103. PDF l. 360-363 — tex l. 985–988 — mineur — A4.1 Data, residual and action evaluation
*Règle :* §1 Do not restate a formula; §8 implementation matches the text

*Passage :*
```latex
The identity $\|Y^\ell-X^\ell\|_\beta=\|Q_\beta(Y^\ell-X^\ell)\|_2$ gives the Euclidean form used by the code in scaled coordinates.
```
*Problème :* The residual r_ell is normalized by the ell=0 outputs, but Algorithm I.5 numbers the first iteration 1 and uses its residual r_1 as reference, so the text and algorithm index differ by one. Line 988 restates line 506 (the norm is Euclidean in scaled coordinates).

*Correction proposée :* Delete line 988. After the display add: 'Here $(X^0,Y^0)$ are the outputs of the first DR iteration from $z^0$, which \cref{alg:geo-dr} numbers 1.' (or renumber the algorithm from 0).

#### 104. PDF l. 365-373 — tex l. 991–997 — mineur — A4.1 Data, residual and action evaluation
*Règle :* §1 Concise, one topic per paragraph; §5 structure; AGENTS.md style: one stable term for each object

*Passage :*
```latex
Denote the density and momentum arrays used for this evaluation by $(\bar\nu,\bar m)$, and their action by $V$.
```
*Problème :* The construction of the evaluation path and the definition of V are repeated in sections geovalue, geodata and geocompare, and V is defined at lines 959, 996, 1019 and 1052; 'dynamic conservation equations' is a second name for the conservation equations.

*Correction proposée :* Replace lines 991-997 by: 'A finite-iteration solver output need not satisfy nonnegativity, unit mass and the conservation equations. The action upper bound $V\ge E_{M,N}$ is therefore evaluated, as in \cref{sec:geovalue}, on the positive unit-mass path $\bar\nu$ built from each solver output in \cref{sec:geocompare}.' Define $V$ only once, in \cref{sec:geovalue}, delete line 1055 and use 'conservation equations' throughout.

#### 105. PDF l. 374-378 — tex l. 999–1001 — mineur — A4.1 Data, residual and action evaluation
*Règle :* §4 Define every object before using it; §1 do not restate

*Passage :*
```latex
We count the entries stored as exactly zero immediately after the proximal step, before any subsequent mass normalization or addition of positive density.
```
*Problème :* Lines 1000-1001 refer to the projection onto P_M and the epsilon-mixture without naming them (defined later in the same section), and the last sentence repeats the preceding one.

*Correction proposée :* Zero densities are counted among the entries of the density component of the DR proximal output $X^\ell$, before the projection onto $\mathcal P_M$ and the mixture with $\varepsilon\one$ of \cref{sec:geocompare}; the evaluation path $\bar\nu$ has all interior entries at least $\varepsilon$ and is not used for this count. Delete the last sentence of line 1001.

#### 106. PDF l. 380-381 — tex l. 1005–1006 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §3 Do not use verbs that give intentions to objects; no vague wording

*Passage :*
```latex
DR measures disagreement between its two outputs, while IPM reports residuals for its conic optimality conditions.
```
*Problème :* The sentence does not name the DR quantity (r_ell of line 985) or the IPM residuals; 'disagreement' is vague.

*Correction proposée :* The DR residual $r_\ell$ is the normalized norm $\|Y^\ell-X^\ell\|_\beta$ of the difference between the two DR outputs, whereas the IPM stopping test uses the feasibility residuals and primal--dual gaps of the conic problem of \cref{sec:geocone}.

#### 107. PDF l. 384-389 — tex l. 1010–1015 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §7 The text gives the question and the settings; §3 no vague wording

*Passage :*
```latex
The four IPM runs use the stopping tolerances listed in \cref{fig:geocompare}.
```
*Problème :* The four stopping tolerances of the IPM runs are given only in the caption of fig:geocompare; 'run locally' is vague; the statement 'one thread per solver' conflicts with line 1159 (DR uses four threads in the finer-grid table) unless its scope is stated.

*Correction proposée :* The four IPM runs use the stopping tolerances $10^{-4}$, $10^{-6}$, $10^{-8}$ and $10^{-10}$, each assigned to Clarabel's feasibility tolerance and to its absolute and relative primal--dual gap tolerances. The timings of this subsection were measured on one performance core of an Intel i9-13950HX processor, with one thread per solver; \cref{tab:geofine} states its own thread counts.

#### 108. PDF l. 399-401 — tex l. 1029–1031 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §1 Delete asides; §3 no hedge without a number

*Passage :*
```latex
The plots use the full stored precision of each reference value.
```
*Problème :* The sentence is vague and gives no estimate of the floating-point error of eta(V). That estimate is needed to read the smallest plotted gaps and is invoked without a number at line 1207.

*Correction proposée :* Delete the sentence, or replace it by a stated estimate: 'In binary64, the evaluation of $V$ and $D_{\rm ref}$ has an estimated relative error $\delta=\dots$ (state value and how it was obtained); values of $\eta(V)$ below $\delta$ are not significant.'

#### 109. PDF l. 402-404 — tex l. 1033–1035 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §4 Define every object before using it; §1 remove a notation collision

*Passage :*
```latex
For DR, let $y_\nu^j$ be the density component of the projected output $Y^\ell$ at a saved checkpoint.
```
*Problème :* At line 1033, 'saved checkpoint' is not defined in the text (iteration 1 and every 100 iterations appear only in captions), and the projected density $\rho^j$ reuses the letter $\rho$ already used for the density and for the spectral radius $\rho(T)$.

*Correction proposée :* DR evaluates the action at the checkpoints $\ell=1,100,200,\ldots,3000$. At a checkpoint $\ell$, let $y_\nu^{\ell,j}$ be the density component of $Y^\ell$ at time level $j$, and set $\tilde\nu^j=\argmin_{p\in\mathcal P_M}\|p-y_\nu^{\ell,j}\|_2^2$, $1\le j<N$; then use $\tilde\nu^j$ in place of $\rho^j$ in the mixture.

#### 110. PDF l. 408-409 — tex l. 1044–1044 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §6 Verify the mathematics; say why a step is taken

*Passage :*
```latex
The positive endpoints ensure $\bar q_i^j>0$ in every cell, so \eqref{eq:geovalue} is well defined.
```
*Problème :* The stated reason is not the operative one. For N>=2, every cell j contains an interior level (j>=1 or j+1<=N-1), whose entries are >= epsilon, so q-bar^j >= epsilon/2 holds whatever the endpoints are.

*Correction proposée :* Each cell $0\le j<N$ contains an interior level $\bar\nu^{j}$ or $\bar\nu^{j+1}$ with entries at least $\varepsilon$, so $\bar q^j\ge(\varepsilon/2)\one>0$ and \eqref{eq:geovalue} is well defined.

#### 111. PDF l. 411-412 — tex l. 1048–1049 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* AGENTS.md style: use a precise equation reference; §1 do not restate a formula

*Passage :*
```latex
Compute $\bar m^j$ from the formula in \cref{sec:geovalue}, using $\bar\nu$ and $\bar q$.
```
*Problème :* Line 1048 cites a section ('the formula in Section A3.5') instead of equation (20); line 1049 partly restates what is shown at line 957.

*Correction proposée :* Compute $\bar m^j$ by \eqref{eq:geovalue} with $(\nu,q)=(\bar\nu,\bar q)$. This momentum satisfies $L\bar m^j=\bar\nu^{j+1}-\bar\nu^j$ (shorten line 1049 to this feasibility statement and drop 'minimizes the action', already shown at line 957).

#### 112. PDF l. 415-416 — tex l. 1056–1056 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §3 No verbs giving intentions to objects; §6 say why a step is taken

*Passage :*
```latex
The DR curve retains the lowest value of $V$ obtained up to each checkpoint.
```
*Problème :* 'the curve retains' personifies the plot, and the reason for plotting the running minimum is not given.

*Correction proposée :* Each evaluated $V$ is an upper bound on $E_{M,N}$; at checkpoint $\ell$, the DR curve therefore plots $\eta(V_{\min}^\ell)$ with $V_{\min}^\ell=\min_{\ell'\le\ell}V^{\ell'}$, the minimum over the checkpoints $\ell'\le\ell$.

#### 113. PDF l. 418-421 — tex l. 1059–1062 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §7 Precise test descriptions; §1 write the relation behind a comparison (what is held fixed)

*Passage :*
```latex
The DR times exclude the subsequent dual-bound calculation.
```
*Problème :* The text does not say whether the DR times include the checkpoint action evaluations; Table 5 (line 1133) and Table 7 say that theirs do. The 'dual-bound calculation' for DR is not described and is not used in eta(V), which uses D_ref. The DR and IPM timing conventions therefore cannot be compared.

*Correction proposée :* DR times cover the iterations and the checkpoint evaluations of $V$ (state explicitly, as in \cref{tab:geofine,tab:betatarget}). IPM times are medians of three runs and cover solver setup, factorization and iterations, but not matrix assembly or the evaluation of $V$. Neither includes the computation of $D_{\rm ref}$. Delete the 'dual-bound' clause if that bound plays no role in $\eta(V)$.

#### 114. PDF l. 422-423 — tex l. 1079–1079 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §1 Name the precise quantity; write the relation behind a comparison

*Passage :*
```latex
At the target in \cref{tab:geotarget}, DR is faster for the peaked pair and IPM for the box and diffuse pairs.
```
*Problème :* 'the target' is not named, and the comparison gives no ratio and no statement of what is held fixed.

*Correction proposée :* At the threshold $\eta(V)\le10^{-8}$, the ratio of DR time to IPM time is $0.53$ for the peaked pair, $1.24$ for the box pair and $2.29$ for the diffuse pair (\cref{tab:geotarget}).

#### 115. PDF l. Figure 2 caption (page 18, near line 421-423) — tex l. 1112–1119 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* AGENTS.md style: figure captions identify what each curve or point records; §7

*Passage :*
```latex
Left: iteration count. Right: recorded elapsed time.
```
*Problème :* The caption does not say that the left abscissa places DR iterations and IPM interior-point iterations on the same axis, nor that the IPM times are medians of three runs.

*Correction proposée :* Left: abscissa, iteration count (DR iterations for the green curve, interior-point iterations for the blue squares). Right: abscissa, elapsed time (DR including checkpoint evaluations; IPM median of three runs). Ordinate in both: $\eta(V)$ of \eqref{eq:comparison-gap}. Keep the existing sentences on the green points and the blue squares.

#### 116. PDF l. 424-426 — tex l. 1124–1127 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §1 Delete editorial history; §1 state the question; §7 precise test descriptions

*Passage :*
```latex
\Cref{tab:geofine} compares stored peaked and diffuse runs under spatial refinement at fixed $N=64$.
```
*Problème :* Line 1125 uses 'stored' (editorial), does not state the question of the study, and does not say why the box pair and DR at $M=511$ are not reported.

*Correction proposée :* To measure how the cost of each method grows with $M$, \cref{tab:geofine} reports the peaked and diffuse pairs at $M\in\{127,255,511\}$ with $N=64$ [state why the box pair, and DR at $M=511$, are absent]. DR uses $\beta=10^6$, $b=1$ and 3000 iterations; IPM uses QDLDL and stopping tolerance $10^{-10}$.

#### 117. PDF l. Table 5 caption (no lineno) — tex l. 1158–1162 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §4 tables self-explanatory; AGENTS.md style: captions with sampling and aggregation (aussi : §4 Tables are self-explanatory; AGENTS.md style: captions)

*Passage :*
```latex
The gaps use the common reference specified in the text and floating-point evaluations.
```
*Problème :* Table 5 caption does not say that 'Iterations' counts DR splitting iterations for DR and Clarabel interior-point iterations for IPM, nor define the reference in eta(V) (the text at l.1129 defines it as the final dual value of the listed IPM solve).

*Correction proposée :* Add: 'Iterations are DR splitting iterations or IPM iterations. DR reports the lowest evaluated action over 3000 iterations, and its time includes the checkpoint action evaluations. $\eta(V)=(V-D_{\rm ref})/D_{\rm ref}$, where $D_{\rm ref}$ is the final dual value of the listed IPM solve on the same pair and grid.'

#### 118. PDF l. 434-439 — tex l. 1166–1169 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §3 No hedge without a number; §4 define terms; §7 each study ends with its conclusion (aussi : §3 hedge without a number; §1 numerator and denominator of a comparison)

*Passage :*
```latex
The dense IPM factorization becomes costly as the spatial blocks grow.
```
*Problème :* Lines 1166-1169 give hedges without numbers ('comparable action gaps', 'becomes costly') and an undefined term ('spatial blocks'); they omit that the DR diffuse gap grows with $M$ at fixed budget.

*Correction proposée :* The values of $\eta(V)$ for the peaked pair differ between DR and IPM by at most $3\cdot10^{-10}$ and DR takes less time ($3.37$ s versus $4.73$ s at $M=127$, $5.04$ s versus $35.60$ s at $M=255$). For the diffuse pair, the IPM value of $\eta(V)$ is smaller than the DR value by a factor of about $10$ at $M=127$ and $200$ at $M=255$, and the DR value increases with $M$ at the fixed budget. The IPM time grows by a factor $7.5$ to $8.1$ when $M$ doubles, whereas the DR time grows by a factor $1.5$ (\cref{tab:geofine}). Define the dense blocks of the KKT matrix, or delete 'The dense IPM factorization becomes costly as the spatial blocks grow'.

#### 119. PDF l. 442-445 — tex l. 1172–1177 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* AGENTS.md style: use one stable term for each object

*Passage :*
```latex
\Cref{tab:checked-prox} compares them with the historical kernels on the same fixed-iteration geodesic tests.
```
*Problème :* The old proximal solver is the 'earlier fixed-iteration kernel' (l. 561), 'historical kernels' (here, ll. 5914, 5954), 'original kernels' (l. 1177), 'Old' (Table 6), 'earlier kernel' (l. 6053) and 'legacy' code (App. H.2); the new one is 'checked kernel', 'checked implementation' (l. 1176), 'revised binary64 kernel' (l. 4140) and 'checked proximal routines' (l. 3086).

*Correction proposée :* Use 'historical kernel' and 'checked kernel' only, including at l. 1177 and l. 561, and name the Table 6 column 'Historical (s)'.

#### 120. PDF l. 440-445 — tex l. 1172–1190 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §4 One name per object, no meaning that conflicts with a standard one; §5 side material as remarks; AGENTS.md style: avoid vague run-in headings

*Passage :*
```latex
\paragraph{Checked proximal solves.}
```
*Problème :* The same earlier solver is called 'historical kernels' (1174, caption, remark title), 'original kernels' (1177), 'Old' (table header) and 'earlier fixed-iteration kernel' (561); the residual-checked solver is 'checked', 'checked kernels'.

*Correction proposée :* Use two fixed names throughout, 'fixed-iteration scalar solver' and 'residual-checked scalar solver', with table headers 'Fixed-iteration (s)' and 'Residual-checked (s)'.

#### 121. PDF l. 444 — tex l. 1176–1176 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §1 write the relation behind a comparison; §3 hedge

*Passage :*
```latex
The checked implementation has a higher recorded cost in these runs.
```
*Problème :* 'higher' gives no ratio. Table 6 gives Checked/Old time ratios of 1.65, 2.04 and 1.29.

*Correction proposée :* The checked kernels take 1.3 to 2.0 times the time of the historical kernels in these runs (\cref{tab:checked-prox}).

#### 122. PDF l. Table 6 caption (after line 445) — tex l. 1179–1192 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §4 Tables are self-explanatory; define every object

*Passage :*
```latex
Zeros count interior proximal density entries; Changed counts nodes where zero status differs between kernels.
```
*Problème :* The caption of Table 6 does not tie $\|\Delta\nu\|_\infty$ and $\max\|g\|_2$ to defined quantities, says 'Zeros count interior proximal density entries' without 'equal to zero', and uses undefined 'failed' and 'limiting active set'.

*Correction proposée :* Zeros: number of entries equal to zero in the interior density component of the final proximal output (identical for both solvers). Changed: number of nodes where one solver returns zero and the other a positive value. $\|\Delta\nu\|_\infty$: largest absolute difference between the interior density components of the two final proximal outputs. $\max\|g\|_2$: largest Euclidean norm of the scalar residual $g_\omega$ of \cref{prop:prox-error} over all proximal calls of the residual-checked solver. Define 'failed' (e.g. residual above the tolerance) or delete it, and replace 'limiting active set' by 'the zero set of the exact minimizer'.

#### 123. PDF l. 1087 (Table 6 header) — tex l. 1183–1190 — mineur — A4.2 Convergence in iterations and elapsed time
*Règle :* §4 one stable name per object; tables self-explanatory; different objects, different symbols

*Passage :*
```latex
Pair & Zeros & Changed & $\|\Delta\nu\|_\infty$ & $\max\|g\|_2$ & Old (s) & Checked (s)\\
```
*Problème :* Table 6 header 'Old (s)' names the kernel differently from the text and caption ('historical'); the column $\max\|g\|_2$ is described in the caption only as a 'scalar-residual norm' without reference to $g_\omega$ of \cref{prop:prox-error}.

*Correction proposée :* Header: 'Historical (s)'. Caption: replace 'scalar-residual norm' by 'norm of the scalar residual $g_\omega$ of \cref{prop:prox-error}' [with the value of $\omega$ used]. Use 'historical kernels' also in the line 561 ('earlier fixed-iteration kernel') and line 1177 ('original kernels').

#### 124. PDF l. 447-450 — tex l. 1196–1200 — mineur — A4.3 Effect of the momentum weight
*Règle :* §5 Motivate the construction; connect facts to the larger argument; §1 question, assumptions, derivation, conclusion

*Passage :*
```latex
We vary $\beta$ in the DR norm \eqref{eq:metric}, keeping $b=1$, $M=63$, and $N=64$ fixed.
```
*Problème :* The subsection does not state its question or relate it to \cref{sec:dr-choices}, where the uniform model predicts that increasing $\beta$ improves the rate until it reaches $1/2$ with no later deterioration.

*Correction proposée :* \Cref{sec:dr-choices} shows that, for the uniform geodesic at $b=1$, increasing $\beta$ improves the asymptotic rate until it reaches $1/2$ and does not deteriorate it afterwards. We test whether the three endpoint pairs follow this behavior, and whether the default $\beta=10^6$ is suitable, by varying $\beta$ in the DR norm \eqref{eq:metric}, keeping $b=1$, $M=63$ and $N=64$ fixed.

#### 125. PDF l. 453-454 — tex l. 1204–1204 — mineur — A4.3 Effect of the momentum weight
*Règle :* §3 hedge without a number; §7 short conclusion referring to the figure (aussi : writing-rules.md §3 (no hedge without a number); §7 (refer to tables and plots, give a short conclusion); §3 No hedge without a number; AGENTS.md style: one stable term for each object)

*Passage :*
```latex
Intermediate weights give the smallest final gaps; both smaller and larger weights leave larger errors within the same iteration budget (\cref{fig:betasweep}).
```
*Problème :* 'Intermediate', 'smaller' and 'larger' weights are not identified. The figure data give the smallest final gaps at beta=10^6 or 3*10^6, and final gaps above 1e-8 for every beta<=10^5 and beta>=10^8.

*Correction proposée :* After 3000 iterations, the smallest final gaps occur at $\beta=10^6$ or $\beta=3\cdot10^6$ for all three pairs; every tested $\beta\le10^5$ or $\beta\ge10^8$ leaves a final gap above $10^{-8}$ (\cref{fig:betasweep}, right column).

#### 126. PDF l. Table 7 caption (after line 457) — tex l. 1209–1228 — mineur — A4.3 Effect of the momentum weight
*Règle :* AGENTS.md style: one stable term for each object; §8 consistency between sections

*Passage :*
```latex
\caption{First saved DR evaluation with $(V-D_{\rm ref})/D_{\rm ref}\le10^{-8}$ in the parameter sweep.
```
*Problème :* The quantity named eta(V) in (21) and in Tables 4-5 is written (V-D_ref)/D_ref here and on the axes of Figure 3. 'First recorded iteration', 'saved evaluation' and 'checkpoint' are three names for one object. The beta=10^6 times (0.41, 1.07, 2.04 s) differ from Table 4 (0.40, 1.02, 1.97 s) for the same configuration, and nothing says that these are separate runs.

*Correction proposée :* Write $\eta(V)\le10^{-8}$ in the caption and in the ordinate labels of \cref{fig:betasweep}, name the column 'First checkpoint', and add: 'These runs are separate from those of \cref{tab:geotarget}; for $\beta=10^6$ the times differ from it by at most 5\%.'

#### 127. PDF l. Figure 3 caption (page 21, after line 457) — tex l. 1262–1267 — mineur — A4.3 Effect of the momentum weight
*Règle :* AGENTS.md style: captions identify what each curve records, with sampling; §7

*Passage :*
```latex
Left: four values of $\beta$ from the sweep, starting from the same linear density interpolation.
```
*Problème :* The caption of Figure 3 does not list the four $\beta$ values of the left panels, does not state the abscissa (DR iteration) or the checkpoint frequency.

*Correction proposée :* Left: $\eta(V)$ of the running minimum of $V$ over the checkpoints (iteration 1 and every 100 iterations) versus the DR iteration, for $\beta\in\{10^4,10^6,10^8,10^{12}\}$, starting from the same linear density interpolation. Right: the same quantity after 3000 iterations versus $\beta$, at the tested values listed below; segments only connect tested values.

#### 128. PDF l. Figure 3 caption (no lineno) — tex l. 1262–1267 — mineur — A4.3 Effect of the momentum weight
*Règle :* AGENTS.md style: figure captions state sampling

*Passage :*
```latex
Each curve joins saved evaluations of the lowest action obtained so far, including the initial action.
```
*Problème :* The caption does not give the evaluation schedule. The stored sweep records iteration 0, iteration 1 and every 100 iterations.

*Correction proposée :* Each curve joins the relative gaps of the lowest action obtained so far, evaluated at iteration 0, at iteration 1 and every 100 iterations.

#### 129. PDF l. 458-461 — tex l. 1272–1277 — mineur — A4.4 Effect of the proximal parameter
*Règle :* §5 Headings name their subject; AGENTS.md style: use one stable term for each object (aussi : §4 One name per object; AGENTS.md style: one stable term)

*Passage :*
```latex
\subsection{Effect of the proximal parameter}\label{sec:drtests}
```
*Problème :* The heading 'Effect of the proximal parameter' names gamma (Table 1, l. 1199) but the subsection varies b = gamma dx/(h beta), the local proximal scale.

*Correction proposée :* Heading: 'Effect of the local proximal scale $b$'; keep 'proximal parameter $\gamma$' only for gamma, and check the table of contents entry.

#### 130. PDF l. 1203 (Table 8 caption) — tex l. 1275–1293 — mineur — A4.4 Effect of the proximal parameter
*Règle :* AGENTS.md style: captions state aggregation; §7 precise test descriptions

*Passage :*
```latex
DR iterations per factor-ten residual decrease, fitted over the stated intervals, at $\beta=10^6$, $M=63$, $N=64$.
```
*Problème :* Neither text nor caption of Table 8 defines the fit that gives 'iterations per factor-ten residual decrease' (which saved residuals, which estimator).

*Correction proposée :* Add to the caption, after checking the script: 'Each entry is the number of iterations for $r_\ell$ to decrease by a factor ten, obtained from [state the estimator, e.g. the least-squares slope of $\log_{10}r_\ell$ against $\ell$] over the saved iterations with $r_\ell$ in the stated interval; residuals are saved at [schedule].'

#### 131. PDF l. 460-463 — tex l. 1276–1278 — mineur — A4.4 Effect of the proximal parameter
*Règle :* §3 No metaphors or verbs giving intentions to objects, no vague wording; §4 one name per object

*Passage :*
```latex
The fitted rate depends on the residual interval; early decay understates the cost of a small final residual.
```
*Problème :* The sentences 'This late residual interval is used because the linearized analysis applies near the limit' and 'The fitted rate depends on the residual interval; early decay understates the cost of a small final residual' are vague (no definition of 'near the limit', personifying verb) and cite no number although the peaked, $b=1$ rows of the table support one; 'rate' names an iteration count.

*Correction proposée :* The linearization \eqref{eq:T} describes the DR error only near the fixed point, so the counts are fitted over the late interval $10^{-5}\ge r_\ell\ge10^{-9}$. For the peaked pair at $b=1$, the count per factor-ten decrease is 87 over $10^{-2}\ge r_\ell\ge10^{-4}$ and 1629 over $10^{-9}\ge r_\ell\ge10^{-12}$ (\cref{tab:drstep}); a count fitted on an early interval therefore underestimates the iterations needed to reach a small residual.

#### 132. PDF l. Table 8 caption, PDF lines 1203-1205 (page 21, unnumbered) — tex l. 1280–1295 — mineur — A4.4 Effect of the proximal parameter
*Règle :* §4 Tables are self-explanatory; §7 precise test descriptions

*Passage :*
```latex
Dashes mark comparisons not reported here.
```
*Problème :* The caption does not say that the first and third rows (peaked pair, $b=1$) show the dependence on the residual interval and were computed for that case only; 'rates' and 'constants' name iteration counts.

*Correction proposée :* DR iterations per factor-ten residual decrease, fitted over the stated residual intervals, at $\beta=10^6$, $M=63$, $N=64$. The first and third rows show the dependence on the interval for the peaked pair at $b=1$; a dash marks a combination not computed. These counts over finite intervals are not asymptotic convergence factors.

#### 133. PDF l. Figure 4 caption, PDF lines 1221-1225 (page 22, unnumbered) — tex l. 1298–1317 — mineur — A4.4 Effect of the proximal parameter
*Règle :* §5 Remove what has no use; §7 every curve is named in a legend or the caption

*Passage :*
```latex
\caption{Recorded DR iterations per factor-ten residual decrease, from \cref{tab:drstep}.
```
*Problème :* The figure caption says 'Recorded' where the table says 'fitted', calls the plotted iteration counts 'rates', and does not describe the dashed vertical line at $b=3$.

*Correction proposée :* \caption{Fitted DR iterations per factor-ten residual decrease (data of \cref{tab:drstep}) for the three endpoint pairs, at $\beta=10^6$, $M=63$, $N=64$. Each marker is fitted over $10^{-5}\ge r_\ell\ge10^{-9}$; segments connect the tested values of $b$, and the dashed vertical line marks $b=3$, which gives the smallest count for all three pairs. These counts over a finite interval are not asymptotic convergence factors.}

#### 134. PDF l. 466 — tex l. 1323–1323 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* §8 Claims and consistency (no claim stronger than the evidence); §5 Headings name the subject

*Passage :*
```latex
\subsection{Validated IPM geodesics and density profiles}
```
*Problème :* The heading says the IPM geodesics are validated. The section validates only the action value of a modified positive path (interval bounds on V and D_G). The caption of Table 9 states that the bounds 'do not enclose a continuous geodesic', and Fig. 5 states that they 'do not give pointwise error bars'. The density paths themselves are not validated.

*Correction proposée :* \subsection{Interval action bounds and DR--IPM agreement for geodesics}

#### 135. PDF l. 467-469 — tex l. 1324–1325 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* §3 Register and wording (vague verbs); AGENTS.md style: one stable term for each object

*Passage :*
```latex
We check the raw IPM constraint residuals, validate the action of corrected candidates, and compare their densities with DR on the same grid.
The action bounds control optimization error; the density comparison measures agreement between the solvers.
```
*Problème :* 'validate' and 'control' do not say which operation is performed or which quantity is bounded. The same quantities get three names in the section: 'constraint residuals' (1324), 'defects' (1328, 1367) and 'constraint diagnostics' (1344). 'The action bounds' is used before the bounds are defined (1339).

*Correction proposée :* For each IPM run we compute two constraint defects of the raw solver arrays, enclose by interval arithmetic the action of the IPM candidate and a dual lower bound, and compute the discrete $L^1$ distance between this candidate and the DR proximal density on the same grid. The interval bounds bound the relative optimization error of the candidate action; the $L^1$ distance measures DR--IPM agreement. Use 'constraint defects' throughout (lines 1324, 1344).

#### 136. PDF l. 470-472 — tex l. 1327–1332 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* 4 Define every object before using it; 5 Connect facts to the larger argument

*Passage :*
```latex
For each saved IPM solution, let $\nu_{\rm raw}$ and $m_{\rm raw}$ denote its density and integrated momentum in the sign convention of this paper.
```
*Problème :* 'In the sign convention of this paper' does not say how the solver array ($\xi=-m/h$, line 945, \cref{alg:geo-ipm}) is converted to $m_{\rm raw}$, and the ranges of $j$ and $i$ in $\delta_{\rm mass}$ and $\delta_{\rm cons}$ are not stated.

*Correction proposée :* Replace the phrase by a reference to the conversion from the solver array $\xi$ given in \cref{alg:geo-ipm}, and state the index ranges explicitly (for example $\max_{0\le j\le N}$ and $\max_{0\le j<N,\,0\le i<M}$, after checking them against the code). Add one sentence saying that the defects measure how accurately the raw arrays satisfy unit mass and the conservation constraint, and that they are not used in the action bounds.

#### 137. PDF l. 479 — tex l. 1339–1341 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* 5 Connect facts to the larger argument; 1 Keep explanations that give a consequence

*Passage :*
```latex
\eta_{\rm IPM}^{\rm up}=\frac{V_{\rm up}-D_{\rm lo}}{D_{\rm lo}},\qquad D_{\rm lo}>0.
```
*Problème :* The text never says what $\eta^{\rm up}_{\rm IPM}$ bounds. The analogous floating-point statement at lines 1025-1027 gives it explicitly. '$D_{\rm lo}>0$' sits in the display as if it were part of a definition, but it is an observed property of the computed values.

*Correction proposée :* Remove '$D_{\rm lo}>0$' from the display and add after it: "All computed values satisfy $D_{\rm lo}>0$. Hence the relative optimization error of the IPM candidate satisfies $0\le(V-E_{M,N})/E_{M,N}\le\eta^{\rm up}_{\rm IPM}$, as in \eqref{eq:comparison-gap} with $D_{\rm lo}$ in place of $D_{\rm ref}$."

#### 138. PDF l. 480-481 — tex l. 1343–1343 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* AGENTS.md style: one stable term for each object; §1 Name the precise quantity

*Passage :*
```latex
The three reference runs at $(M,N)=(63,64)$ use IPM tolerance $10^{-12}$; the refinements use $10^{-10}$.
```
*Problème :* The grid $(63,64)$ has three names: 'reference runs' (1343), 'reference grid' (1383) and 'baseline grid' (1539). 'Reference run' also names the separate IPM run that defines $D_{\rm ref}$ in \eqref{eq:comparison-gap} (line 1017), so the reader cannot tell whether these are the same runs. 'The refinements' does not list the grids.

*Correction proposée :* The three runs on the base grid $(M,N)=(63,64)$ use IPM tolerance $10^{-12}$; the eight runs with $M\in\{127,255\}$ or $N\in\{128,256\}$ use $10^{-10}$. Use 'base grid' at lines 1383 and 1539, and state whether the base-grid runs are those that define $D_{\rm ref}$ in \eqref{eq:comparison-gap}.

#### 139. PDF l. 1359 (Table 9 caption, no lineno) — tex l. 1365–1368 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* 4 Tables are self-explanatory; 3 No vague wording (aussi : §4 tables self-explanatory; AGENTS.md style: stopping tolerances in captions)

*Passage :*
```latex
\caption{Independent checks of eleven IPM geodesics, all with solver status \texttt{Solved}. The interval bounds are calculated independently of that status.
```
*Problème :* The caption does not define the columns $\eta^{\rm up}_{\rm IPM}$, $\delta_{\rm mass}$, $\delta_{\rm cons}$ or refer to their definitions. It does not give the IPM tolerance of each row. 'Independent checks' does not say independent of what. 'Extended precision' gives no format, while line 1344 calls the same computation 'floating-point'. \texttt{Solved} is a Clarabel status that is explained only in Procedure alg:geo-ipm.

*Correction proposée :* Interval action bounds and constraint defects of eleven IPM geodesics. $\eta^{\rm up}_{\rm IPM}=(V_{\rm up}-D_{\rm lo})/D_{\rm lo}$, rounded upward; $\delta_{\rm mass}$ and $\delta_{\rm cons}$ are the defects of the raw arrays defined in \cref{sec:ipmgeovalidation}, evaluated without interval enclosure in the numerical format used by the check (to be named from the code). IPM tolerance $10^{-12}$ at $(M,N)=(63,64)$ and $10^{-10}$ otherwise. Every run ended with Clarabel status \texttt{Solved}; the interval bounds do not use this status. Keep the normalization and scope sentences.

#### 140. PDF l. 487-489 — tex l. 1377–1377 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* §1 Avoid ambiguous references; AGENTS.md style: one stable term

*Passage :*
```latex
For the path comparison, let $\nu_{\rm IPM}$ be this positive candidate and let $\nu_{\rm DR}$ be the unmodified proximal density from the saved DR run with $\beta=10^6$, $b=1$, and final relative residual below $10^{-12}$.
```
*Problème :* 'This positive candidate' does not say for which run, and 'final relative residual' is a second name for the normalized residual $r_\ell$ of \cref{sec:geodata}.

*Correction proposée :* For the path comparison at $(M,N)=(63,64)$, let $\nu_{\rm IPM}$ be the IPM candidate and let $\nu_{\rm DR}$ be the unmodified density component of the DR proximal output $X^\ell$ from the saved run with $\beta=10^6$, $b=1$, stopped when $r_\ell<10^{-12}$.

#### 141. PDF l. 491-493 — tex l. 1382–1383 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* §3 No hedge without a number; §7 Each numerical study ends with its conclusion (aussi : §3 hedge without a number)

*Passage :*
```latex
The small values of $\Delta_{\rm path}$ show agreement on the reference grid; they do not certify either path or its zero set.
```
*Problème :* 'The small values' gives no bound. The text never interprets the second column of Table 10 (IPM density at DR zeros). Line 1382 speaks of 'the IPM densities' at DR zeros, but the column reports only the largest of them.

*Correction proposée :* \Cref{tab:pathchecks} reports $\Delta_{\rm path}$ and the largest IPM candidate entry at the nodes where the DR density is exactly zero. For the three pairs, $\Delta_{\rm path}\le1.5\cdot10^{-7}$ and this entry is at most $7.8\cdot10^{-8}$. At $(M,N)=(63,64)$ the two solvers therefore give the same path to this accuracy and the IPM candidate is small wherever DR has exact zeros; neither quantity certifies either path or its zero set.

#### 142. PDF l. 1335 (Fig. 5 caption, no lineno) — tex l. 1466–1466 — mineur — A4.5 Validated IPM geodesics and density profiles
*Règle :* AGENTS.md style: one stable term for each object

*Passage :*
```latex
The action certificates do not give pointwise error bars for these curves.}
```
*Problème :* The interval bounds of Table 9 have five names in this range: 'action bounds' (1325, 1335), 'interval action bounds' (1344, 1462), 'action certificates' (1466), 'action-gap bounds' (1473) and 'relative action-gap bounds' (1366).

*Correction proposée :* Use 'interval action bounds' throughout (lines 1325, 1335, 1366, 1473, 1466). Caption of Figure 5: "The interval action bounds of \cref{tab:ipmvalidation} give no pointwise bound on these densities."

#### 143. PDF l. 495-497 — tex l. 1471–1473 — mineur — A4.6 IPM paths under grid refinement
*Règle :* §3 Do not give intentions to objects; §1 Every sentence supports the argument

*Passage :*
```latex
\Cref{fig:ipmgeorefine} changes the spatial and temporal grids separately for the peaked and diffuse pairs.
Its caption specifies the grids and the common times used to compare the profiles.
```
*Problème :* A figure does not change grids. The second sentence describes where information is, not the information. The text does not say why the box pair is excluded (the only mention is 'no box refinement is reported' in the caption of Table 10).

*Correction proposée :* We solve the peaked and diffuse problems by IPM on refined spatial grids, $M=127,255$ at $N=64$, and on refined time grids, $N=128,256$ at $M=63$; \cref{fig:ipmgeorefine} compares the resulting densities. State why the box pair is not refined, or delete 'for the peaked and diffuse pairs' if the reason is not needed.

#### 144. PDF l. 500-504 — tex l. 1480–1481 — mineur — A4.6 IPM paths under grid refinement
*Règle :* writing-rules.md §1 (write the relation behind a comparison); §3 (no hedge without a number); §1 (delete announcements) (aussi : 1 Delete announcements of later topics; 3 No vague wording; 1 Write the relation behind a comparison; 3 Do not hedge without a number; AGENTS.md style: do not compress a comparison into labels; §1 numerator and denominator of a comparison; §3 hedge)

*Passage :*
```latex
Time refinement changes the peaked path substantially more than changing the solver.
```
*Problème :* 'substantially more' gives no ratio. The quantities compared are $\Delta_{64}=8.14\cdot10^{-2}$ and $\Delta_{\rm path}=1.28\cdot10^{-7}$ (Table 10). The following sentence ('The systematic geodesic time-refinement study in \cref{sec:geo-time-study} extends this comparison ...') announces Part C.

*Correction proposée :* 'For the peaked pair at $M=63$, the time-refinement difference $\Delta_{64}=8.14\cdot10^{-2}$ exceeds the DR--IPM difference $\Delta_{\rm path}=1.28\cdot10^{-7}$ by a factor of about $6\cdot10^5$ (Table 10).' Delete the sentence announcing Section C1.

#### 145. PDF l. 1390 (Table 10 caption, no lineno) — tex l. 1494–1494 — mineur — A4.6 IPM paths under grid refinement
*Règle :* §4 Tables are self-explanatory; §1 Avoid ambiguous references

*Passage :*
```latex
\caption{Geodesic path checks. The first two numerical columns use $M=63$, $N=64$:
```
*Problème :* The caption title 'Geodesic path checks' does not name the quantities, and the columns $\Delta_{64},\Delta_{128}$ are described without the quantity $\Delta_N$ defined in the text.

*Correction proposée :* \caption{DR--IPM path difference and IPM time-refinement differences. At $M=63$, $N=64$: $\Delta_{\rm path}=\max_{1\le j<N}\normone{\nu_{\rm IPM}^j-\nu_{\rm DR}^j}$ between the IPM candidate and the unmodified DR proximal density; 'IPM density at DR zeros' is the largest entry of the IPM candidate at the nodes where the DR density is exactly zero. DR uses $\beta=10^6$, $b=1$, $r_\ell<10^{-12}$. $\Delta_{64},\Delta_{128}$ are the quantities $\Delta_N$ defined in the text, at $M=63$; the box pair is not refined. IPM action bounds are in \cref{tab:ipmvalidation}.}

#### 146. PDF l. not found (Figure 6 caption, p. 25) — tex l. 1535–1536 — mineur — A4.6 IPM paths under grid refinement
*Règle :* §7 Figures readable / every curve named; §1 Name the precise quantity (aussi : §4 tables and figures self-explanatory; AGENTS.md style: captions identify each curve)

*Passage :*
```latex
These times maximize the $N=64$ versus $N=128$ difference on common time levels.
Colors encode path time on the scale of \cref{fig:positive-diffusivity}; solid, dashed and dash-dotted lines distinguish the grids listed in each legend.
```
*Problème :* The caption of Figure 6 says 'These times maximize the $N=64$ versus $N=128$ difference' without naming the quantity (it is $\Delta_{64}=\max_j\normone{\cdot}$ of \cref{tab:pathchecks}), and it takes the colour scale from \cref{fig:positive-diffusivity}, far from this figure, whereas other figures of the section carry their own colour bar.

*Correction proposée :* These are the times $j/64$ at which the maximum defining $\Delta_{64}$ in \cref{tab:pathchecks} is attained, i.e. the maximum over $j$ of the $L^1$ difference between the $N=64$ and $N=128$ IPM densities on common time levels. Add the colour bar of \cref{fig:geodesic} below this figure, or write 'colours give the path time on the scale of \cref{fig:positive-diffusivity}' after checking that this scale is the one used.

#### 147. PDF l. 506-507 — tex l. 1547–1548 — mineur — A4.7 Zero entries in proximal outputs
*Règle :* 8 No claim stronger than the evidence; 1 Distinguish proved results and numerical observations

*Passage :*
```latex
The first evidence is the presence of zero entries in converged DR proximal outputs.
```
*Problème :* 'Converged DR proximal outputs' presents finite-iteration outputs (stopped at $r_\ell<10^{-12}$) as converged, and calls their zeros 'evidence' about the minimizer, while line 1560 says the counts do not certify the zero set of an exact minimizer.

*Correction proposée :* We ask whether the minimizer of \eqref{eq:geodesic} between positive endpoints has vacuum entries. A first indication is the presence of exact zero entries in DR proximal outputs stopped at $r_\ell<10^{-12}$; these finite-iteration outputs do not determine the zero set of a minimizer.

#### 148. PDF l. 509-512 — tex l. 1551–1553 — mineur — A4.7 Zero entries in proximal outputs
*Règle :* §1 Every sentence supports the nearby argument; §5 Remove what has no use

*Passage :*
```latex
Zeros are counted before mass normalization or positive mixing, as specified in \cref{sec:geodata}.
The action-evaluation path is obtained separately from the projected output $Y^\ell$.
```
*Problème :* Lines 1551-1553 restate the specification of lines 999-1001, and the sentence on the action-evaluation path from $Y^\ell$ is not used by this subsection.

*Correction proposée :* Replace lines 1551--1553 by: "\Cref{tab:zeros,fig:geodesic,fig:geoprofiles} use the density and midpoint-weight components of $X^\ell$ without modification (\cref{sec:geodata})."

#### 149. PDF l. not found (Table 11 caption, after line 518) — tex l. 1566–1577 — mineur — A4.7 Zero entries in proximal outputs
*Règle :* §4 Tables are self-explanatory; AGENTS.md style: one stable term; §3 No hedge without a number; §8 Claims supported by results

*Passage :*
```latex
& Zero nodes & Zero weights & Smallest positive node & Midpoint defect\\
```
*Problème :* The caption of Table 11 ends with 'Small positive entries can change the exact zero count between accurate runs', which has no number, does not define 'accurate runs' and is supported by no reported comparison; the header 'Smallest positive node' names a density value as a node.

*Correction proposée :* Headers: 'Zero density entries', 'Zero midpoint weights', 'Smallest positive density entry', 'Midpoint defect'. Delete the last sentence of the caption, or replace it by a reported comparison of two runs whose zero counts differ, with both counts and both residuals.

#### 150. PDF l. Table 11 caption (no lineno; grep 'Smallest positive node') — tex l. 1566–1577 — mineur — A4.7 Zero entries in proximal outputs
*Règle :* §3 vague wording; §4 tables self-explanatory

*Passage :*
```latex
Small positive entries can change the exact zero count between accurate runs.}
```
*Problème :* Table 11 caption: 'Small positive entries' and 'accurate runs' are not quantified, and the first column has no header.

*Correction proposée :* Header of the first column: 'Pair'. Last sentence: 'The smallest positive node values are $2.6\cdot10^{-14}$ (peaked), $7.1\cdot10^{-14}$ (box) and $2.3\cdot10^{-4}$ (diffuse); a positive entry of order $10^{-14}$ is counted as nonzero, so the zero counts depend on the stopping residual $r_\ell<10^{-12}$.'

#### 151. PDF l. not found (Figure 7 caption, p. 26) — tex l. 1624–1629 — mineur — A4.7 Zero entries in proximal outputs
*Règle :* AGENTS.md style: state which solver quantity is being used; captions identify each curve or point; §4 Define every object

*Passage :*
```latex
Right: exact zero entries of the same proximal output.
Midpoint weights appear at their cell times.
```
*Problème :* The caption of Figure 7 does not say that the left panel shows the density component of the DR proximal output $X^\ell$, so 'the same proximal output' has no antecedent; the legend entries 'Nodes' and 'Weights' and 'cell times' are not defined.

*Correction proposée :* Left: density component of the DR proximal output $X^\ell$ at $t=0,1/8,\ldots,1$, with time given by the color scale. Right: points $(x_i,j/N)$ with $\nu_i^j=0$ (Nodes) and points $(x_i,(j+1/2)/N)$ with $q_i^j=0$ (Weights) in the same output.

#### 152. PDF l. 526-531 — tex l. 1700–1705 — mineur — A4.7 Zero entries in proximal outputs
*Règle :* 1 Remove a notation collision by changing a symbol; 3 Do not hedge without a number

*Passage :*
```latex
For one cell, write $v_0=\C(\nu^{j+1}-\nu^j)$.
```
*Problème :* Lines 1701-1705 use $v_0$ and $q$ without the cell index $j$ of \eqref{eq:geovalue} ($v_0^j$, $q^j$), and write 'compatible', 'small positive entries' and 'automatically' without defining them.

*Correction proposée :* In cell $j$, conservation gives $m^j=v_0^j+c\one$ with $v_0^j=\C(\nu^{j+1}-\nu^j)$ and $c\in\R$, as in \eqref{eq:geovalue}. Finite action requires $m_i^j=0$ wherever $q_i^j=0$ (\cref{eq:perspective}), hence $(v_0^j)_i=-c$ on $Z^j=\{i:q_i^j=0\}$: $v_0^j$ must be constant on $Z^j$. A zero set obtained by replacing by zero all entries below a threshold need not satisfy this condition, and the path then has infinite action.

#### 153. PDF l. 533-537 — tex l. 1708–1710 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §1 Base style (question, assumptions, derivation, conclusion); §3 hedge without a number

*Passage :*
```latex
For the peaked geodesic, \cref{fig:diffusivityobservation} shows a sharp diffusivity sign change near a density minimum and a momentum zero.
```
*Problème :* The opening states conclusions before the test: 'sharp' has no quantitative meaning, and the same observation (narrowing, separation from zero, decreasing densities) appears at lines 1709 and 1719. The test that gives the observation a meaning, \eqref{eq:signbound}, is introduced only at line 1819.

*Correction proposée :* Replace line 1708 by: "For the peaked geodesic, \cref{fig:diffusivityobservation} shows a sign change of the diffusivity between two adjacent nodes, near a density minimum and a zero of the momentum." Delete line 1709 and keep the observation only at line 1719. Add before line 1712: "The test is inequality \eqref{eq:signbound}, which bounds the sum of the densities at two nodes of opposite diffusivity sign by the momentum difference divided by $c_\kappa$."

#### 154. PDF l. 540 — tex l. 1714–1714 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* AGENTS.md style: use one stable term for each object (aussi : §4 one stable term per object (AGENTS.md style: one stable term); §1 Do not restate a formula)

*Passage :*
```latex
We form its midpoint density $q^{15}$, reconstruct the least-action momentum by \eqref{eq:geovalue}, and calculate $\kappa^{15}=m^{15}/(hq^{15})$.
```
*Problème :* q^j is defined as the 'midpoint weight' (l. 349, Technical terms) but is called 'midpoint density' at ll. 1714, 1717, Fig. 9 (axis label and caption), ll. 1789, 1798, 5530, 5846, 5941, 'density weight' at l. 326 and 'action weight' at ll. 406, 3323, 4411. 'Midpoint action' (abstract l. 214, l. 3118) names the objective of (2) but is never defined.

*Correction proposée :* Use 'midpoint weight $q^{15}$' at l. 1714 and in the other places; if 'midpoint action' (abstract, l. 3118) is kept, define it after (2) as the objective of (2).

#### 155. PDF l. 541-542 — tex l. 1715–1716 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §3 No vague wording; §4 Define every object before using it

*Passage :*
```latex
The right panels resolve the transition near $x=0.55$.
```
*Problème :* 'Resolve' is vague. 'This window' (line 1716) refers to an interval that is never defined, and the uniqueness of i_M depends on that interval.

*Correction proposée :* "Let $W=[0.50,0.59]$ be the interval shown in the right panels of \cref{fig:diffusivityobservation}. Let $i_M$ be the unique index with $x_{i_M}\in W$, $\kappa^{15}_{i_M}>0$ and $\kappa^{15}_{i_M+1}<0$." Use $W$ also in the Table 12 caption instead of 'the window near $x=0.55$'.

#### 156. PDF l. 544 — tex l. 1718–1718 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §7 Comparisons in tables with self-contained captions; §1 Write the relation behind a comparison

*Passage :*
```latex
Write $\delta\kappa_M=\kappa^{15}_{i_M}-\kappa^{15}_{i_M+1}$ for the transition size.
```
*Problème :* Line 1719 and the comparison e_kappa < delta kappa_M (line 1738) use delta kappa_M, but Table 12 has no column for it. To check either statement, the reader must compute kappa_L - kappa_R by hand.

*Correction proposée :* Add to Table 12 a column $\delta\kappa_M=\kappa_L-\kappa_R$ and a column $e_\kappa/\delta\kappa_M$.

#### 157. PDF l. 546-548 — tex l. 1738–1738 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §3 No vague wording; §1 Do not restate a formula in words; write the relation behind a comparison

*Passage :*
```latex
The independent DR computation checks the scale of the IPM transition: each row of \cref{tab:diffusivityobservation} has $e_\kappa<\delta\kappa_M$, so the difference between the solvers is below the observed transition size.
```
*Problème :* 'Checks the scale of the IPM transition' is vague, and the clause after the colon restates e_kappa < delta kappa_M without giving the ratio.

*Correction proposée :* "On each grid, $e_\kappa/\delta\kappa_M\le2.7\cdot10^{-5}$ (\cref{tab:diffusivityobservation}). Since also $e_\kappa<\min(\kappa_L,-\kappa_R)$, the DR diffusivities at the two nodes have the same signs as the IPM diffusivities."

#### 158. PDF l. 1642 — tex l. 1777–1777 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §4 figures self-explanatory

*Passage :*
```latex
All curves use the color of this time on the scale of \cref{fig:positive-diffusivity}; solid, dashed and dash-dotted lines denote $M=63,127,255$.
```
*Problème :* All curves are at one time, so the color reference adds nothing, and it points to the color bar of a later figure.

*Correction proposée :* All curves are at $t=31/128$; solid, dashed and dash-dotted lines denote $M=63,127,255$.

#### 159. PDF l. 1648 (Fig. 9 caption, last sentence, no line number) — tex l. 1783–1783 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §1 Every sentence supports the nearby definition or observation; §3 No vague wording

*Passage :*
```latex
The right panels resolve the density minimum and momentum near the diffusivity sign change.
```
*Problème :* The sentence repeats line 1778 ('Right: the same arrays near the sign change at $x\simeq0.55$'), and 'resolve' is vague.

*Correction proposée :* Delete the sentence.

#### 160. PDF l. Fig. 10 caption, after line 549 (no line number) — tex l. 1803–1803 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §4 Standard names only

*Passage :*
```latex
Black curves join linear roots between opposite-sign adjacent diffusivity samples
```
*Problème :* 'Linear roots' is not a standard term.

*Correction proposée :* "Black curves join the zeros of the piecewise linear interpolant of $\kappa^j$ between adjacent nodes where $\kappa^j$ changes sign: solid for positive to negative, dashed for negative to positive."

#### 161. PDF l. 1784-1785 (Figure 10 caption) — tex l. 1805–1805 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §7 precise test descriptions

*Passage :*
```latex
On each grid $M=63,127,255$, all 104 transitions sampled at midpoint times $0.1\le t\le0.9$ lie within $0.52/M$ of a discrete local density minimum.}
```
*Problème :* It is ambiguous whether 104 is the number of transitions per grid or the total over the three grids. The figure shows only M=255, so the caption is the only source for the other grids.

*Correction proposée :* State the count per grid, for example: 'on each grid $M=63,127,255$, all $n_M$ transitions sampled at midpoint times $0.1\le t\le0.9$ ($n_{63},n_{127},n_{255}$ = [counts]) lie within $0.52/M$ of a discrete local density minimum', or 'all 104 transitions on each grid' if that is the case.

#### 162. PDF l. 555 — tex l. 1810–1810 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §1 Base style (stable terms); AGENTS.md style: use one stable term for each object (aussi : §5 Connect facts to the larger argument; §4 Define every object before using it)

*Passage :*
```latex
Write $w=m/h=q\kappa$ for the computed momentum per unit time where $q>0$.
```
*Problème :* m/h has three symbols and four names: v^j (l. 924), w (ll. 1717, 1810, 5583), ξ=-m/h (ll. 945, 6137); 'momentum per unit time' (ll. 368, Fig. 9 panel (c), 1810, 3193), 'momentum rate' (l. 1717), 'momentum-rate profiles' (l. 5583), 'time-rate value' (Technical terms). w^{15} is used at l. 1717 before w is introduced here. The entropic analogue is u=m/τ (l. 3990).

*Correction proposée :* Define once at l. 368: 'The momentum rate of cell $j$ is $w^j=m^j/h$.' Use $w^j$ at ll. 924-940, 1717, 1810 and 5583 and in the Technical-terms table. Mention xi only where it is the stored code variable.

#### 163. PDF l. 565-566 — tex l. 1823–1823 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* writing-rules.md §1 (delete asides)

*Passage :*
```latex
No prior proof of a limiting jump is needed for this implication.
```
*Problème :* An aside about what is not needed. It adds nothing to the inequality (23) or to Lemma F.1.

*Correction proposée :* Delete the sentence.

#### 164. PDF l. 574 — tex l. 1832–1832 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §5 Headings name their subject

*Passage :*
```latex
\paragraph{Action cost near a sign transition.}
```
*Problème :* The paragraph minimizes the action over the whole of T at prescribed momentum, not near a sign transition.

*Correction proposée :* \paragraph{Least action at prescribed momentum.}

#### 165. PDF l. 581 — tex l. 1838–1846 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §1 Do not restate a formula in words

*Passage :*
```latex
The minimizing density is proportional to the magnitude of the prescribed momentum.
```
*Problème :* Line 1846 ('The minimizing density is proportional to the magnitude of the prescribed momentum.') restates the formula $\rho=|w|/c_w$ of line 1845.

*Correction proposée :* Delete line 1846 only.

#### 166. PDF l. 576-577 — tex l. 1839–1839 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §3 No familiar, metaphorical or vague wording

*Passage :*
```latex
The trade-off can be made explicit if $w$ is fixed and only $\rho\ge0$ and $\int_\T\rho\,dx=1$ are imposed.
```
*Problème :* 'The trade-off' does not name the two competing quantities.

*Correction proposée :* "Fix $w$ and minimize $\int_\T w^2/(2\rho)\,dx$ over densities $\rho\ge0$ with $\int_\T\rho\,dx=1$; the conservation and endpoint constraints of the geodesic problem are not imposed."

#### 167. PDF l. 582-588 — tex l. 1847–1851 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §5 Connect facts to the larger argument; §1 Concise, no repetition; §3 Exact terms

*Passage :*
```latex
The action has no direct penalty on $\partial_x\kappa$.
```
*Problème :* 'The action has no direct penalty on $\partial_x\kappa$' is isolated and vague, 'the attaining density' is informal, and lines 1849 and 1851 give the same interpretation twice.

*Correction proposée :* Replace lines 1847-1851 by: "If $w$ is continuous and changes sign at an isolated zero $x_0$, the minimizer $\rho=|w|/c_w$ vanishes at $x_0$, and $\kappa=c_w\operatorname{sgn}(w)$ jumps between $-c_w$ and $c_w$ there. The action $\frac12\int_\T\rho\kappa^2\,dx$ contains no derivative of $\kappa$, so this jump adds no cost. In the geodesic problem, conservation and the endpoint conditions also couple $\rho$ and $w$. The calculation therefore only interprets the computed profiles; it proves neither a jump of $\kappa$ for a limiting minimizing geodesic nor the number of vacuum points."

#### 168. PDF l. 589, 591 — tex l. 1853–1869 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* AGENTS.md style: avoid vague run-in headings; §3 No hedge without a number; §1 Concise

*Passage :*
```latex
\Cref{fig:geofine} tests whether the narrow density minima persist when both space and time are refined for the peaked problem.
```
*Problème :* The heading 'Finer density profiles' and the caption title do not name the refinement; 'narrow density minima' has no width or value; the iteration cap is stated in the Table 13 caption, line 1869 and the Fig. 11 caption.

*Correction proposée :* Heading: \paragraph{Joint space--time refinement of the peaked geodesic.} First sentence: "\Cref{fig:geofine} shows the peaked densities at $(M,N)=(255,128)$ and $(511,256)$ and tests whether the interior density minima observed at $(63,64)$ persist." Delete line 1869 and the iteration-cap sentence of the Fig. 11 caption; \cref{tab:geofineruns} carries this information.

#### 169. PDF l. 593-595 — tex l. 1871–1872 — mineur — A4.8 Density minima and diffusivity transitions
*Règle :* §3 No hedge without a number; §4 No invented names (aussi : §3 hedge without a number)

*Passage :*
```latex
The roughly proportional refinements in \cref{tab:geofineruns} do not meet this condition.
```
*Problème :* 'Roughly proportional' does not state the relation between M and N (the runs have M+1=2N), and 'a joint-refinement vacuum result' names a result the paper does not state. The reader cannot see why the condition h\sqrt M\to\infty fails.

*Correction proposée :* Both runs have $M+1=2N$ and $h=1/N$, so $h\sqrt M=\sqrt{2N-1}/N$ decreases from $0.125$ ($N=128$) to $0.088$ ($N=256$). The condition $h\sqrt M\to\infty$ of \cref{lem:vacuumcriterion} therefore fails along these runs, and the adjacent-node bound does not apply to them. They show that the narrow minima persist, but they do not verify the hypotheses of \cref{lem:vacuumcriterion}.

#### 170. PDF l. 608-609 — tex l. 1941–1941 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §3 Exact terms; §6 Say why a step is taken

*Passage :*
```latex
The closed constraint $m\ge0$ is needed because the least-action momentum has at least one zero entry in each cell.
```
*Problème :* 'The closed constraint is needed' does not state what fails with the open constraint m>0. The reader must go to Appendix F.6 to learn that the infimum is not attained.

*Correction proposée :* For a given density path, $m_+^j$ has a zero entry in each cell. Under the open constraint $m>0$ the infimum is therefore not attained, so we impose the closed constraint $m\ge0$.

#### 171. PDF l. 611-614 — tex l. 1945–1952 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §4 Different objects, different symbols

*Passage :*
```latex
For DR, define $a_+(q,v)=a(q,v)+\iota_{\{v\ge0\}}(q,v)$ in scaled momentum coordinates.
```
*Problème :* In the DR sentence, $v$ stands for the scaled momentum $\widetilde m=\sqrt\beta m$ (and the prox input is written $\widehat v$ whereas \eqref{eq:prox} uses $\widehat m$); two lines later $v_i^j=m_i^j/h$ is the IPM variable. One letter denotes two scalings of the momentum in consecutive sentences.

*Correction proposée :* For DR, define $a_+(q,\widetilde m)=a(q,\widetilde m)+\iota_{\{\widetilde m\ge0\}}(q,\widetilde m)$, with $\widetilde m=\sqrt\beta m$. Then $\prox_{b a_+}(\widehat q,\widehat m)=\prox_{b a}(\widehat q,\max\{\widehat m,0\})$, in the notation of \eqref{eq:prox}. For IPM, keep $v^j=m^j/h$ and add $v_i^j\ge0$ to the conic formulation of \cref{sec:geocone}.

#### 172. PDF l. 615-616 — tex l. 1953–1953 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §1 Delete asides; §8 Implementation matches the text

*Passage :*
```latex
The implementation accounts for the opposite momentum sign in the existing solver code.
```
*Problème :* An implementation aside that does not state the implemented constraint.

*Correction proposée :* The code stores $\xi=-m/h$ (\cref{sec:geocone}), so the implemented constraint is $\xi_i^j\le0$.

#### 173. PDF l. 617 — tex l. 1955–1955 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §5 Motivate the construction before giving it

*Passage :*
```latex
We use the diffuse endpoints defined in \cref{sec:geodata}.
```
*Problème :* The text switches from the peaked pair to the diffuse pair for the nonnegative-diffusivity test without saying why.

*Correction proposée :* Action: state the reason for the choice, for example: "We use the diffuse endpoints defined in \cref{sec:geodata}; their second moment about $1/2$ decreases (\cref{rem:martingale}), so they are not in convex order." Replace this by the author's actual reason if it differs.

#### 174. PDF l. 618-620 — tex l. 1957–1958 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §3 Exact terms; §1 Concise, no repetition

*Passage :*
```latex
Nonnegative momentum raises the minimum action by about a factor of 17 on both grids (\cref{tab:positive-cost}).
```
*Problème :* 'About a factor of 17' rounds an interval enclosure. Line 1958 repeats line 1942 ('\Cref{app:positive-dual} ... gives the corresponding dual bound').

*Correction proposée :* The ratio $E^+_{M,N}/E_{M,N}$ equals $17.39$ for $(M,N)=(63,64)$ and $17.43$ for $(127,128)$ (\cref{tab:positive-cost}). Delete the sentence of line 1958, which repeats line 1942.

#### 175. PDF l. 620-622 (Table 15 header at pdf text line 1910, before line 623) — tex l. 1983–1989 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §4 Tables are self-explanatory; §7 Precise test descriptions

*Passage :*
```latex
Momentum & DR $\beta$ & DR iterations & IPM iterations & DR residual & Density difference\\
```
*Problème :* The DR weight changes from $10^6$ to $10^7$ between the two rows without explanation, and the column 'DR residual' does not name the quantity $r_\ell$ defined in the DR section.

*Correction proposée :* Rename the column head to "DR $r_\ell$". Add to the caption the reason for $\beta=10^7$ in the nonnegative row (author to supply it, for example the value that reached the threshold $10^{-10}$).

#### 176. PDF l. 628-630 — tex l. 2017–2017 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §3 No vague wording; formulas instead of verbal mathematics

*Passage :*
```latex
For a continuous diffusion on $\R$, a nonnegative coefficient in $\partial_t\rho=\partial_{xx}(\rho\kappa)$ corresponds to a martingale formulation under the required integrability assumptions \cite{HT19}.
```
*Problème :* 'Corresponds to a martingale formulation' and 'the required integrability assumptions' state neither the relation nor the assumptions.

*Correction proposée :* If $\kappa\ge0$ and $\rho$ solves $\partial_t\rho=\partial_{xx}(\rho\kappa)$ on $\R$ with the integrability condition of \cite{HT19} (state it here), then $\rho(t,\cdot)$ is the law of $X_t$ for a martingale solution of $dX_t=\sqrt{2\kappa(t,X_t)}\,dW_t$.

#### 177. PDF l. 631-632 — tex l. 2019–2036 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §4 Standard names only; §3 No metaphors (aussi : §4 Standard names only (scan for invented names); §4 standard names only (invented name); tables self-explanatory)

*Passage :*
```latex
The convex moment in \cref{tab:diffuse-moments} decreases between the endpoints.
```
*Problème :* 'Convex moment' is not a standard name; the quantity is the second moment about 1/2, <(x-1/2)^2 nu>. The Table 16 caption uses 'Convex-moment check'. 'Motion around the periodic boundary changes the lift' (line 2019) is informal, and 'lift' is not defined.

*Correction proposée :* A law on $\T$ does not determine a law on $\R$: paths on $\T$ with the same endpoint laws can give different laws of the unwrapped position on $\R$. The second moment about $1/2$, $\avg{(x-1/2)^2\nu}$, decreases from $\DiffuseInitialMoment$ to $\DiffuseFinalMoment$ (\cref{tab:diffuse-moments}). Since $x\mapsto(x-1/2)^2$ is convex, this moment would be nondecreasing along a martingale. Table caption: "Second moment about $1/2$ of the diffuse endpoints".

#### 178. PDF l. 635-637 — tex l. 2023–2024 — mineur — A4.9 Nonnegative diffusivity: feasibility and action cost
*Règle :* §3 Exact terms; AGENTS.md style: name the precise quantity

*Passage :*
```latex
The measured cost increase is therefore for the periodic sign constraint.
```
*Problème :* 'Is therefore for' does not say what the ratio measures. 'The Fourier grid operator' (line 2023) is the defined operator L.

*Correction proposée :* Moreover, $L$ is not a Markov generator, so $m\ge0$ alone does not define a discrete martingale. The ratio $E^+_{M,N}/E_{M,N}$ in \cref{tab:positive-cost} therefore measures the cost of the constraint $m\ge0$ in the periodic discrete problem, not the cost of a martingale constraint.

### A5 Entropic evolution: accuracy and density minima

#### 179. PDF l. 645 — tex l. 2047–2052 — MAJEUR — A5.1 Baseline data and validation
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols (aussi : writing-rules.md §1 (remove a notation collision by changing a symbol); §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols)

*Passage :*
```latex
\qquad p\in\{2,4,8,16\},\quad\varepsilon=10^{-3}.
```
*Problème :* p(k)=-4π²k² is the Fourier symbol of L (l. 310), used in Part A and the appendices (ll. 616, 1336, 3685, (68)-(69), 5762, Algorithms I.2, I.4, I.10, I.14). In (26) p becomes the exponent of the initial data, used in Tables 17-23, 38, 40 and Figs. 13-15. Both meanings meet in one caption: Table 40 defines p(k) and then cites 'the reference p=16 entropic trajectory'; Algorithm I.14 takes the 'Fourier symbol p' and caches 'the exact bytes of p' while being applied to p=16 runs. p is also the mass Σ_{i∈A}P_i in App. E.3 (l. 5436), the sorted vector p=Δx a^j in Algorithm I.1, and stands for 𝔭 at l. 6733 ('The growth assumption on $p$').

*Correction proposée :* Write the grid symbol as $\widehat L(k)=-4\pi^2k^2$, which frees p for the exponent of (26). Alternatively keep p(k) and rename the exponent $n_{\rm p}$.

#### 180. PDF l. not found (caption of Fig. 13; text line 2135 of the PDF dump) — tex l. 2554–2554 — MAJEUR — A5.2 Density profiles
*Règle :* 4 Definitions (define every object before using it); 3 Register (no informal wording); 5 Connect facts to the larger argument (aussi : §4 Define every object before using it)

*Passage :*
```latex
For $p=16$, the recorded dip occurs at $t\simeq\BaselineRecordedDipTime$.
```
*Problème :* The caption uses 'recorded dip' before the dip time t_dip is defined in eq:dip (line 2797), without saying which quantity attains its minimum.

*Correction proposée :* For $p=16$, the dip time $t_{\rm dip}$ of \eqref{eq:dip}, at which $\min_i\nu_i^k$ is smallest over the recorded times, is $t_{\rm dip}=t_{19}\simeq\BaselineRecordedDipTime$.

#### 181. PDF l. 662-663 — tex l. 2561–2561 — MAJEUR — A5.3 Computational cost
*Règle :* §4 Define every object before using it; §4 Standard names only; AGENTS.md style: state which solver quantity is being used (aussi : §4 Define every object before using it; AGENTS.md style: use one stable term for each object)

*Passage :*
```latex
The checked DR kernel uses the normal component $(z_\nu-x_\nu)/\omega$ as a dual trial vector; any such vector is admissible in \eqref{eq:dual}.
```
*Problème :* The symbols $z_\nu$ and $x_\nu$ are used without definition or reference (they are defined in the appendix algorithms I.9-I.10), 'normal component' and 'dual trial vector' are undefined labels, and the sentence does not state which multiplier gives the DR lower bound nor that \eqref{eq:dual} is valid for every $\chi$.

*Correction proposée :* For DR, the multiplier inserted in \eqref{eq:dual} is $\chi=(z_\nu-x_\nu)/\omega$, where $z_\nu$ is the density block of the DR auxiliary vector and $x_\nu$ the density block of its proximal image (Algorithms I.9 and I.10). The bound \eqref{eq:dual} holds for every $\chi\in\R^M$ (\cref{prop:gap}), so this choice requires no optimality property of $\chi$. [Add one sentence explaining why this vector approximates an optimal multiplier at a DR fixed point.]

#### 182. PDF l. 663-665 — tex l. 2562–2564 — MAJEUR — A5.3 Computational cost
*Règle :* §5 Algorithms in pseudocode (stopping criteria, fallbacks, normalization)

*Passage :*
```latex
At each checkpoint, the positive proximal density is normalized, its least-action momentum is reconstructed, and the gap is checked with intervals before acceptance.
```
*Problème :* The stopping procedure behind Table 18 (DR interval check every 25 updates, acceptance at gap bound <=1e-9; IPM tolerances 1e-7, 1e-9, 1e-11 tried in turn) is given only in prose and in the caption, not in the Appendix I pseudocode, which describes different procedures (Algorithm I.11 dual by L-BFGS, Algorithm I.13 fallback). 'Checkpoint' and 'acceptance' have no threshold in the text.

*Correction proposée :* Add to Appendix I a numbered procedure for the single-step comparison, stating the DR checkpoint period (25 updates), the multiplier $\chi=(z_\nu-x_\nu)/\omega$, the IPM tolerance sequence $10^{-7},10^{-9},10^{-11}$, the call of Algorithm I.14, the acceptance threshold $\eta\le10^{-9}$ and the list of timed operations (to be taken from the code). In the text, replace the sentence by: 'At each checkpoint (every 25 DR updates), the proximal density is normalized, its least-action momentum is reconstructed, and the interval gap bound $\eta$ is computed; the candidate is accepted when $\eta\le10^{-9}$. Algorithm I.x specifies both tests; they differ from the stopping rules of Algorithms I.11 and I.13 used for the trajectories.'

#### 183. PDF l. Table 19 caption (no lineno), pdf text line ~2214; text 675 — tex l. 2616–2624 — MAJEUR — A5.3 Computational cost
*Règle :* §1 Write the relation behind a comparison (what is held fixed); §8 No claim stronger than the evidence

*Passage :*
```latex
These are different stopping rules; \cref{sec:flowdata} gives the attained IPM accuracy.
```
*Problème :* Table 19 compares DR stopped at relative update norm 1e-13 with IPM stopped at gap 1e-14, and the attained DR optimization gap is not reported, so the accuracy at which the timings are compared is not given for DR.

*Correction proposée :* Report the largest floating-point step gap over the 48 DR steps next to the IPM value (or state that it was not measured), and write: 'With these stopping rules the largest DR step gap is [value] and the largest IPM gap is [value]; the timing comparison holds at these accuracies.'

#### 184. PDF l. 675 (text); Table 19 caption (no lineno) — tex l. 2622–2655 — MAJEUR — A5.3 Computational cost
*Règle :* AGENTS.md style: state which solver quantity is used; §1 what is held fixed in a comparison (aussi : §1 Name the precise quantity; avoid ambiguous references)

*Passage :*
```latex
DR stops at relative update norm $10^{-13}$.
```
*Problème :* The caption of Table 19 says 'DR stops at relative update norm $10^{-13}$' without the criterion of \cref{alg:jko-dr}, which is $\|Y-X\|_2\le\varepsilon_{\rm DR}\|Z\|_2$. The comparison sentence at l.2655 gives no ratio.

*Correction proposée :* Caption: 'DR stops when $\|Y-X\|_2\le10^{-13}\|Z\|_2$ (\cref{alg:jko-dr}).' Line 2655: 'Under these stopping rules, the IPM time is $0.45$ to $0.56$ times the DR time for each baseline exponent (\cref{tab:timing}).'

#### 185. PDF l. not found (Table 19 caption, no lineno; text near the line 'DR stops at relative update norm 10-13') — tex l. 2622–2622 — MAJEUR — A5.3 Computational cost
*Règle :* §4 Define every object before using it; AGENTS.md style: state which solver quantity is being used

*Passage :*
```latex
DR stops at relative update norm $10^{-13}$.
```
*Problème :* The caption of Table 19 says 'relative update norm' without defining it. The same phrase appears in Table 39 for a geodesic run whose stopping test (r_l of l. 985, or ||Delta||/r_ref in Algorithm I.5) is a different normalization from the entropic test ||Delta||_2<=eps_DR||Z||_2 of Algorithm I.10.

*Correction proposée :* Replace the phrase in the Table 19 caption by the test itself: 'DR stops when $\|Y-X\|_2\le10^{-13}\|Z\|_2$ (Algorithm I.10).' In the Table 39 caption state the geodesic test: 'DR stops when $\|\Delta\|_2/r_{\rm ref}\le10^{-12}$ (Algorithm I.5).'

#### 186. PDF l. 679-681 (text); Table 21 caption (no lineno) — tex l. 2680–2687 — MAJEUR — A5.3 Computational cost
*Règle :* AGENTS.md style: state which solver quantity and stopping tolerance; §1 what is held fixed

*Passage :*
```latex
The difference is $\max_k\|\nu_{\rm DR}^k-\nu_{\rm IPM}^k\|_{1,M}$ at saved time levels.
```
*Problème :* The caption of Table 21 gives neither the DR stopping rule and tolerance, nor beta and omega, nor whether 'DR iterations' are totals over the 48 steps, although the text at l.2707 compares these counts with those of Table 19.

*Correction proposée :* Add to the caption: 'DR uses $\beta=[\ldots]$, $\omega=[\ldots]$ and stops when $\|Y-X\|_2\le[\varepsilon_{\rm DR}]\|Z\|_2$ (\cref{alg:jko-dr}); iteration counts are totals over the 48 steps; $\nu_{\rm DR}^k$ is the normalized proximal density.' Fill the brackets from the saved runs, and state whether the stopping rule equals that of \cref{tab:timing}.

#### 187. PDF l. Table 21 caption (no lineno), pdf text line 2266 — tex l. 2686–2686 — MAJEUR — A5.3 Computational cost
*Règle :* AGENTS.md style: captions give stopping tolerances; §7 Precise test descriptions

*Passage :*
```latex
\caption{DR check of the two contrast-test trajectories at $p=16$, $M=128$, on the same 48-step time grid as \cref{tab:flowcontrast}.
```
*Problème :* The caption and text of Table 21 do not state the DR stopping rule, proximal kernel and parameters for these runs, so the DR counts cannot be compared with Table 19.

*Correction proposée :* Add to the caption the DR kernel, the parameters $\beta$ and $\omega$ and the stopping rule of these runs (relative update norm, as in \cref{tab:timing}, if it is the same). Add the $\varepsilon=10^{-3}$ row (19601 iterations) only if the same rule was used.

#### 188. PDF l. 704-707 — tex l. 2874–2876 — MAJEUR — A5.5 Time refinement
*Règle :* §7 Each numerical study ends with its conclusion; §8 No claim stronger than the evidence; §1 Write the relation behind a comparison

*Passage :*
```latex
Time refinement reveals a larger decrease of the minimum and removes the non-monotone baseline dependence on $\varepsilon$ (\cref{tab:dip}).
```
*Problème :* The conclusion does not say that d has not converged under time refinement. From Fine 2 to Fine 3, d still decreases by 4% (eps=1e-3: .224 to .216) up to 25% (eps=1e-8: .024 to .018). A reader may take the Fine 3 values as converged. 'Main limitation on that grid' (next sentence) is vague; the relation behind it is that doubling M changes no displayed digit, while Fine 1 lowers d by at least 23%.

*Correction proposée :* In every row of \cref{tab:dip}, $d_{M,\mathcal T}$ on $\mathcal T_3$ is smaller than on the baseline grid, and on $\mathcal T_1$ to $\mathcal T_3$ it decreases as $\varepsilon$ decreases. The change from $\mathcal T_2$ to $\mathcal T_3$ is still between 4\% and 25\%, so the $\mathcal T_3$ values are not converged in time. On the baseline grid, doubling $M$ leaves the three displayed digits unchanged, whereas $\mathcal T_1$ lowers $d$ by at least 23\%; the time grid, not $M$, therefore determines the baseline error in $d$. The $M$ check does not apply to the refined grids.

#### 189. PDF l. 722-724 — tex l. 2901–2904 — MAJEUR — A5.6 Order and scale of the initial minimum
*Règle :* §1 Base style (stable terms); §3 Exact terms; AGENTS.md style: use one stable term for each object

*Passage :*
```latex
For the two highest orders tested, reducing the positive floor produces earlier and deeper minima.
```
*Problème :* Part C calls the additive constant delta of (28) a 'floor', the same word as the uniform lower bound (P) of Part B (ll. 3400-3522, 7311-7694). 'Reducing the positive floor' can therefore be read as weakening (P). Part B also names (P) 'positivity floor', 'positivity assumption' and 'positivity condition'.

*Correction proposée :* At ll. 2903, 2989 and 3107 call delta the 'offset of the initial data (28)': 'For the two highest orders tested, decreasing the offset $\delta$ gives earlier and deeper minima.' Keep 'floor' only for (P), and call (P) 'the floor (P)' at ll. 3834 and 7123.

#### 190. PDF l. 727-740 — tex l. 2943–2973 — MAJEUR — A5.6 Order and scale of the initial minimum
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols (aussi : §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols)

*Passage :*
```latex
Y=\frac{x-1/2}{\ell_\delta},\quad T=\frac{t}{\ell_\delta^4},\quad
```
*Problème :* The rescaling (29)-(30) reuses letters that already name DR objects in Part A: T is the linearized DR matrix (10) and, by Table 1, the observation horizon (also ll. 3402, 3529); Y is the projected output Y^ℓ (l. 530); U is the DR variable U=(ν,m,q) (l. 483); R=1/ℓ_δ (l. 2958 and the R columns of Tables 28 and 30) is the proximal derivative R (l. 567), and R is also dt⊗μ_t (34), R_512 (Table 33) and a truncation level (l. 7546). ℓ is the DR iteration index, and a_0 (l. 2949) is one more meaning of a. Table 28 ('0≤T≤0.003') and T_dip (Table 27) use T without saying which T.

*Correction proposée :* Use new symbols for the rescaled problem, for example $\mathsf y$, $\mathsf t$, $\mathsf u(\mathsf t,\mathsf y)$ and circle length $\mathsf L_\delta=1/\ell_\delta$. Write $\rho^0_{\min}$ instead of $a_0$. Apply the change in (29)-(30), Tables 27-30 and App. G.

#### 191. PDF l. 746-751 and Table 28 caption (after line 752) — tex l. 2995–3015 — MAJEUR — A5.6 Order and scale of the initial minimum
*Règle :* §7 Precise test descriptions; §5 Algorithms (procedure defined by unknowns, data, stopping rule)

*Passage :*
```latex
The baseline settings are 32 points per unit length and 328 time steps, with first positive time $T=10^{-6}$.
```
*Problème :* The rescaled computations are incompletely specified: the solver, the node count per circle of length $R$, the discrete operator on that circle, the last time and ratio of the 328-step grid, and the tolerances are not stated (only 'first positive time $T=10^{-6}$' and points per unit length).

*Correction proposée :* State in the text before \cref{tab:inner}: the solver (IPM), the number of nodes $32R$ ($16R$ for $R=16$), the operator $L$ used on the circle of length $R$, the time grid (328 geometric steps from $T=10^{-6}$ to the final time, with its ratio), and the solver tolerance and gap acceptance threshold used (give the values recorded in the source records).

#### 192. PDF l. 749-751 — tex l. 2998–2999 — MAJEUR — A5.6 Order and scale of the initial minimum
*Règle :* §6 Detailed derivations; verify the mathematics; §1 Name the precise hypothesis

*Passage :*
```latex
The scaling invariance proved in \cref{app:inner} permits normalizing the initial profile to unit mass before the solve.
```
*Problème :* Appendix G proves amplitude invariance for the PDE (5). The computation solves the discrete entropic step (4), and PDE invariance does not imply that the discrete minimizers scale. The property needed is the homogeneity of (4): with mass conserved, A(c nu, c m)=c A(nu,m) and E(c nu)=c E(nu)+const, so (c nu*, c m*) is the minimizer for the data c nu^old. The reader may believe that the PDE property justifies the discrete normalization.

*Correction proposée :* The entropic step \eqref{eq:step} is homogeneous: $\A$ is positively $1$-homogeneous, and for $\nu$ of mass $c$ the entropy $\E$ equals $c\,\E(\nu/c)$ up to terms that are fixed by the mass. Hence, if $(\nu^*,m^*)$ solves \eqref{eq:step} for the data $\nu^{\rm old}$ of unit mass, then $(c\nu^*,cm^*)$ is the minimizer of the same step for the data $c\nu^{\rm old}$ (detail to be added in an appendix). We therefore solve with unit-mass data and multiply the computed densities by the initial mass $c$ to recover $U$ (cf. \cref{app:inner} for the PDE).

#### 193. PDF l. 2539 of pdf text, Table 28 header (no lineno) — tex l. 3005–3017 — MAJEUR — A5.6 Order and scale of the initial minimum
*Règle :* §4 tables self-explanatory; §3 vague wording; §8 distinguish observed and conjectured (aussi : writing-rules.md §4 (tables are self-explanatory); §3 (no vague wording); §8 (claims supported by results); §3 No hedges without a number; §4 Define before use; §8 Claims supported by results; §4 Tables are self-explanatory; §3 No vague wording; §8 Claims supported by results)

*Passage :*
```latex
Runs with failed gap tests or large discrepancies between the calculated density $\nu$ and the Gibbs density $w(\chi)$ in \eqref{eq:gibbs} are omitted.
```
*Problème :* The caption of Table 28 omits the numerical thresholds for 'failed gap tests' and 'large discrepancies' (Table 30 shows retained runs at most $3\cdot10^{-4}$ and rejected runs at $0.02$ and $0.03$). The 'Interpretation' column asserts causes ('grid effects', 'time error still visible') that only the order-8 comparison at l.3034 supports with numbers.

*Correction proposée :* State the thresholds in the caption: 'runs are omitted when the step-gap test at threshold $[\ldots]$ fails, or when $|\log(\nu_i/w_i(\chi))|>[a]$ at a minimum-density node'. Delete the Interpretation column and report in the text, with numbers, the comparisons made for each order (as at l.3034 for order 8).

#### 194. PDF l. 761-765 — tex l. 3042–3049 — MAJEUR — A5.7 Accuracy at the smallest entries
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols

*Passage :*
```latex
w(\chi)=\frac{\exp s(\chi)}{\avg{\exp s(\chi)}}.
```
*Problème :* In (31) w(χ) is a probability density on the grid. In the same Part A, w=m/h=qκ is a momentum rate (Sec. A4.8, ll. 1717, 1810-1840, Table 12, App. F.4-F.5). w is also the DR perturbation (δν,δm̃,δq) (ll. 4245, 4316, 4490-4516, 4720-4759), the vectors w_n (l. 4795), the weights w_i (ll. 6008, 6287), the reference density in KL_M(ν|w) (l. 5385), w_s (l. 6889) and the inverse w at l. 7104. A density and a momentum carry the same letter in Secs. A4.8 and A5.7.

*Correction proposée :* Write the Gibbs density as $\nu_\chi=\exp s(\chi)/\avg{\exp s(\chi)}$ in (31), Tables 28 and 30 and the later uses. Keep w for the momentum rate only.

#### 195. PDF l. 639-642 — tex l. 2042–2043 — mineur
*Règle :* §1 Organise as question, assumptions, derivation, conclusion; delete announcements; §3 No vague wording

*Passage :*
```latex
We then study the decrease of the density minimum, its dependence on the initial profile and time grid, and the accuracy needed to resolve small density values.
```
*Problème :* The section opens with a list of topics instead of the question, and 'the accuracy needed to resolve small density values' names no quantity.

*Correction proposée :* This section asks how far the minimum $\min_i\nu_i^k$ decreases along the entropic trajectory, how the decrease depends on $p$ in \eqref{eq:flowdata} and on the time grid, and which primal--dual gap and spatial grid are required to resolve it. (Adjust the last item to the quantities actually studied in the section.)

#### 196. PDF l. 652-654 — tex l. 2054–2063 — mineur — A5.1 Baseline data and validation
*Règle :* §4 Define every object before using it; AGENTS.md style: one stable term for each object

*Passage :*
```latex
For each baseline initial datum, IPM computes the full time grid, using the accepted density as the prescribed density for the next step.
```
*Problème :* The same object is called 'accepted' (line 2062) and 'retained' (line 2063, Table 17), the acceptance test is not stated in the main text, and 'computes the full time grid' should read 'computes the trajectory on the full time grid'.

*Correction proposée :* For each $p$, IPM computes $\nu^1,\dots,\nu^{48}$ on this time grid. A step is accepted when its interval primal--dual gap is at most $10^{-14}$ (\cref{alg:jko-robust}), and the accepted output is the prescribed density $\nu^{\rm old}$ of the next step. Use 'accepted step' in line 2063 and in Table 17.

#### 197. PDF l. 650-651 — tex l. 2060–2060 — mineur — A5.1 Baseline data and validation
*Règle :* §1 Write the relation behind a comparison; §5 Motivate the construction

*Passage :*
```latex
The geometric time grid samples the early evolution more finely; \cref{tab:dip} compares the recorded minima under time refinement.
```
*Problème :* 'More finely' has no reference grid and no ratio. The grid is not geometric at k=1: tau_1 = 10^{-6} > tau_2 ≈ 2.2·10^{-7}. The reason for small early steps (the minimum decreases at times of order 10^{-5}) is not given.

*Correction proposée :* Here $\tau_1=10^{-6}$ and, for $k\ge2$, $\tau_k=(1-10^{-4/47})\,t_k$, so $\tau_k$ increases by the factor $10^{4/47}\approx1.22$ per step, from $\tau_2\approx2.2\cdot10^{-7}$ to $\tau_{48}\approx1.8\cdot10^{-3}$. The early steps are small because the density minimum decreases at times of order $10^{-5}$; \cref{tab:dip} compares the recorded minima under time refinement.

#### 198. PDF l. 656-658 (Table 17 caption, last sentence, after line 655) — tex l. 2077–2077 — mineur — A5.1 Baseline data and validation
*Règle :* §4 Standard names only, no invented names

*Passage :*
```latex
Each bound concerns the minimizing successor for that step's supplied input and fixed operator.
```
*Problème :* 'The minimizing successor for that step's supplied input and fixed operator' does not state which problem the bound concerns: which $\nu^{\rm old}$, which $\tau$, which operator.

*Correction proposée :* Each bound concerns the minimizer $\nu^*$ of \eqref{eq:step} with $\nu^{\rm old}$ equal to the density passed to that step, $\tau=\tau_k$, and the operator $L$. It does not include errors in the passed density.

#### 199. PDF l. 657-659 — tex l. 2082–2084 — mineur — A5.2 Density profiles
*Règle :* 1 Base style (connected argument); 5 Announce the role of each paragraph / Connect facts to the larger argument; 7 Each numerical study ends with its conclusion (aussi : 3 Register (no vague wording or hedges without a number); 4 Two names for one object; §3 hedge without a number)

*Passage :*
```latex
In \cref{fig:flowprofiles}, the initial peaks decrease and spread, while the late IPM profiles approach unit density.
The logarithmic panels resolve the early decrease near the density minimum.
The curves connect computed nodes and do not bound errors between nodes or time levels.
```
*Problème :* The subsection does not state the role of the figure with respect to the section's question (decrease of the density minimum, quantified in sec:minimum), and ends with a caveat that does not follow from the previous sentences and has no conclusion linking the profiles to the minimum.

*Correction proposée :* Open with the role, then link the log panels to the minimum: "\Cref{fig:flowprofiles} shows the densities $\nu^k$ of the four baseline IPM trajectories; the decrease of their minima below $\min_i\nu_i^0$ is quantified in \cref{sec:minimum}. The logarithmic panels show the values near the minimum. The interval bounds of \cref{tab:baseline-validation} concern the optimization accuracy at the nodes and time levels only." Add any numerical statement about the minimum only after checking it against the trajectory data.

#### 200. PDF l. 658-659 — tex l. 2084–2084 — mineur — A5.2 Density profiles
*Règle :* 3 Register and wording (verbs that give a role to objects; exact terms); 3 Concise

*Passage :*
```latex
The curves connect computed nodes and do not bound errors between nodes or time levels.
```
*Problème :* A plotted curve cannot 'bound' an error; the intended statement (nodal values only, accuracy information only from the table) is unclear.

*Correction proposée :* Each curve joins the nodal values $\nu_i^k$ by line segments. The bounds of \cref{tab:baseline-validation} concern the optimization accuracy at the nodes and time levels $t_k$ only; they give no bound between nodes or between time levels.

#### 201. PDF l. not found (color bar label of Fig. 13; text line 2127 of the PDF dump, no lineno) — tex l. 2548–2548 — mineur — A5.2 Density profiles
*Règle :* 4 Definitions, notation and names (one stable term for each object; no invented names)

*Passage :*
```latex
\node[font=\small,anchor=south] at (4.5,.20) {Flow time $t>0$ (logarithmic color scale); black dashed: $t=0$};
```
*Problème :* The color-bar label introduces the name 'flow time' used nowhere else and does not tie the scale to the grid t_k.

*Correction proposée :* Time $t_k$, $1\le k\le48$ (logarithmic color scale); black dashed: $t_0=0$

#### 202. PDF l. not found (caption of Fig. 13; text line 2132 of the PDF dump) — tex l. 2550–2551 — mineur — A5.2 Density profiles
*Règle :* 4 Definitions (define every symbol; tables and figures self-explanatory); AGENTS.md style: state which solver quantity is being used; captions identify what each curve records

*Passage :*
```latex
\caption{All 49 saved density profiles of each baseline IPM trajectory, with $M=128$ and $\varepsilon=10^{-3}$.
Each row shows the same profiles on linear and logarithmic vertical scales.
```
*Problème :* The caption does not state that the plotted quantity is the accepted IPM density nu^k at the grid times t_k of sec:flowdata, nor that the rows are p=2,4,8,16 (given only in panel titles); 'saved' names storage.

*Correction proposée :* \caption{Densities $\nu^k$, $0\le k\le48$, of the four baseline IPM trajectories for \eqref{eq:flowdata}, with $M=128$ and $\varepsilon=10^{-3}$; $\nu^k$ is the accepted density at time $t_k$ (\cref{sec:flowdata}). Rows: $p=2,4,8,16$. Each row shows the same densities on a linear (left) and a logarithmic (right) vertical scale.

#### 203. PDF l. not found (caption of Fig. 13; text line 2134 of the PDF dump) — tex l. 2552–2553 — mineur — A5.2 Density profiles
*Règle :* 7 Figures (every curve is named in a legend or the caption); 4 Definitions

*Passage :*
```latex
The black dashed curve is the initial density; colors specify the 48 positive times from $10^{-6}$ to $10^{-2}$.
The times follow the grid in \cref{sec:flowdata}; no time interpolation is used.
```
*Problème :* The curves for the first and last positive times (colors flowtime0 and flowtime47) are drawn with line width .85pt and the other 46 with .45pt. The caption does not say this, so the reader cannot identify the two thick colored curves. The times are given as a range rather than as the defined grid t_k.

*Correction proposée :* The black dashed curve is $\nu^0$. Colors encode $t_k$, $1\le k\le48$, of \cref{sec:flowdata} on the logarithmic scale of the color bar; the two thicker colored curves are $\nu^1$ ($t_1=10^{-6}$) and $\nu^{48}$ ($t_{48}=10^{-2}$). Only the recorded times $t_k$ are plotted; there is no interpolation in time.

#### 204. PDF l. 661-662 — tex l. 2559–2560 — mineur — A5.3 Computational cost
*Règle :* §1 Base style (question, assumptions, derivation, conclusion) and §5 Announce the role of each paragraph; AGENTS.md style: name the precise quantity

*Passage :*
```latex
\Cref{tab:common-entropic} compares individual steps with identical supplied old densities and a common independently validated gap target.
```
*Problème :* The subsection opens on a table and states 'common independently validated gap target' without the value (10^{-9}, given only in the caption of Table 18) or the quantity that is bounded.

*Correction proposée :* We compare the time that DR and IPM need to reach the same validated accuracy on one entropic step from $\nu^{\rm old}=\nu^0$ of \eqref{eq:flowdata}, with $(M,p,\varepsilon)$ as listed in \cref{tab:common-entropic} and $\tau=10^{-6}$. Each solver stops at the first candidate whose interval upper bound on the optimization gap $J_\tau(\nu)-D_\tau(\chi)$ is at most $10^{-9}$.

#### 205. PDF l. not found (Table 18 caption, no lineno) — tex l. 2570–2586 — mineur — A5.3 Computational cost
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Tables are self-explanatory

*Passage :*
```latex
DR uses $\beta=1/\tau$ and $\omega=f\sqrt{\min\nu^{\rm old}\max\nu^{\rm old}}$, with all three tested factors reported.
```
*Problème :* f here is a numerical factor (column 'Solver (f)' of Table 18; Table 38). f is also the endpoint profile (ll. 973-976), the internal-energy integrand of ℰ_c and (E2)-(E3) (Table 1 'f=e'), the reduced proximal objectives f(q), f_ent (ll. 4041, 4065), the Pinsker function f_q (l. 5456), a generic convex function (l. 4189) and the subscript of ω_f (l. 7546).

*Correction proposée :* Write the factor as $c_\omega$ with $\omega=c_\omega\sqrt{\min\nu^{\rm old}\max\nu^{\rm old}}$ in Tables 18 and 38 and l. 4596. Write the endpoint profile at l. 974 as $\mathfrak f$.

#### 206. PDF l. Table 18 caption (no lineno) — tex l. 2586–2586 — mineur — A5.3 Computational cost
*Règle :* §4 tables self-explanatory; AGENTS.md style: name the precise quantity (aussi : writing-rules.md §1 (delete editorial history); §4 (tables are self-explanatory); §4 Define every object; AGENTS.md style: one stable term for each object; §1 avoid vague references; §4 Different objects, different symbols; §4 Tables are self-explanatory)

*Passage :*
```latex
Common-input entropic comparison for \eqref{eq:flowdata} at $\tau=10^{-6}$. Displayed gap bounds are rounded upward. Every row has an interval optimization-gap bound at most $10^{-9}$, with mass corrections from \cref{app:mass} and the binary64 Fourier symbol specified in the archive.
```
*Problème :* Caption of Table 18: 'the binary64 Fourier symbol specified in the archive' refers to an undefined 'archive' and does not say which operator is meant; \cref{tab:operator-rounding} and the text at l.5768 indicate that entropic certificates use the supplied rounded symbol. 'Common-input' does not name the old densities, and 'gap bound' is not tied to a symbol.

*Correction proposée :* Replace the sentence by: 'Each row is one entropic step with $\tau=10^{-6}$ from the same supplied old density $\nu^{\rm old}$ [name it] for all solvers. The gap bound is the interval upper bound on the optimization gap of \cref{app:geointerval,app:mass}-type validation [cite the section defining it] and is at most $10^{-9}$ in every row. The operator is the rounded Fourier operator of \cref{tab:operator-rounding}.'

#### 207. PDF l. Table 18 caption (no lineno), pdf text line ~2166 — tex l. 2586–2586 — mineur — A5.3 Computational cost
*Règle :* §1 Name the precise quantity; avoid ambiguous references

*Passage :*
```latex
The separate analytic spectral diagnostics are excluded.
```
*Problème :* The 'separate analytic spectral diagnostics' are not introduced in the text or the caption. The reader cannot tell what they are (the spectra of Table 38) or why they would be timed.

*Correction proposée :* The times exclude the computation of the local spectra reported in \cref{tab:entropic-parameter-check}.

#### 208. PDF l. 667-669 — tex l. 2592–2593 — mineur — A5.3 Computational cost
*Règle :* §3 No verbs that give intentions to objects / no vague wording; §1 avoid ambiguous references; §5 Connect facts to the larger argument (aussi : writing-rules.md §3 (no verbs of intention); §1 (write the relation behind a comparison); §3 verb giving intention to objects; hedge without a number)

*Passage :*
```latex
The three-value DR scan favors the proposed $\omega$ among the tested choices; \cref{tab:entropic-parameter-check} gives its additional selection cost and the final local spectra.
```
*Problème :* 'Favors' is vague, 'the proposed $\omega$' does not say which rule, and 'its additional selection cost' has no clear antecedent.

*Correction proposée :* For each of the three inputs, the factor $f=1$ (the rule $\omega=\sqrt{\min\nu^{\rm old}\max\nu^{\rm old}}$) gives the fewest DR iterations and the smallest DR times among $f\in\{0.3,1,3\}$. \Cref{tab:entropic-parameter-check} gives the total time of the three DR runs needed to compare the three factors, together with the final local spectra.

#### 209. PDF l. 667-668 — tex l. 2592–2594 — mineur — A5.3 Computational cost
*Règle :* §7 Each numerical study ends with its conclusion; §1 Write the relation behind a comparison

*Passage :*
```latex
IPM has the smaller total time for all three tested inputs.
```
*Problème :* 'IPM has the smaller total time' gives no ratio, although the DR(f=1)/IPM total-time ratio varies from 1.6 to 22 across the three inputs.

*Correction proposée :* For the three inputs, the total time of DR with $f=1$ is 7.5 times (M=32, p=4, ε=10^{-3}), 1.6 times (M=64, p=16, ε=10^{-3}) and 22 times (M=64, p=16, ε=10^{-6}) the IPM total time.

#### 210. PDF l. 671-672 — tex l. 2596–2598 — mineur — A5.3 Computational cost
*Règle :* §1 Delete editorial history; §5 Headings name the subject; AGENTS.md style: avoid vague run-in headings (aussi : writing-rules.md §1 (delete editorial history); §5 Headings)

*Passage :*
```latex
\paragraph{Archived trajectory comparison.}
```
*Problème :* The run-in heading 'Archived trajectory comparison' does not name the subject, and the first sentence does not say which DR kernel and which IPM procedure are used; Table 19 uses the historical DR kernel of Remark I.4 while Table 18 uses the residual-checked one (Algorithm I.9).

*Correction proposée :* Heading: 'Complete 48-step trajectories at $M=128$.' First sentence: 'Table 19 and Fig. 14 compare complete 48-step trajectories from the four baseline data, computed with the historical DR proximal kernel (Remark I.4) and the IPM procedure of Algorithm I.13; the caption of Table 19 lists both stopping rules.'

#### 211. PDF l. Table 19 caption (no lineno), pdf text line ~2209 — tex l. 2619–2619 — mineur — A5.3 Computational cost
*Règle :* AGENTS.md style: one stable term for each object; §4 Tables are self-explanatory; §8 Consistency between sections

*Passage :*
```latex
IPM iterations count only the retained solve at each step; times include all 49 calls for $p=16,4$ and all 48 calls for $p=8,2$.
```
*Problème :* 'IPM iterations' counts all attempts in Table 18 but only the retained solve in Table 19, and Table 20 says 'Counts include the retained solves', which is ambiguous. The caption of Table 19 does not say why there are 49 calls for 48 steps.

*Correction proposée :* Use one convention or name the column explicitly ('IPM iterations, all attempts' / 'IPM iterations, retained solves'). In Table 19, state which step called the fallback of Algorithm I.13 a second time for $p=16,4$ (to be taken from the run record). In Table 20: 'Counts are totals over the 48 retained solves.'

#### 212. PDF l. 675-676 — tex l. 2655–2656 — mineur — A5.3 Computational cost
*Règle :* §1 Write the relation behind a comparison; §1 Every sentence supports the nearby argument

*Passage :*
```latex
IPM is faster for each baseline exponent under these stopping rules (\cref{tab:timing}).
```
*Problème :* 'IPM is faster' gives no ratio; from Table 19 the median DR time is 1.8 to 2.2 times the median IPM time.

*Correction proposée :* For each $p\in\{2,4,8,16\}$, the median DR time is between 1.8 and 2.2 times the median IPM time (\cref{tab:timing}, with the stopping rules of its caption). These complete-trajectory timings do not measure convergence within an individual solve.

#### 213. PDF l. 677-678 — tex l. 2658–2658 — mineur — A5.3 Computational cost
*Règle :* §3 No vague wording; §7 Precise test descriptions

*Passage :*
```latex
To assess the cost of resolving smaller minima, we next vary input contrast at fixed grid and grid size at fixed initial profile
```
*Problème :* 'Resolving smaller minima' and 'at fixed grid' are vague. The sentence does not say that contrast is varied through epsilon, nor which grids are fixed (M=128 and the 48-step time grid). The grid-size test is a single first step at tau=1e-6, not a trajectory.

*Correction proposée :* To measure how the solver cost depends on the density contrast and on $M$, we vary $\varepsilon$ at $M=128$, $p=16$ on the 48-step time grid (\cref{tab:flowcontrast,tab:flowcontrastdr}), and we vary $M$ for the first step of the $p=16$, $\varepsilon=10^{-3}$ data at $\tau=10^{-6}$ (\cref{tab:flowgridsize}).

#### 214. PDF l. Table 22 caption (no lineno), pdf text line ~2283 — tex l. 2700–2703 — mineur — A5.3 Computational cost
*Règle :* §3 No unexplained jargon; §4 Tables are self-explanatory

*Passage :*
```latex
The $M=2048$ result has only a floating-point gap check.
```
*Problème :* The status 'AlmostSolved' is not explained in the table caption, and the floating-point gap of the $M=2048$ run is not reported.

*Correction proposée :* Explain in the caption that \texttt{AlmostSolved} is the Clarabel status for a solve that meets only reduced-accuracy tolerances, and report the floating-point gap of the $M=2048$ candidate (or say that no interval bound exists).

#### 215. PDF l. 679-681 — tex l. 2707–2709 — mineur — A5.3 Computational cost
*Règle :* §3 hedges without numbers and personifying verb; §1 numerator and denominator (aussi : writing-rules.md §3 (no verbs of intention, no hedge without a number); §1 (write the relation behind a comparison); §3 No hedges without a number; §1 Avoid 'the result'; §3 No verbs that give intentions to objects; no hedges without a number; §1 Write the relation behind a comparison)

*Passage :*
```latex
On the tested moderate grid, IPM handles the increased contrast with little change in work, while DR requires more iterations (\cref{tab:flowcontrast,tab:flowcontrastdr}).
```
*Problème :* 'moderate grid', 'handles', 'little change in work', 'more iterations' and 'expensive' (l.2708) give no numbers or reference values. Table 20 says 'Counts include the retained solves', while Table 19 counts only retained solves, so it is unclear whether the IPM totals are comparable.

*Correction proposée :* At $M=128$, the IPM totals lie between $2078$ and $2249$ iterations and between $2.36$ and $3.08$ s for maximum input contrasts from $3.0\cdot10^5$ to $1.1\cdot10^9$ (\cref{tab:flowcontrast}), against $2145$ iterations for $p=16$ at $\varepsilon=10^{-3}$ (\cref{tab:timing}). DR needs $1.4\cdot10^5$ and $3.9\cdot10^5$ iterations at $\varepsilon=10^{-5}$ and $10^{-6}$ (\cref{tab:flowcontrastdr}), against $2.0\cdot10^4$ at $\varepsilon=10^{-3}$. For the first step, the IPM solve time increases from $0.033$ s at $M=128$ to $374$ s at $M=2048$ (\cref{tab:flowgridsize}). In the caption of \cref{tab:flowcontrast}, replace 'Counts include the retained solves' by 'Counts include only the retained solve at each step'.

#### 216. PDF l. 683-687 — tex l. 2712–2716 — mineur — A5.3 Computational cost
*Règle :* writing-rules.md §5 (one topic per section; no detours); §7 (each numerical study ends with its conclusion) (aussi : §5 Announce the role of each paragraph; no detours; §7 Each numerical study ends with its conclusion; §3 No personification; §4 Define before use)

*Passage :*
```latex
\paragraph{Finer entropic profiles.}
For the finer space--time computation, DR avoids the dense factorization used by the IPM implementation.
```
*Problème :* The paragraph on the finer entropic profiles ($M=1024$, 384 DR steps) sits in 'Computational cost' and ends without a conclusion; the reader is not told how its relative minimum compares with the values of the time-refinement table.

*Correction proposée :* Keep the paragraph but end it with its conclusion, or move it to the subsection on the decrease of the minimum: 'At $M=1024$ with 384 geometric steps, the relative minimum is $0.2213$ at $t\simeq3.6\cdot10^{-5}$ (\cref{tab:flowfine-diagnostics}). It is below the baseline value $0.312$ and close to the value $0.216$ of the finest grid at $M=128$ (\cref{tab:dipgrids}). Since both grids change, this does not isolate the time-discretization error.'

#### 217. PDF l. Table 23 caption (no lineno) — tex l. 2726–2731 — mineur — A5.3 Computational cost
*Règle :* AGENTS.md style: stopping tolerances and solver quantity in captions

*Passage :*
```latex
Gap, mass-error, and iteration maxima are taken over the trajectory; the iteration cap is 50000.
```
*Problème :* The caption of Table 23 gives the iteration cap 50000 but not the DR stopping criterion and tolerance, and 'maximum floating-point step gap' does not state which density and dual trial vector define the gap.

*Correction proposée :* Add: 'Each step stops when $\|Y-X\|_2\le[\varepsilon_{\rm DR}]\|Z\|_2$ or after 50000 iterations (\cref{alg:jko-dr}). The step gap is $J_\tau(\nu)-D_\tau(\chi)$ for the normalized proximal density $\nu$ and $\chi=(z_\nu-x_\nu)/\omega$, evaluated in floating point.' Fill $\varepsilon_{\rm DR}$ from the saved run (the notebook default is $10^{-13}$).

#### 218. PDF l. Fig. 15 caption (no lineno), pdf text line 2333-2336; Table 23 caption pdf line 2299 — tex l. 2731–2782 — mineur — A5.3 Computational cost
*Règle :* AGENTS.md style: captions identify sampling and stopping tolerances

*Passage :*
```latex
The two panels show the same ten computed profiles; the legend gives their times.
```
*Problème :* The rule used to select the ten displayed profiles among the 385 saved ones is not stated (the times are 0, 1.00e-6, ..., the dip time 3.60e-5, ..., 1e-2). Neither caption gives the DR outer stopping tolerance or the proximal kernel; only the iteration cap 50000 is stated.

*Correction proposée :* State in the caption of Fig. 15 the rule used to select the ten displayed times, and in the caption of Table 23 the DR outer stopping tolerance and the proximal kernel used, in addition to the cap of 50000 iterations.

#### 219. PDF l. 688-703 (Fig. 15 caption, no lineno) — tex l. 2778–2778 — mineur — A5.3 Computational cost
*Règle :* §4 Define every object before using it; AGENTS.md style: attach numerical claims to the operator convention (aussi : §4 one stable term per object; define before use)

*Passage :*
```latex
The run uses the reference rounded Fourier operator.
```
*Problème :* 'Reference rounded Fourier operator' (here and Table 26 caption, l. 2934), 'binary64 Fourier symbol specified in the archive' (Table 18 caption), 'shared rounded Fourier operator' (Algorithm I.8), 'legacy Fourier operator' (Table 40) and 'supplied rounded symbol' (l. 5765) name one operator, defined only in App. H.2 (ll. 5761-5768) with no forward reference from Part A. Part A also uses the exact symbol for the geodesic certificates, so the reader cannot tell which L the entropic results and certificates use.

*Correction proposée :* At the first use in Part A, add 'the rounded Fourier symbol of App. H.2 (\cref{app:records})', and use one name for this operator in Tables 18, 26, 40, Fig. 15 and Algorithm I.8.

#### 220. PDF l. 696-697 — tex l. 2802–2802 — mineur — A5.4 Decrease of the minimum density
*Règle :* §7 Refer clearly to plots; §3 Exact terms; no hedges without a number (aussi : §3 hedge without a number)

*Passage :*
```latex
The four baseline trajectories decrease below their initial minima and then approach the uniform density over the recorded evolution.
```
*Problème :* Fig. 16 is never cited in the text, and the claim that the trajectories 'approach the uniform density' has no measure and is not visible in Fig. 16, whose time axis stops at $2\cdot10^{-4}$.

*Correction proposée :* For each $p\in\{2,4,8,16\}$, the relative minimum $\min_i\nu_i^k/\min_i\nu_i^0$ falls below 1 and then increases (\cref{fig:minimum}). [Support the approach to unit density by a number, for example $\max_i|\nu_i^{48}-1|$ at $t=10^{-2}$ taken from the saved runs, with a reference to \cref{fig:flowprofiles}.]

#### 221. PDF l. Fig. 16 caption, pdf text line 2387 — tex l. 2822–2826 — mineur — A5.4 Decrease of the minimum density
*Règle :* AGENTS.md style: captions identify what each curve records and the sampling; §4 one notation per object

*Passage :*
```latex
\caption{Relative density minimum for the baseline data \eqref{eq:flowdata}, with $\varepsilon=10^{-3}$ and $M=128$.
```
*Problème :* The caption of Fig. 16 does not name the solver or the plotted time window ($t\le2\cdot10^{-4}$), and the axis label writes $\nu_i(t)$ whereas the text uses $\nu_i^k$.

*Correction proposée :* Relative minimum $\min_i\nu_i^k/\min_i\nu_i^0$ for the baseline trajectories of \eqref{eq:flowdata} computed by [solver], with $\varepsilon=10^{-3}$ and $M=128$, at the saved times $t_k\le2\cdot10^{-4}$. Markers identify the saved time levels; segments connect them for display only; the dashed line is the value 1. Use $\nu_i^k$ in the axis label and move the sentence on \cref{tab:dip} to the text.

#### 222. PDF l. 699-703 — tex l. 2832–2836 — mineur — A5.5 Time refinement
*Règle :* §3 No vague wording; no hedges without a number; §6 Say why a step is taken

*Passage :*
```latex
A short decrease can be poorly resolved by the baseline time grid.
```
*Problème :* 'Short decrease' and 'poorly resolved' are vague. The text does not explain the end time 2e-4 of the test interval.

*Correction proposée :* If $\min_i\nu_i$ decreases and then increases within a time interval shorter than a step of the baseline grid, the baseline grid can miss its smallest value. [Next paragraph, after the grids:] The test interval ends at $t=2\cdot10^{-4}$, which exceeds every dip time recorded in \cref{tab:dip} (at most $3.6\cdot10^{-5}$).

#### 223. PDF l. 2396 of pdf text, Table 24 (no lineno) — tex l. 2842–2910 — mineur — A5.5 Time refinement
*Règle :* §4 one stable name per object

*Passage :*
```latex
Grid & First positive time & Consecutive-time ratio & Steps\\
```
*Problème :* The same geometric grids (first times 1e-8, 1e-9, 1e-10; ratios 10^{1/47}, 10^{1/94}, 10^{1/188}) are called 'Fine 1-3' in Tables 24-25 and 'T_1-T_3' in Tables 26-27, with different end times (2e-4 and 1e-3).

*Correction proposée :* Use $\mathcal T_1,\mathcal T_2,\mathcal T_3$ in all four tables, and state the end time where it differs (for example '$\mathcal T_j$ restricted to $t\le2\cdot10^{-4}$').

#### 224. PDF l. Table 24 (line 2396 of pdf text, 'Fine 1' rows), Table 26 caption (after line 724) — tex l. 2844–2931 — mineur — A5.5 Time refinement
*Règle :* AGENTS.md style: one stable term for each object; §4 Define every object

*Passage :*
```latex
Here $d_j=d_{128,\mathcal T_j}$ is the relative minimum from \eqref{eq:dip}, evaluated at every recorded time, including $t=0$.
```
*Problème :* The same three time grids are called 'Fine 1, 2, 3' in the refinement tables (tab:dipgrids, tab:dip) and $\mathcal T_1,\mathcal T_2,\mathcal T_3$ in tab:isolatedsurvey and tab:dipscaling; they differ only by their end time ($2\cdot10^{-4}$ versus $10^{-3}$, hence the different step counts), and $\mathcal T_j$ is defined only in a caption.

*Correction proposée :* Define $\mathcal T_1,\mathcal T_2,\mathcal T_3$ in \cref{tab:dipgrids} (first positive time and ratio) and use these symbols in \cref{tab:dipgrids,tab:dip} instead of 'Fine $j$'. State that \cref{tab:dip} restricts them to $[0,2\cdot10^{-4}]$ and that \cref{tab:isolatedsurvey} uses them up to $t=10^{-3}$.

#### 225. PDF l. Table 25 caption (no lineno) — tex l. 2867–2870 — mineur — A5.5 Time refinement
*Règle :* AGENTS.md style: stopping tolerances and acceptance in captions

*Passage :*
```latex
The columns use the baseline grid and the three grids in \cref{tab:dipgrids}, restricted to $0\le t\le2\cdot10^{-4}$.
```
*Problème :* The caption of Table 25 does not name the solver, its tolerance or the step-acceptance threshold of the 24 trajectories; the floating-point (not interval) status is stated only in the appendix.

*Correction proposée :* Add: 'All trajectories are computed by IPM with tolerance $[\ldots]$ and step-gap acceptance threshold $[\ldots]$ (floating-point; the minima are not interval-certified).' Fill the brackets from the saved runs.

#### 226. PDF l. 708-711 — tex l. 2880–2882 — mineur — A5.5 Time refinement
*Règle :* AGENTS.md style: avoid unnecessary elementary statements; §1 Avoid ambiguous references

*Passage :*
```latex
Varying $\varepsilon$ changes the initial datum.
```
*Problème :* 'The experiment therefore concerns isolated minima' does not name the table it refers to.

*Correction proposée :* Keep the first two sentences. Replace the third by: '\Cref{tab:dip} therefore concerns isolated minima; it establishes neither the filling of a vacuum interval nor finite-time vanishing from a fixed positive initial datum.'

#### 227. PDF l. 718-719 — tex l. 2897–2903 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §3 No vague wording; AGENTS.md style: one stable term; §4 Define names

*Passage :*
```latex
Thus $r=1$ gives a quadratic minimum, while $r>1$ gives a flatter minimum.
```
*Problème :* The parameter $\delta$ in \eqref{eq:isolated} is not named at its definition, but is later called 'the positive floor', 'the floor $\delta$' and 'initial floors'. 'Flatter' is also informal.

*Correction proposée :* After \eqref{eq:isolated}: 'We call $\delta$ the floor of $\rho^0$.' Replace the sentence on $r$ by: 'For $r=1$ the minimum is quadratic; for $r>1$ the derivatives of $\rho^0$ of orders $1,\ldots,2r-1$ vanish at $x=1/2$.' Use 'floor $\delta$' in all later occurrences.

#### 228. PDF l. 723-724 — tex l. 2904–2904 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §3 No vague wording; §1 Name the precise quantity

*Passage :*
```latex
The quartic case shows that a coarse time grid can miss the decrease entirely.
```
*Problème :* 'Coarse time grid' and 'the quartic case' are not tied to the table entries. The point is that, for 2r=4 and delta=1e-6, the dip time on T_3 (3.05e-10) is smaller than the first positive times of T_1 and T_2.

*Correction proposée :* For $2r=4$ and $\delta=10^{-6}$, the dip time on $\mathcal T_3$ is $3.05\cdot10^{-10}$, below the first positive times $10^{-8}$ and $10^{-9}$ of $\mathcal T_1$ and $\mathcal T_2$; on these two grids $d_1=d_2=1$, so they miss the decrease (\cref{tab:isolatedsurvey}).

#### 229. PDF l. 726-727 — tex l. 2942–2942 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §3 Exact terms; formulas instead of verbal mathematics

*Passage :*
```latex
The two terms in the numerator of \eqref{eq:isolated} are comparable at distances of order $\delta^{1/(2r)}$ from $x=1/2$.
```
*Problème :* (28) has no numerator; the two terms form a sum multiplied by Z^{-1}. 'Comparable' is vague.

*Correction proposée :* The two terms $\delta$ and $\sin^{2r}(\pi(x-1/2))$ in \eqref{eq:isolated} are equal when $|\sin(\pi(x-1/2))|=\delta^{1/(2r)}$, that is, for $|x-1/2|\approx\delta^{1/(2r)}/\pi$ when $\delta$ is small.

#### 230. PDF l. 729 — tex l. 2943–2957 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §4 Define before use; §5 Proofs in appendices; §3 Concise

*Passage :*
```latex
Write $a_0=\min_x\rho^0(x)>0$.
```
*Problème :* In \eqref{eq:inner} the amplitude is written $\min_x\rho^0(x)$ and the abbreviation $a_0$ is introduced only afterwards; the same quantity is written twice.

*Correction proposée :* Write $a_0=\min_x\rho^0(x)>0$ before \eqref{eq:inner} and use $U(T,Y)=\rho(\ell_\delta^4T,1/2+\ell_\delta Y)/a_0$ in \eqref{eq:inner}.

#### 231. PDF l. 738-739 — tex l. 2968–2969 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §8 Claims supported by results in the paper; §4 Define terms

*Passage :*
```latex
We compare $U$ on fixed intervals of $T$ and $Y$ to test for a local limit.
```
*Problème :* The study reports only the dip times (Table 27) and c_r(R), the minimum of U over 0<=T<=0.003 and all nodes (Table 28). It never compares U on fixed intervals of Y. 'Local limit' is not defined.

*Correction proposée :* We test two consequences of a limit of $U$ as $R\to\infty$ at fixed $r$: the rescaled dip time $T_{\rm dip}$ stays bounded above and away from zero (\cref{tab:dipscaling}), and $c_r(R)$ has a positive limit (\cref{tab:inner}).

#### 232. PDF l. Table 27 header (after line 742) — tex l. 2982–2982 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* AGENTS.md style: one stable term for each object; §3 Exact terms

*Passage :*
```latex
Zero order $2r$ & Measured exponent & Predicted $2/r$\\
```
*Problème :* For delta>0 the minimum is not a zero; the text says so at line 2898 ('Only when delta=0 does this minimum become a zero'). The same quantity is headed '2r' in Table 26 and 'Order 2r' in Tables 28-30.

*Correction proposée :* Header: 'Order $2r$ & Measured exponent & Predicted $2/r$'; use 'Order $2r$' also in the header of \cref{tab:isolatedsurvey}.

#### 233. PDF l. 744-745 — tex l. 2993–2993 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §1 Write the relation behind a comparison; §8 No claim stronger than the evidence

*Passage :*
```latex
The measured dip times support the predicted scale (\cref{tab:dipscaling}); convergence of the rescaled solutions is not established.
```
*Problème :* 'Support' does not state the agreement or the size of the sample: each exponent is a least-squares slope through three values of delta, and it differs from 2/r by at most 0.03 (0.28 against 0.25 for 2r=16, a 12% relative difference).

*Correction proposée :* Each measured exponent, fitted to three values of $\delta$, differs from $2/r$ by at most 0.03 (\cref{tab:dipscaling}); convergence of the rescaled solutions is not established.

#### 234. PDF l. 746-748 — tex l. 2995–2997 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §6 Say why a step is taken

*Passage :*
```latex
For each finite $R$, let $c_r(R)$ be the minimum of the recorded values of $U$ on $0\le T\le0.003$.
```
*Problème :* The text does not say why $c_r(R)$ is taken on $0\le T\le0.003$.

*Correction proposée :* Add: 'For $2r\in\{4,8,16\}$ the rescaled dip times $t_{\rm dip}/\delta^{2/r}$ of \cref{tab:isolatedsurvey} lie between $1.1\cdot10^{-4}$ and $3.3\cdot10^{-4}$, so the interval $0\le T\le0.003$ contains the dip.'

#### 235. PDF l. Table 28 caption (after line 752) — tex l. 3017–3017 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §3 No vague wording

*Passage :*
```latex
The displayed precision distinguishes computed values and does not certify a limiting constant.
```
*Problème :* 'Distinguishes computed values' is unclear.

*Correction proposée :* Values are rounded to four decimals; they are computed values, not error bounds or limiting constants.

#### 236. PDF l. Table 29 caption (line 2557 of pdf text, after 752) — tex l. 3030–3030 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §4 Different objects, different names; AGENTS.md style: one stable term

*Passage :*
```latex
\caption{Time sensitivity of the rescaled relative minimum at $R=8$. The baseline uses 328 steps with first positive time $10^{-6}$;
```
*Problème :* 'Baseline' names at least four different objects: the data (26), the 48-step time grid (Tables 19-25), the 328-step rescaled grid (Tables 28-29, column 'Baseline time grid') and the 'baseline settings' of Table 28. The reader can confuse the 328-step grid with the 48-step grid.

*Correction proposée :* Write '328-step grid (first positive time $T=10^{-6}$)' and '843-step grid (first positive time $T=10^{-7}$)' in the caption of \cref{tab:innertime} and in its column headers; use the same terms in the caption of \cref{tab:inner}.

#### 237. PDF l. 752-753 — tex l. 3034–3034 — mineur — A5.6 Order and scale of the initial minimum
*Règle :* §3 No hedges without a number; §1 Write the relation behind a comparison (aussi : §3 hedge without a number; §1 write the relation)

*Passage :*
```latex
For order 8, the change under time refinement in \cref{tab:innertime} is comparable to the change from $R=8$ to $R=16$ in \cref{tab:inner}.
```
*Problème :* 'Comparable' gives neither of the two changes. Time refinement changes c from .2800 to .2737 (-0.0063); R=8 to R=16 changes it from .2800 to .2722 (-0.0078).

*Correction proposée :* For order 8, time refinement lowers $c_4(8)$ by 0.0063 (\cref{tab:innertime}), and increasing $R$ from 8 to 16 lowers it by 0.0078 (\cref{tab:inner}).

#### 238. PDF l. 764 — tex l. 3047–3047 — mineur — A5.7 Accuracy at the smallest entries
*Règle :* §6 Detailed derivations; §1 Distinguish proved results

*Passage :*
```latex
At an exact primal--dual optimum, $w(\chi^*)=\nu^*$.
```
*Problème :* The identity $w(\chi^*)=\nu^*$ is stated in the main text without the reference to its proof in \cref{app:gap}.

*Correction proposée :* At an optimal multiplier $\chi^*$ of \eqref{eq:dual}, $w(\chi^*)=\nu^*$ (proved in \cref{app:gap} from the first-order conditions).

#### 239. PDF l. 764-776 — tex l. 3048–3078 — mineur — A5.7 Accuracy at the smallest entries
*Règle :* §1 Remove a notation collision by changing a symbol (aussi : §1 Do not restate a formula; AGENTS.md style: avoid unnecessary elementary definitions)

*Passage :*
```latex
For example, suppose an optimal multiplier $\chi^*$ satisfies $\|s(\chi)-s(\chi^*)\|_\infty\le a$.
```
*Problème :* The bound $a$ on $\|s(\chi)-s(\chi^*)\|_\infty$ (here and in Appendix E.4) uses the same letter as the action density $a$ and $a_0$; the Gibbs density $w(\chi)$ uses the letter $w=m/h$ of the momentum rate.

*Correction proposée :* Use a distinct symbol for the bound, for example $\theta$: 'suppose an optimal multiplier $\chi^*$ satisfies $\|s(\chi)-s(\chi^*)\|_\infty\le\theta$. Then $e^{-2\theta}w_i(\chi)\le\nu_i^*\le e^{2\theta}w_i(\chi)$.' Rename the Gibbs density with a symbol not used elsewhere, and update \eqref{eq:gibbs}, \cref{tab:innerchecks} and \cref{app:dual-exponents}.

#### 240. PDF l. 766-767 — tex l. 3050–3050 — mineur — A5.7 Accuracy at the smallest entries
*Règle :* §1 Name the precise quantity; avoid asides; §1 Connected argument

*Passage :*
```latex
The minimum-density surveys use floating-point acceptance unless an interval check is explicitly stated.
```
*Problème :* 'The minimum-density surveys' does not name the tables concerned, and the sentence is disconnected from the Gibbs comparison before it.

*Correction proposée :* The candidates of \cref{tab:isolatedsurvey,tab:inner,tab:innertime} are accepted by the floating-point gap test (threshold $10^{-14}$); they are not interval-certified. [Check that the same holds for the refined columns of \cref{tab:dip} before adding them.]

#### 241. PDF l. Table 30 (after line 767) — tex l. 3061–3064 — mineur — A5.7 Accuracy at the smallest entries
*Règle :* §1 Write the relation (numerator and denominator); §4 Tables are self-explanatory

*Passage :*
```latex
Order 16 & 5 & -- & -- & 89\\
```
*Problème :* '89' failed gap tests in \cref{tab:innerchecks} is given without the total number of steps, and the time level of the minimum-density node is not stated.

*Correction proposée :* Write '89 of $n$ steps' with $n$ the number of steps of that run, and in the caption say 'at the node and time attaining $c_r(R)$'.

#### 242. PDF l. 768-771 — tex l. 3068–3070 — mineur — A5.7 Accuracy at the smallest entries
*Règle :* §3 No hedges without a number; §1 Avoid ambiguous references; §3 Concise (aussi : §3 hedge without a number)

*Passage :*
```latex
The rejected high-order runs have large log differences between $\nu$ and $w(\chi)$ or fail the gap test (\cref{tab:innerchecks}).
```
*Problème :* 'Large log differences' gives no number although Table 30 has them (0.03 and 0.02 against a retained maximum of 3e-4); 'the higher-order limits' does not say which limits (those of c_r(R) as R tends to infinity for 2r>=12).

*Correction proposée :* The rejected runs of orders 12 and 16 have log differences 0.03 and 0.02, that is 100 and 67 times the largest retained value $3\cdot10^{-4}$, or fail the gap test (\cref{tab:innerchecks}). The limits of $c_r(R)$ as $R\to\infty$ for $2r\ge12$ therefore remain unresolved.

#### 243. PDF l. 773-779 — tex l. 3074–3082 — mineur — A5.7 Accuracy at the smallest entries
*Règle :* §3 No vague wording; §1 Delete announcements of later work; avoid ambiguous references

*Passage :*
```latex
For smaller entries, stronger information is necessary.
```
*Problème :* Line 3082: 'These runs' does not identify the computations (those of tab:isolatedsurvey and tab:inner) and 'cannot yet validate' announces later work instead of stating what the data give. Line 3074 may be merged into the next sentence.

*Correction proposée :* For $\min_i\nu_i\le M\sqrt{2\eta}$, the relative bound below requires a bound $a$ on $\|s(\chi)-s(\chi^*)\|_\infty$. [...] The computations of \cref{tab:isolatedsurvey,tab:inner} provide no certified bound on $\|s(\chi)-s(\chi^*)\|_\infty$; the relative estimate therefore does not validate their smallest density values.

#### 244. PDF l. 778-779 — tex l. 3082–3082 — mineur — A5.7 Accuracy at the smallest entries
*Règle :* writing-rules.md §1 (delete announcements of later topics)

*Passage :*
```latex
These runs do not provide a certified bound on $\|s(\chi)-s(\chi^*)\|_\infty$, so the relative estimate cannot yet validate their smallest density values.
```
*Problème :* 'yet' implies future work that the paper does not report.

*Correction proposée :* These runs do not provide a certified bound on $\|s(\chi)-s(\chi^*)\|_\infty$, so the relative estimate does not validate their smallest density values.

### A6 Numerical conclusions

#### 245. PDF l. 783-784 — tex l. 3086–3086 — MAJEUR
*Règle :* §8 No claim stronger than the evidence; §7 Conclusions; §3 No vague wording (aussi : §8 consistency with tables; no claim stronger than the evidence)

*Passage :*
```latex
The checked proximal routines connect a computable scalar residual to proximal error, while the common-gap entropic tests compare the two solvers at the same attained objective accuracy.
```
*Problème :* The solvers were compared at the same target (eta<=1e-9), not at the same attained accuracy. In Table 18, IPM bounds go down to 3.9e-11 while DR bounds range from 7.4e-10 to 1.0e-9, a factor of up to 25. The sentence also omits the result of the test (IPM total time smaller for all three inputs). 'Connect' is vague: Proposition B.1 proves a bound. 'Checked' is an editorial label.

*Correction proposée :* Proposition B.1 bounds the proximal error by the scalar residual $|g_\omega(q)|$. In the single-step tests of \cref{tab:common-entropic}, both solvers are stopped at an interval gap bound at most $10^{-9}$; IPM attains smaller bounds in some rows and has the smaller total time for the three inputs.

#### 246. PDF l. 785-791 — tex l. 3088–3092 — MAJEUR
*Règle :* writing-rules.md §8 (claims supported by results, without exaggeration); §3 (no vague wording); §7 (aussi : §3 No vague wording; exact terms)

*Passage :*
```latex
DR is useful for geodesics because its proximal map represents exact zero entries.
```
*Problème :* 'DR is useful for geodesics because its proximal map represents exact zero entries' uses an undefined 'useful', overstates the role of the zero entries, and the paragraph gives no outcome of the beta and b studies; its last two sentences restate theory instead of a numerical result.

*Correction proposée :* The DR proximal outputs contain exact zero density entries (\cref{tab:zeros}); these counts describe the stored iterates and do not certify the zero set of the minimizer. The smallest final action gaps occur at intermediate tested values of $\beta$ (\cref{fig:betasweep}), and the best tested $\beta$ at the common gap threshold depends on the endpoint pair (\cref{tab:betatarget}). At $\beta=10^6$, $b=3$ gives the fewest iterations per factor-ten residual decrease for the three pairs among $b\in\{0.3,1,3,10\}$ (\cref{tab:drstep}).

#### 247. PDF l. 820-987 — tex l. 3116–3525 — MAJEUR
*Règle :* §9 Complete bibliography; §5 State the main contribution; §5 Connect facts to the larger argument

*Passage :*
```latex
The theorem below identifies the limiting minimum action and the cluster points of minimizing paths.
```
*Problème :* Sections B1 and B2 (l. 3116-3525) and their proofs contain no \cite and do not say which arguments are standard (dual representation, envelope argument, Frechet-Kolmogorov) and which results are new relative to known convergence results for time discretizations of dynamic transport and for minimizing-movement schemes for DLSS.

*Correction proposée :* Open Sections B1 and B2 with a short paragraph stating which known results the theorems extend and what is new, and give a source for each standard tool used in Appendices J and K (verify each reference in its source before citing; reuse \cite{JKO98,AGS,MRSSdlss} where they apply).

#### 248. PDF l. 780-784 — tex l. 3084–3086 — mineur
*Règle :* writing-rules.md §7 (conclusions state what is shown); §8 (no claim stronger than the evidence); §5 Headings (aussi : §3 No verbs that give intentions to objects; no vague wording; §1 Name the precise quantity)

*Passage :*
```latex
The explicit uniform-path spectrum identifies a grid-dependent source of slow DR convergence, and the independent dual bounds validate attained optimization accuracy on fixed grids.
```
*Problème :* The first paragraph of 'Numerical conclusions' says what was done ('connect', 'compare') and gives no outcome; 'validate attained optimization accuracy on fixed grids' is broader than the interval checks, since several reported gaps are floating-point estimates (\cref{sec:geocompare}, minimum-density surveys).

*Correction proposée :* For the uniform geodesic, the DR convergence factor \eqref{eq:rate} tends to one when the angle between the constraint space and the flat directions tends to zero. Interval primal--dual bounds certify the optimization accuracy of the IPM geodesics (\cref{tab:ipmvalidation}) and of the entropic steps of \cref{tab:baseline-validation,tab:common-entropic,tab:flowcontrast}; the other reported gaps are floating-point estimates. In the common-gap entropic comparison at $\tau=10^{-6}$, IPM has the smaller total time than DR for the three tested inputs (\cref{tab:common-entropic}).

#### 249. PDF l. 786 — tex l. 3089–3089 — mineur
*Règle :* §3 hedge without a number; §7 conclusion of a numerical study

*Passage :*
```latex
The smallest final action gaps in the parameter sweep occur at intermediate tested values of $\beta$ (\cref{fig:betasweep}).
```
*Problème :* 'intermediate tested values' does not name them.

*Correction proposée :* The smallest final action gaps in the parameter sweep occur at $\beta=10^6$ or $3\cdot10^6$ (\cref{fig:betasweep}).

#### 250. PDF l. 788-790 — tex l. 3091–3091 — mineur
*Règle :* §3 Formulas instead of verbal mathematics; no hedges without a number

*Passage :*
```latex
For the uniform geodesic at $b=1$, \eqref{eq:rate} shows that a small angle between the constraint space and the flat directions of the action gives a convergence factor close to one.
```
*Problème :* The sentence restates (11) in words and replaces the formula by 'close to one'.

*Correction proposée :* For the uniform geodesic at $b=1$, \eqref{eq:rate} gives $\rho(T)=\max\{1/2,\cos^2\theta_{\min}\}$, so $\rho(T)\to1$ as $\theta_{\min}\to0$.

#### 251. PDF l. 794 — tex l. 3095–3095 — mineur
*Règle :* §1 numerator and denominator of a comparison

*Passage :*
```latex
time refinement changes the peaked path more than changing the solver on the same grid (\cref{tab:pathchecks}).
```
*Problème :* 'more than' gives no values.

*Correction proposée :* doubling the number of time cells from $N=64$ to $128$ changes the peaked path by $\Delta_{64}=8.1\cdot10^{-2}$, whereas changing the solver on the same grid changes it by $\Delta_{\rm path}=1.3\cdot10^{-7}$ (\cref{tab:pathchecks}).

#### 252. PDF l. 796-801 — tex l. 3098–3100 — mineur
*Règle :* §3 No verbs that give intentions to objects; §1 Distinguish proved results and sufficient conditions; §4 Define terms

*Passage :*
```latex
The sign-separation criterion in \cref{lem:vacuumcriterion} shows how momentum regularity forces the node densities to vanish.
```
*Problème :* 'Shows how momentum regularity forces the node densities to vanish' personifies and presents Lemma vacuumcriterion as a result about the computed paths, whereas it is a sufficient condition whose hypotheses are unverified; 'the exploratory profile study' is an undefined label.

*Correction proposée :* Under spatial refinement, the recorded zero entries and the narrowing diffusivity transitions, with $|\kappa|\ge0.045$ on both sides (\cref{tab:diffusivityobservation}), are consistent with a zero of the limiting density near $x=0.55$; they do not prove it. \Cref{lem:vacuumcriterion} gives a sufficient condition: if $a_M,b_M\to x_0$, $\kappa_M(a_M)\ge c_\kappa$, $\kappa_M(b_M)\le-c_\kappa$ and $|w_M(a_M)-w_M(b_M)|\le A_wd_{\T}(a_M,b_M)^{\alpha_w}$, then $q_M(a_M)+q_M(b_M)\to0$. Whether the computed paths satisfy these hypotheses under space--time refinement, and whether the densities converge, is open.

#### 253. PDF l. 796-801 (phrase 'vacuum interpretation' spans a line break; paragraph begins at 796) — tex l. 3098–3100 — mineur
*Règle :* writing-rules.md §4 (define terms; no invented names); §3 (no vague wording); §1 (distinguish observations and open questions)

*Passage :*
```latex
The recorded zero entries and narrowing diffusivity transitions support the vacuum interpretation.
```
*Problème :* 'the vacuum interpretation' and 'the exploratory profile study' (l. 3100) are undefined labels. The reader must reconstruct which hypothesis is supported and which study is meant.

*Correction proposée :* The zero entries of the DR proximal outputs (\cref{tab:zeros}) and the transitions of \cref{tab:diffusivityobservation} are consistent with the hypothesis that the limiting geodesic density vanishes where the diffusivity changes sign. \Cref{lem:vacuumcriterion} gives sufficient conditions for this vanishing. Verifying these conditions, and the convergence of the density profiles under joint space--time refinement, remains open.

#### 254. PDF l. 802-804 — tex l. 3102–3103 — mineur
*Règle :* writing-rules.md §7 (each numerical study ends with its conclusion); §8 (consistency between sections) (aussi : §3 vague wording)

*Passage :*
```latex
The validated IPM steps control optimization error for the supplied old densities in the moderate-grid study, including the tested high contrasts (\cref{tab:baseline-validation,tab:flowcontrast}).
```
*Problème :* The Part A conclusions do not mention the nonnegative-diffusivity study (\cref{sec:nonnegative-diffusivity}) and reduce the entropic cost comparison to the factorization limit, omitting that IPM is faster for each baseline exponent.

*Correction proposée :* Add: 'Imposing nonnegative diffusivity increases the minimum grid action by the ratios recorded in \cref{tab:positive-cost}. For the four baseline entropic trajectories at $M=128$, IPM takes less time than DR under the stated stopping rules (\cref{tab:timing}).'

#### 255. PDF l. 802-804 — tex l. 3102–3103 — mineur
*Règle :* §8 Distinguish observations from inferences; §3 No vague wording; §7 Conclusions

*Passage :*
```latex
The spatial-size test in \cref{tab:flowgridsize} identifies dense factorization as a cost limitation of this implementation.
```
*Problème :* Table 22 records only total solver time per M; 'identifies dense factorization as the cost limitation' is an inference, and 'control optimization error' and 'moderate-grid study' are vague.

*Correction proposée :* Every retained IPM step at $M=128$, including the tested contrasts, is accepted by the interval gap test (\cref{tab:baseline-validation,tab:flowcontrast}). In the trajectory timings of \cref{tab:timing}, the DR time is 1.8 to 2.2 times the IPM time. In \cref{tab:flowgridsize}, the IPM solve time of the first step grows from 0.033 s at $M=128$ to 374 s at $M=2048$, a factor $1.1\cdot10^4$ for a 16-fold increase of $M$; the test does not isolate the cost of the dense factorization, which is the presumed cause.

#### 256. PDF l. 805-808 — tex l. 3105–3107 — mineur
*Règle :* §3 No verbs that give intentions to objects; §1 Name the precise quantity; avoid ambiguous references

*Passage :*
```latex
Time refinement detects a larger decrease than the baseline grid.
```
*Problème :* 'Detects' personifies; 'tested higher-order minima' does not give the order (2r>=4); 'its conditional exponent' has an ambiguous referent; 'consistent' gives no number.

*Correction proposée :* On the finest time grid the relative minimum $d$ is below 1 for the four baseline data and for \eqref{eq:isolated} with $2r\ge4$; it equals 1 for $2r=2$ (\cref{tab:isolatedsurvey}). Refining the time grid never increases $d$ in \cref{tab:dip,tab:isolatedsurvey}. The measured dip-time exponents differ by at most 0.03 from $2/r$, the exponent derived from \eqref{eq:inner} under the assumption that $T_{\rm dip}$ stays bounded above and away from zero (\cref{tab:dipscaling}).

#### 257. PDF l. 811-818 — tex l. 3111–3114 — mineur
*Règle :* writing-rules.md §1 (delete editorial history); §5 (side material as remarks); §9 (data source) (aussi : §1 Delete editorial history and asides; §5 Standalone paper)

*Passage :*
```latex
It is the directory \nolinkurl{paper/dr-ipm-evidence/revision-20261026/} of the repository \nolinkurl{signed-diffusive-optimal-transport}, which also holds the code, the saved runs and the notebooks; no public repository identifier has been assigned.
```
*Problème :* The paragraph narrates revisions: a dated 'revision' directory, 'historical evidence', 'the new geodesic, spectral, and common-gap experiments'. It sits inside the conclusions of Part A. It also gives a repository name without a location, so the reader cannot find the code.

*Correction proposée :* Move it to an unnumbered 'Code and data availability' section after the final conclusions. Describe the content without revision history: 'The repository contains the solvers, the saved runs, the scripts that generate the tables and figures, and the two notebooks of \cref{app:notebooks}.' Give the repository location or state that it is available from the authors.

### B1 Convergence of geodesics

#### 258. PDF l. 846-847 — tex l. 3188–3191 — MAJEUR — B1.1 Continuous action and midpoint discretization
*Règle :* §3 Exact terms (call an object a distance only if it is one); §9 Complete bibliography

*Passage :*
```latex
For $\Lc=\partial_{xx}$, the signed diffusive transport distance is normalized by
```
*Problème :* D is defined by D^2=2G_L and called a distance without a proof or a reference that it is a metric on P(T); the only source MRSS concerns the real line.

*Correction proposée :* Write: 'For $\Lc=\partial_{xx}$, set $\mathsf D(\mu^0,\mu^1)^2=2\mathsf G_{\Lc}(\mu^0,\mu^1)$.' Then either cite, after checking it in its source, a theorem that D is a distance on $\Pp(\T)$, or add a proof of finiteness, symmetry, triangle inequality and separation, or else do not call D a distance.

#### 259. PDF l. 877-881 — tex l. 3270–3280 — MAJEUR — B1.2 Assumptions on the operator
*Règle :* §3 Formulas instead of verbal mathematics; §4 Define every object

*Passage :*
```latex
Define \(\mathcal J_{\mathrm g}:\mathcal X\to[0,+\infty]\) by minimizing the continuum
```
*Problème :* J_g and J_{g,N} are the functionals in the Γ-convergence statement of Theorem B1.2, yet they are defined only in words. 'admissible nodes' is undefined, since 'admissible' is defined for pairs only. 'the corresponding conditions' is also undefined, and the subscript g is not explained.

*Correction proposée :* For \(\mu\in\mathcal X\), set \(\mathcal J_{\mathrm g}(\mu)=\inf\{\int_0^1\Ac(\mu_t,m_t)\,\dd t:(\mu,m)\text{ admissible}\}\) if \(\mu_0=\mu^0\) and \(\mu_1=\mu^1\), and \(\mathcal J_{\mathrm g}(\mu)=+\infty\) otherwise. Set \(\mathcal J_{\mathrm g,N}(\mu)=\inf\{\sum_{j=0}^{N-1}h^{-1}\Ac(\bar\mu^j,m^j):m^j\in\M(\T),\ \Lc m^j=\mu_{t_{j+1}}-\mu_{t_j}\}\), with \(\bar\mu^j=(\mu_{t_j}+\mu_{t_{j+1}})/2\), if \(\mu_0=\mu^0\), \(\mu_1=\mu^1\) and \(t\mapsto\mu_t\) is affine on every \([t_j,t_{j+1}]\), and \(+\infty\) otherwise. The index g refers to the geodesic problem.

#### 260. PDF l. 889-891 — tex l. 3298–3311 — MAJEUR — B1.3 Convergence of actions and minimizing paths
*Règle :* §6 State existence and feasibility explicitly; §8 Claims supported by results

*Passage :*
```latex
Consequently Theorem~\ref{geo:thm:time-discrete-convergence} applies to the
```
*Problème :* The proposition states only that (G3) holds, yet it concludes that Theorem B1.2 applies for arbitrary endpoints. The theorem also requires (G1), (G2) and G_L(μ^0,μ^1)<∞. These facts are proved in Appendix J (lines 7081-7083) but are missing from the statement, so the conclusion does not follow from the statement as written.

*Correction proposée :* For \(\Lc=\partial_{xx}\), the symbol \(\mathfrak p(k)=-4\pi^2k^2\) satisfies \ref{geo:hyp:real} and \ref{geo:hyp:order} with \(r=2\). Hypothesis \ref{geo:hyp:regularizing-semigroup} holds with \(C_*=1\), \(\alpha_*=1/2\), \(\Theta_*=2\). Moreover \(\mathsf G_{\Lc}(\mu^0,\mu^1)<\infty\) for all \(\mu^0,\mu^1\in\Pp(\T)\). Consequently \cref{geo:thm:time-discrete-convergence} applies to the diffusive action for arbitrary probability endpoints.

#### 261. PDF l. 822-825 — tex l. 3118–3120 — mineur
*Règle :* §1 Avoid ambiguous references; §3 No vague wording; §1 Organise as question, assumptions

*Passage :*
```latex
Its convergence must account for singular endpoint measures and possible zero densities along the path.
```
*Problème :* 'Its convergence' does not say what converges (minimum value and minimizing paths) nor the limit N to infinity.

*Correction proposée :* We study the limit $N\to\infty$ of the minimum value and of the minimizing paths of the midpoint action at fixed endpoints. The endpoint measures may be singular and the paths may have zero densities, so the argument does not assume positive densities.

#### 262. PDF l. 836-837 — tex l. 3148–3154 — mineur — B1.1 Continuous action and midpoint discretization
*Règle :* §4 Define every object before using it

*Passage :*
```latex
\int_0^1\!\!\int_\T \Lc^*\varphi\,\dd m_t\,\dd t=0.
```
*Problème :* 𝓛^* is used without definition here and in App. J (ll. 6735-6741, 7056-7058).

*Correction proposée :* After the definition of Lc (l. 3138) add: 'Let $\Lc^*$ denote the adjoint multiplier, with symbol $\mathfrak p(-k)$, so that $\int\varphi\,\dd(\Lc m)=\int\Lc^*\varphi\,\dd m$.'

#### 263. PDF l. 838-843 — tex l. 3156–3176 — mineur — B1.1 Continuous action and midpoint discretization
*Règle :* §1 Base style: every sentence supports the nearby argument; §5 Structure: proofs in appendices, remove what has no use

*Passage :*
```latex
Here $B_t=\{x:(t,x)\in B\}$. Thus \(R\) is a positive measure whose time marginal is Lebesgue measure,
```
*Problème :* The space-time measures R and W (34) and the functional \mathfrak A (35) are not used in the main text; they appear only in Appendix J (Lemma geo:lem:space-time-action and the proof of Theorem B1.2). They are an aside in the definition section.

*Correction proposée :* Move (34), (35) and the two sentences after (34) to Appendix J, just before Lemma \ref{geo:lem:space-time-action}. There, write: 'Here $B_t=\{x:(t,x)\in B\}$. The time marginal of $R$ is Lebesgue measure. $\mathsf W$ is a signed measure with no prescribed time marginal.'

#### 264. PDF l. 848-849, 855 — tex l. 3192–3193 — mineur — B1.1 Continuous action and midpoint discretization
*Règle :* §1 Base style: delete announcements of later topics; do not repeat

*Passage :*
```latex
The field $m_t$ is a momentum per unit time. The discrete momentum below is integrated over a time cell.
```
*Problème :* The second sentence announces the next paragraph, and line 3212 repeats it: 'Here m^j is the momentum integrated over the j-th time cell.'

*Correction proposée :* Delete 'The discrete momentum below is integrated over a time cell.' At line 3212, write: 'Here \(m^j\) is the momentum integrated over \([t_j,t_{j+1}]\), whereas \(m_t\) in \eqref{geo:eq:continuum-value} is a momentum per unit time.'

#### 265. PDF l. 855-858 — tex l. 3212–3217 — mineur — B1.1 Continuous action and midpoint discretization
*Règle :* §1 Base style: name the precise quantity; AGENTS.md style: avoid ambiguous references

*Passage :*
```latex
in the midpoint evaluation of the density in the action; the value differs also because the infimum runs over such paths only.
```
*Problème :* 'the continuum one' and 'such paths' do not name the functional or the class of paths. The relation between the j-th term of (38) and the continuum action is stated in words, not as a formula.

*Correction proposée :* For the affine interpolation of the nodes with momentum \(m^j/h\) on \([t_j,t_{j+1}]\), the continuum action of the \(j\)-th cell is \(h^{-2}\int_{t_j}^{t_{j+1}}\Ac(\mu_t,m^j)\,\dd t\). The \(j\)-th term of \eqref{geo:eq:time-discrete-value} is \(h^{-1}\Ac(\bar\mu_h^j,m^j)\): it evaluates the density at the midpoint \(t_j+h/2\) of the cell. In addition, \(\mathsf G_{\Lc,N}\) is an infimum over paths that are affine on each cell with momentum constant on each cell, whereas \(\mathsf G_{\Lc}\) is an infimum over all admissible pairs.

#### 266. PDF l. 862-863, 873-877 — tex l. 3224–3229 — mineur — B1.2 Assumptions on the operator
*Règle :* AGENTS.md style: explain where each nontrivial assumption comes from and what it permits; §5 Motivate the construction

*Passage :*
```latex
There are \(C>0\) and an integer \(r\ge1\) such that
```
*Problème :* The main text does not say what (G2) permits or why the metric d_{-(r+2)} uses the order r+2. The bound ||L^*φ||_∞ ≤ C_L ||φ||_{C^{r+2}}, which links the two, appears only in Appendix J (geo:eq:Lstar-bound).

*Correction proposée :* After the definition of $d_{\mathcal X}$, add: 'By \ref{geo:hyp:order}, \(\|\Lc^*\varphi\|_\infty\le C_{\Lc}\|\varphi\|_{C^{r+2}}\) for \(\varphi\in C^{r+2}(\T)\). Hence every admissible pair satisfies \(d_{-(r+2)}(\mu_t,\mu_s)\le C_{\Lc}\int_s^t|m_q|(\T)\,\dd q\). This equicontinuity gives the equicoercivity in \cref{geo:thm:time-discrete-convergence}.'

#### 267. PDF l. 871-873 — tex l. 3248–3255 — mineur — B1.2 Assumptions on the operator
*Règle :* §3 No vague wording; AGENTS.md style: explain what each assumption permits

*Passage :*
```latex
The smoothing and Markov properties alone regularize the interior of a
```
*Problème :* 'The smoothing and Markov properties alone regularize the interior of a curve' names no operation and no estimate. The role of the comparison (G3) and of Theta_* is stated only in Appendix J (Lemma geo:lem:semigroup-connectors).

*Correction proposée :* For \(s>0\) and \(\mu\in\Pp(\T)\), \(P_s\mu=\pi_s*\mu\ge\min_\T\pi_s>0\). The proof uses this lower bound to smooth a path at interior times. Near an endpoint \(\lambda\in\Pp(\T)\), which may be singular, the recovery path follows \(t\mapsto P_t\lambda\). By \eqref{geo:eq:kernel-comparison}, the discrete action of \(K\) cells of this path, with \(Kh\le1\), is at most \(\Theta_*Kh\) (\cref{geo:lem:semigroup-connectors}).

#### 268. PDF l. 873-877 — tex l. 3256–3269 — mineur — B1.2 Assumptions on the operator
*Règle :* §3 No vague wording; §6 Detailed derivations, no skipped steps; §4 different objects, different symbols

*Passage :*
```latex
convergence.  A convenient compatible metric is
```
*Problème :* The text states that d_X is a compatible metric for uniform weak convergence but justifies only one direction (the unit ball of C^{r+2} is relatively compact in C), omits the converse, and calls it 'convenient'. The dummy symbols alpha and eta in d_{-(r+2)} denote measures, whereas alpha_* is an exponent and eta is a curve in d_X.

*Correction proposée :* The topology of uniform weak convergence on \(\mathcal X\) is induced by \(d_{\mathcal X}(\mu,\eta)=\sup_t d_{-(r+2)}(\mu_t,\eta_t)\), with \(d_{-(r+2)}(\lambda,\lambda')=\sup_{\|\varphi\|_{C^{r+2}}\le1}\int\varphi\,\dd(\lambda-\lambda')\). The unit ball of \(C^{r+2}(\T)\) is relatively compact in \(C(\T)\) (Arzel\`a--Ascoli), so weak convergence in \(\Pp(\T)\) implies convergence in \(d_{-(r+2)}\). Conversely, convergence in \(d_{-(r+2)}\) implies weak convergence, because \(C^{r+2}(\T)\) is dense in \(C(\T)\) and all the measures have mass one.

#### 269. PDF l. 892-895 — tex l. 3312–3315 — mineur — B1.3 Convergence of actions and minimizing paths
*Règle :* §1 Base style: connected argument; §4 Define every object

*Passage :*
```latex
No positive density lower bound is imposed in this geodesic theorem.
```
*Problème :* Four short sentences follow each other without logical links; 'It' and 'These conclusions' refer loosely to the theorem, and the statement that no pointwise convergence follows is not tied to a reason.

*Correction proposée :* \Cref{geo:thm:time-discrete-convergence} assumes no positive lower bound on the densities of \(\mu_t\). Its conclusions are the convergence \eqref{geo:eq:value-convergence} of the minimum values and the uniform weak convergence in \(t\) of subsequences of asymptotically minimizing discrete paths. It gives no rate. Weak convergence of \(\mu_t\) implies neither convergence of the minimum over \(x\) of the density of \(\mu_t\) nor convergence of the signed diffusivity \(\dd m_t/\dd\mu_t\), the continuous counterpart of \eqref{eq:kappa}.

#### 270. PDF l. 896-898 — tex l. 3317–3320 — mineur — B1.3 Convergence of actions and minimizing paths
*Règle :* §1 Base style: name the precise result; distinguish proved results and open questions

*Passage :*
```latex
The theorem above leaves space continuous. Its application to a joint limit $h,\Delta x\to0$ requires spatial compactness and consistency estimates for that grid scheme.
```
*Problème :* 'The theorem above' is an ambiguous reference. The sentence does not say whether the required estimates are proved, so the open question is not marked as open.

*Correction proposée :* \Cref{geo:thm:time-discrete-convergence} keeps space continuous. Its extension to the joint limit \((h,\Delta x)\to(0,0)\) of the grid problem \eqref{eq:geodesic} requires compactness and consistency estimates for the grid scheme. These estimates are not proved here.

### B2 Convergence of the modified JKO scheme

#### 271. PDF l. 934-938 — tex l. 3400–3408 — MAJEUR — B2.2 Energy, time step and positivity assumption
*Règle :* §3 Formulas instead of verbal mathematics; §1 do not restate a formula

*Passage :*
```latex
for every sufficiently small $\tau$.  The constant is independent of $k$ and
```
*Problème :* In (P) the quantifier 'for every sufficiently small tau' follows the display, so the reader cannot tell whether the threshold depends on T. The next sentence restates the quantifiers in words, and 'We do not claim here' does not say precisely what is not proved.

*Correction proposée :* Write (P) as: for every \(T>0\) there are \(c_T>0\) and \(\tau_T>0\) such that \(\rho_k^\tau\ge c_T\) a.e. on \(\Torus\) for all \(\tau\in(0,\tau_T]\) and all \(k\) with \(k\tau\le T\). Delete 'The constant is independent of $k$ and $\tau$, but may depend on $T$.' Then write: 'For \(k=0\), (P) requires \(\rho_0\ge c_T\). Whether the minimizers in \eqref{jko:eq:scheme} satisfy (P) is not proved here.'

#### 272. PDF l. 934-938 — tex l. 3400–3408 — MAJEUR — B2.2 Energy, time step and positivity assumption
*Règle :* §6 State existence and feasibility explicitly; §8 Keep proved, conditional and empirical statements distinct

*Passage :*
```latex
We assume the following local-in-time positivity floor:
```
*Problème :* Theorem B2.1 is stated under the floor (P), and the text does not say whether (P) is known for any initial datum and energy, nor that the theorem is therefore conditional. Lines 3407-3408 only say that (P) is not claimed to follow from the scheme.

*Correction proposée :* After line 3408, add a sentence that states the status explicitly: either name one case where (P) is proved, with its proof or reference (for example a constant datum, after checking that the scheme then returns the constant), or write: 'We know no nonconstant initial datum for which (P) is proved; Theorem B2.1 is therefore a conditional statement.'

#### 273. PDF l. 956-957 — tex l. 3461–3463 — MAJEUR — B2.3 Limit equation and convergence
*Règle :* AGENTS.md style: avoid ambiguous references; §1 do not restate

*Passage :*
```latex
properties.  If \eqref{jko:eq:limit-pde} has at most one solution in this class,
```
*Problème :* 'in this class' does not say which solutions are compared in the uniqueness hypothesis, and the preceding sentence repeats the first sentence of the theorem.

*Correction proposée :* Delete the sentence 'Every vanishing sequence of time steps has a subsequence with these properties.' Write: 'If \eqref{jko:eq:limit-pde} has at most one weak solution, in the sense of \eqref{jko:eq:weak-formulation}, that satisfies \eqref{jko:eq:limit-regularity} and \eqref{jko:eq:limit-energy-inequality}, then \(\bar\rho_\tau\to\rho\) as \(\tau\downarrow0\) in the senses \eqref{jko:eq:strong-main} and \eqref{jko:eq:weak-uniform-main}.'

#### 274. PDF l. 964-967 — tex l. 3481–3484 — MAJEUR — B2.3 Limit equation and convergence
*Règle :* §4 Define every object before using it; AGENTS.md style: name the precise quantity, equation, bound or hypothesis (aussi : §4 Define every object; §3 no unexplained jargon; §1 do not repeat)

*Passage :*
```latex
The proof in \cref{app:merged-jko} first obtains an action estimate and a quadratic Euler-equation defect that vanishes with $\tau$.
```
*Problème :* Sec. B2.3 uses 'quadratic Euler-equation defect' (l. 3481), 'the potential' (ll. 3482, 3517) and 'the Euler equation' (l. 3483) without definition; Remark B2.5 (ll. 3516-3519) and item 3 of the conclusions (l. 3872) repeat 'the potential' and 'the quadratic defect'. The objects are φ_{k+1}^τ=Φ_{k+1}^τ/τ (l. 7316), the system jko:eq:euler-system and r_τ (l. 7382), all introduced only in App. K. In the main text the only potentials are the chemical potential ξ (51) and the potential V of ℰ_c, so 'an unweighted H² bound for the potential' reads as a bound on ξ or V.

*Correction proposée :* Before l. 3481 define $\varphi_{k+1}^\tau$ as the mean-zero solution of $\DivDiv(\rho_{k+1}^\tau\nabla^2\varphi_{k+1}^\tau)=(\rho_{k+1}^\tau-\rho_k^\tau)/\tau$ and the defect $r_\tau=\frac\tau2|\nabla^2\varphi_\tau|^2$. Then write 'an $L^2(0,T;H^2)$ bound for $\varphi_\tau$', 'the defect $r_\tau$' and 'the Euler-Lagrange system (jko:eq:euler-system)' at ll. 3481-3483, 3516-3519 and 3872. Check the exact form of the bound against Theorem B and App. K before inserting.

#### 275. PDF l. 900-903 — tex l. 3323–3326 — mineur
*Règle :* §3 No metaphorical wording; §1 connected argument

*Passage :*
```latex
The entropic step in Part~A freezes the action weight at the new density.
```
*Problème :* 'freezes' is a metaphor. 'retain a general energy to identify the limiting equation' does not state the logical relation. 'the equation is DLSS' does not name the equation.

*Correction proposée :* In the entropic step \eqref{eq:step}, the action is weighted by the new density $\nu$. This section analyzes the continuous-space counterpart \eqref{jko:eq:scheme} of \eqref{eq:step} for the general energy \eqref{jko:eq:energy}. \Cref{jko:cor:dlss} specializes the limit equation to the entropy used in the computations, which gives the DLSS equation \eqref{eq:dlss}. Convergence is proved under the lower bound \eqref{jko:eq:floor}, which is uniform in the time step.

#### 276. PDF l. 909 — tex l. 3334–3334 — mineur — B2.1 Arrival-weighted action
*Règle :* §4 Define every object before using it; §4 Different objects, different symbols (aussi : §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols)

*Passage :*
```latex
The norm $|\mathsf m|$ and the product $\mathsf m:N$ are the Frobenius norm and product.
```
*Problème :* In l. 3334 the product m:N uses an undefined matrix N, and N is the number of geodesic time cells in Table 1 and the paper. The same letter names a smooth matrix field at l. 7232.

*Correction proposée :* Write: 'The norm $|\mathsf m|$ and the product $\mathsf m:\mathsf n=\sum_{i,j}\mathsf m_{ij}\mathsf n_{ij}$ of two matrices are the Frobenius norm and product.' Write the matrix field of l. 7232 as $\mathsf n$.

#### 277. PDF l. 910-912 — tex l. 3337–3346 — mineur — B2.1 Arrival-weighted action
*Règle :* §4 Different objects, different symbols / one symbol per object

*Passage :*
```latex
$\mathsf m$, define the quadratic perspective action
```
*Problème :* (42) defines \Ac a second time, now on T^d with a matrix-valued momentum, after (32). The text does not state how the two definitions are related.

*Correction proposée :* After (42), add: 'For \(d=1\), \eqref{jko:eq:perspective-action} coincides with \eqref{geo:eq:action-density}, with \(v=\dd\mathsf m/\dd\sigma\).'

#### 278. PDF l. 913-922 — tex l. 3347–3357 — mineur — B2.1 Arrival-weighted action
*Règle :* §4 Standard names only (no invented names); §1 Base style (stable terms) (aussi : AGENTS.md style: one stable term for each object; §4 Standard names)

*Passage :*
```latex
For probability measures $\mu,\sigma\in\Pcal(\Torus)$, introduce the
arrival-frozen cost
```
*Problème :* The same entropic JKO-type step and its ingredients carry several names across the paper ('modified JKO scheme', 'arrival-weighted entropic scheme', 'arrival-weighted scheme', 'entropic chain'; 'arrival-frozen cost' vs 'frozen cost'; 'new density', 'minimizing successor', 'accepted density', 'arrival density'); 'arrival-frozen cost' is introduced without justification of the name.

*Correction proposée :* Fix one name for the scheme (for instance 'arrival-weighted JKO scheme'), one for the cost D_fr^2 of (jko:eq:frozen-cost) with the sentence 'its action weight is the arrival measure sigma', and one for the minimizer ('successor density'); then replace the variants throughout (including heading K.1 and Tables 2 and 17).

#### 279. PDF l. 924-926 — tex l. 3374–3377 — mineur — B2.2 Energy, time step and positivity assumption
*Règle :* §3 No vague wording; §6 Say why a step is taken

*Passage :*
```latex
After addition of an irrelevant affine function, if necessary,
```
*Problème :* 'irrelevant' does not say why adding an affine function is harmless.

*Correction proposée :* (E2) There are \(a,b\in\R\) such that \(f+a+b\,r\) maps \([0,+\infty)\) into \([0,+\infty]\), is lower semicontinuous, strictly convex, superlinear, belongs to \(C^2((0,+\infty))\), and has second derivative \(f''(r)>0\) for \(r>0\). Since \(\int\rho\,\dd x=1\), replacing \(f\) by \(f+a+b\,r\) adds the constant \(a+b\) to \(\Ec\) on \(\Pcal(\Torus)\) and does not change the minimizers in \eqref{jko:eq:scheme}. We assume this replacement is made, and (E3) refers to the new \(f\).

#### 280. PDF l. 927-928 — tex l. 3378–3382 — mineur — B2.2 Energy, time step and positivity assumption
*Règle :* AGENTS.md style: explain where each nontrivial assumption comes from and what it permits

*Passage :*
```latex
\item[\textup{(E3)}] For every $c>0$, there are $q_c>1$ and $C_c<+\infty$ such that
```
*Problème :* The text does not say what the growth condition (45) is used for. Its role (integrability of f'(ρ) and differentiation of the step objective; L^{q} bound for f'(ρ̄_τ) and Vitali) appears only in Appendix K.

*Correction proposée :* After (45), add: 'With \eqref{jko:eq:floor}, \eqref{jko:eq:fprime-growth} makes \(f'(\rho_{k+1}^\tau)\) integrable and allows differentiation under the integral in the optimality conditions of each step (\cref{jko:prop:euler-system}). It also bounds \(f'(\bar\rho_\tau)\) in \(L^{q_{c_T}}\), which identifies \(f'(\rho)\) in the limit.'

#### 281. PDF l. 932-933 — tex l. 3390–3399 — mineur — B2.2 Energy, time step and positivity assumption
*Règle :* §6 State existence and feasibility explicitly

*Passage :*
```latex
$\Ec(\rho_0)<+\infty$, choose recursively
```
*Problème :* 'choose recursively ρ_{k+1} ∈ argmin' assumes that the argmin is nonempty at every step. The main text neither states nor cites the existence result (Proposition jko:prop:existence in Appendix K).

*Correction proposée :* Add after (47): 'The minimum in \eqref{jko:eq:scheme} is attained whenever \(\Ec(\rho_k^\tau)<+\infty\) (\cref{jko:prop:existence}). The competitor \(\rho=\rho_k^\tau\) has cost \(\mathsf D_{\fr}^2(\rho_k^\tau,\rho_k^\tau)=0\), hence \(\Ec(\rho_{k+1}^\tau)\le\Ec(\rho_k^\tau)\) and the recursion is defined for every \(k\).'

#### 282. PDF l. 946-948 — tex l. 3429–3434 — mineur — B2.3 Limit equation and convergence
*Règle :* §3 No vague wording

*Passage :*
```latex
where only the spatial Hessian matters and additive functions of time are
```
*Problème :* 'only the spatial Hessian matters and additive functions of time are irrelevant' is informal and does not say which statements are insensitive to which change of xi.

*Correction proposée :* Statements \eqref{jko:eq:limit-regularity}--\eqref{jko:eq:limit-energy-inequality} involve \(\xi\) only through \(\nabla^2\xi\). Adding to \(\xi\) a function of \(t\) alone, which is what a change of \(f\) by an affine function in (E2) produces, does not change them.

#### 283. PDF l. 969-972 — tex l. 3486–3496 — mineur — B2.3 Limit equation and convergence
*Règle :* §4 Different objects, different symbols; AGENTS.md style: use one stable term for each object (aussi : §3 Exact terms (distance only if it is one; no hedge); §4 Different objects, different symbols)

*Passage :*
```latex
The dynamic diffusive transport distance associated with the tensor model is
```
*Problème :* 𝖣 is already defined in (37) as the one-dimensional 'signed diffusive transport distance' for L=∂_xx with endpoints μ^0, μ^1. Here 𝖣 is redefined for the d-dimensional tensor model, under another name ('dynamic diffusive transport distance'), with endpoints μ_0, μ_1, while subscripts denote curve times μ_t elsewhere.

*Correction proposée :* Write $\mathsf D_d$ for the tensor-model distance, call it 'the signed diffusive transport distance of the tensor model', and use the endpoint notation of Sec. A (mu^0, mu^1) or state that mu_0, mu_1 are endpoints.

#### 284. PDF l. 972-976 — tex l. 3497–3502 — mineur — B2.3 Limit equation and convergence
*Règle :* §1 Name the precise result (avoid 'the same result'); §3 No vague wording

*Passage :*
```latex
action at the arrival slice and uses a single time cell.  The theorem establishes convergence of this arrival-weighted scheme directly.  To
```
*Problème :* 'would contain', 'arrival slice', 'The theorem', 'the same result' and 'endpoints at the JKO scale' are vague; the missing comparison estimate is not stated as a relation.

*Correction proposée :* Replacing \(\mathsf D_{\fr}^2\) by \(\mathsf D_d^2\) in \eqref{jko:eq:scheme} gives the metric JKO scheme. The cost \(\mathsf D_{\fr}^2\) of \eqref{jko:eq:frozen-cost} differs from \(\mathsf D_d^2\) in two ways: the action is weighted by the arrival measure \(\sigma\), and a single time cell is used. \Cref{jko:thm:main} is proved for \eqref{jko:eq:scheme} only. Transferring \eqref{jko:eq:strong-main}--\eqref{jko:eq:limit-energy-inequality} to the metric JKO scheme requires a bound on \(|\mathsf D_d^2-\mathsf D_{\fr}^2|(\rho_k^\tau,\rho_{k+1}^\tau)\), summable over \(k\tau\le T\) and vanishing with \(\tau\). No such bound is proved here.

#### 285. PDF l. 977-982 — tex l. 3505–3513 — mineur — B2.3 Limit equation and convergence
*Règle :* §3 No unexplained jargon, no hedge without a number; §9 references (aussi : §3 No unexplained jargon; §4 Define every object before using it)

*Passage :*
```latex
Onsager operator is $\Delta(\rho\Delta\xi)$, which is generally different in
```
*Problème :* 'generally different' is a hedge without the condition under which the two operators differ; 'the usual tensor form of DLSS' carries no citation or equation reference.

*Correction proposée :* In dimension \(d>1\), the constraint \(\DivDiv\mathsf m=\sigma-\mu\) leads to the operator \(\DivDiv(\rho\nabla^2\xi)\) in \eqref{jko:eq:limit-pde}, which is the tensor form of the DLSS equation \cite{DLSS91,MRSSdlss}. A scalar momentum \(m\) with the constraint \(\Delta m=\sigma-\mu\) leads instead to \(\Delta(\rho\Delta\xi)\). The two operators coincide for \(d=1\) and differ in general for \(d\ge2\) and nonconstant \(\rho\). The one-dimensional formulas therefore extend to \(d>1\) only for a chosen model.

#### 286. PDF l. 983-986 (also 903, 934, 965, 968) — tex l. 3515–3520 — mineur — B2.3 Limit equation and convergence
*Règle :* AGENTS.md style: one stable term for each object; §3 no metaphorical wording

*Passage :*
```latex
The floor is used at several points: to turn the weighted action estimate
```
*Problème :* The numbered hypothesis (P) is designated by five different expressions (lines 3326, 3400, 3482, 3484, 3515-3520), instead of one term plus the equation number.

*Correction proposée :* Keep the term 'positivity floor (P)' defined at line 3400 and, at lines 3326, 3482 and 3484, write 'the positivity floor \eqref{jko:eq:floor}'. Retitle the remark 'Role of the positivity floor (P)'.

#### 287. PDF l. 986-987 — tex l. 3521–3523 — mineur — B2.3 Limit equation and convergence
*Règle :* §1 Distinguish proved results and open questions; §3 no vague wording

*Passage :*
```latex
\eqref{jko:eq:floor}, particularly across vacuum, requires a different weak
```
*Problème :* 'across vacuum', 'a different weak formulation' and 'additional estimates' are vague, and the sentence does not say that convergence without (P) is not proved here.

*Correction proposée :* Convergence without \eqref{jko:eq:floor}, in particular when the limit density vanishes on a set of positive measure, is not proved here. The proof of \cref{jko:thm:main} uses \eqref{jko:eq:floor} at the four points listed above, and for the entropy \eqref{jko:eq:boltzmann} the chemical potential \(\xi\) contains \(\log\rho\), which is not defined where \(\rho=0\).

#### 288. PDF l. 991-993 — tex l. 3527–3529 — mineur — B2.3 Limit equation and convergence
*Règle :* §3 Do not give intentions to objects

*Passage :*
```latex
For geodesics, $h=1/N$ divides a path between two fixed endpoints on $[0,1]$.
```
*Problème :* A step length 'divides a path', and τ 'advances an initial density': these sentences make the step sizes the agents.

*Correction proposée :* For geodesics, the path interval \([0,1]\) between the two fixed endpoints is divided into $N$ cells of length \(h=1/N\). For the modified JKO scheme, $n$ steps of length \(\tau=T/n\) lead from the initial density to the final time $T$.

### C1 Geodesic time convergence

#### 289. PDF l. 1002-1005 — tex l. 3539–3545 — MAJEUR — C1.1 Endpoints, time meshes and action bounds
*Règle :* §1 Base style (stable terms); AGENTS.md style: use one stable term for each object (aussi : writing-rules.md §4 (different objects, different symbols; one name per object); AGENTS.md style: one stable term for each object; §4 Define every object; two names for one object; AGENTS.md style: one stable term)

*Passage :*
```latex
For each $M$, let $G_{M,N}$ be the exact minimum of the grid geodesic action with $N$ time cells.
```
*Problème :* G_{M,N} is the minimum value E_{M,N} of (2), already used in Part A (ll. 357, 961, 1025-1027, 1339, 1929-1931, Table 14). Part C also renames the interval bounds D_lo, V_up of Sec. A4.5 as D_N, V_N, and the relative interval gap η_IPM^up=(V_up-D_lo)/D_lo as g_N=(V_N-D_N)/D_N in (57). The reader can take G_{M,N} for a different problem, in particular for the time-discrete value 𝖦_{L,N} of (38), which has the same letter.

*Correction proposée :* Write E_{M,N} in (57), (59) and ll. 3539-3591: 'For each $M$, $E_{M,N}$ is the minimum value of (2) with $N$ time cells.' Use the same names for the interval bounds and their relative gap as in Sec. A4.5.

#### 290. PDF l. 1015-1029 — tex l. 3638–3666 — MAJEUR — C1.2 Action and density-path refinement
*Règle :* §7 Each numerical study ends with its conclusion; §1 distinguish proved results and numerical observations

*Passage :*
```latex
\begin{remark}[Scope of the geodesic experiment]
```
*Problème :* The geodesic study ends with a remark that lists what is not established. It does not conclude what the study shows, or how the observed orders relate to Theorem B1.2, which gives no rate.

*Correction proposée :* Before the remark, add: 'At \(M=127\), the action changes \(a_N\) have observed orders \(2.00\le r_A\le2.05\) for \(N\ge128\), and the interval bounds show that these changes exceed the optimization error. The selected paths change by \(\Delta_N\) with observed orders between 0.97 and 2.65. \Cref{geo:thm:time-discrete-convergence} gives no rate, so these orders are numerical observations only.'

#### 291. PDF l. 1016-1018 — tex l. 3639–3640 — MAJEUR — C1.2 Action and density-path refinement
*Règle :* §8 Claims supported by results in the paper

*Passage :*
```latex
Every interval in \eqref{eq:geo-time-action-change} lies strictly above zero in the recorded comparisons.
```
*Problème :* No table or figure gives D_{2N}-V_N or the sign of V_{2N}-V_N (a_N is an absolute value), so the claim that every interval in \eqref{eq:geo-time-action-change} is positive, and hence that the minimum action increases under refinement, cannot be checked; 'resolved by the interval bounds' and 'not explained by optimization uncertainty' are vague.

*Correction proposée :* Add \(D_{2N}-V_N\) as a column of \cref{tab:geo-time-convergence}. Then write: 'In every recorded comparison, \(D_{2N}-V_N>0\), hence \(E_{M,2N}>E_{M,N}\): the minimum action increases under each refinement, and this ordering holds for the exact minima whatever the optimization error within the interval bounds.'

#### 292. PDF l. 996-999 — tex l. 3532–3534 — mineur
*Règle :* §1 Name the precise quantity; AGENTS.md style: ambiguous references

*Passage :*
```latex
The minimum action and the density path are measured separately because an action gap does not bound the distance between geodesics.
```
*Problème :* 'The geodesic theorem' is cited by section only, and 'action gap' is ambiguous because g_N in \eqref{eq:geo-time-bracket} is also called a gap.

*Correction proposée :* \Cref{geo:thm:time-discrete-convergence} gives convergence of the minimum actions and subsequential weak convergence of the minimizing paths as \(h\to0\), with space continuous. Here the time mesh is refined at each prescribed spatial resolution. Minimum actions and density paths are compared separately, because a small difference between two minimum actions does not bound the distance between the corresponding minimizing paths.

#### 293. PDF l. 2988 (Table 31, row Endpoint pairs) — tex l. 3553–3553 — mineur — C1.1 Endpoints, time meshes and action bounds
*Règle :* AGENTS.md style: avoid ambiguous references ('the same ...')

*Passage :*
```latex
Endpoint pairs & Peaked and diffuse Gaussian pairs from \cref{sec:geodata}, with the same positive offset and grid normalization.\\
```
*Problème :* 'the same positive offset and grid normalization' does not say what they are the same as, or what the offset is.

*Correction proposée :* Endpoint densities \((f+10^{-2})/\avg{f+10^{-2}}\) with the peaked and diffuse profiles $f$ of \cref{sec:geodata}.

#### 294. PDF l. 3023, 3028, 3040, 2996 — tex l. 3557–3576 — mineur — C1.1 Endpoints, time meshes and action bounds
*Règle :* §3 No vague wording; §5 Algorithms in pseudocode with explicit operations; AGENTS.md style: describe the operation explicitly

*Passage :*
```latex
Solve from a fresh conic state at tolerance $10^{-12}$.
```
*Problème :* Step 2 ('fresh conic state') and step 4 ('Interpret the selected rows with exact unit-mean normalization') do not state the operation performed; R_512 in step 8 is defined only in words.

*Correction proposée :* Step 2: 'Solve at tolerance \(10^{-12}\) without warm start.' Step 4: 'Replace each selected row \(a^j\) by \(a^j/\avg{a^j}\) in exact arithmetic and evaluate \eqref{eq:geo-time-bracket} by \cref{app:geointerval}.' Step 8: 'Record \(R_{512}=\max_{0\le j\le512}\|\bar\nu_{512}^j-\bar\nu_{512,\rm rep}^j\|_{1,M}\), where \(\bar\nu_{512,\rm rep}\) is the selected path of the repeat at tolerance \(10^{-13}\).' Table 31: 'choose the finite candidate with the least action computed with the momentum \eqref{eq:geovalue}'.

#### 295. PDF l. not found (Table 31, near line 1005) — tex l. 3558–3558 — mineur — C1.1 Endpoints, time meshes and action bounds
*Règle :* AGENTS.md style: use one stable term for each object

*Passage :*
```latex
exact unit-mean normalization of the saved density rows
```
*Problème :* The normalization ⟨ν,1⟩_M=1 is 'unit mass' in Part A (ll. 366, 993, 1335, Table 14) and 'unit quadrature mass' (Table 26), but 'unit-mean' in Part C and App. I (Table 31, Algorithm C1.1, l. 6200), 'grid mean one' (Table 34) and 'grid mean' (Algorithm C1.1).

*Correction proposée :* Write 'unit mass $\avg{\nu}=1$' in Table 31, Algorithm C1.1, Table 34 and l. 6200.

#### 296. PDF l. 3030-3033 (Algorithm C1.1 step 5) — tex l. 3573–3573 — mineur — C1.1 Endpoints, time meshes and action bounds
*Règle :* §7 Precise test descriptions; §5 fallbacks that affect the reported results

*Passage :*
```latex
\textbf{If} interval acceptance fails, repeat once with tolerance $10^{-13}$
```
*Problème :* Neither the text nor Tables 32-33 state whether any of the 28 geodesic solves (24 primary and 4 tighter repeats) was accepted through the fallback of step 5.

*Correction proposée :* Add to the caption of \cref{tab:geo-time-validation} the number of the 28 solves that used the fallback of step 5, read from the saved attempt records (state 'No solve used the fallback of step 5.' only if that count is zero).

#### 297. PDF l. Table 33 caption (no lineno); pdf text line 3102 — tex l. 3634–3634 — mineur — C1.2 Action and density-path refinement
*Règle :* §7 check results that look wrong and explain them; §8 consistency

*Passage :*
```latex
$R_{512}$ is the maximum common-time grid $L^1$ difference between the selected paths at conic tolerances $10^{-12}$ and $10^{-13}$, with $N=512$.
```
*Problème :* The entry R_512=0 (peaked, M=63) is unexplained; a reader may suspect a missing repeat. The records (merged-evidence/geodesic-results/peaked_M63_N512*.json) show that both solves stop after 22 iterations with identical action bounds.

*Correction proposée :* Add to the caption: 'For the peaked pair at $M=63$, the solves at tolerances $10^{-12}$ and $10^{-13}$ both stop after 22 iterations, so the selected paths coincide and $R_{512}=0$.'

#### 298. PDF l. 1015-1016 — tex l. 3638–3638 — mineur — C1.2 Action and density-path refinement
*Règle :* §3 Do not hedge without a number

*Passage :*
```latex
For both endpoint pairs, the action differences decrease approximately quadratically on the finer time meshes in \cref{tab:geo-time-convergence,fig:geo-time-convergence}.
```
*Problème :* 'approximately quadratically' and 'on the finer time meshes' give neither the observed orders nor the meshes.

*Correction proposée :* For \(N\ge128\), \(2.00\le r_A\le2.05\) for both pairs in \cref{tab:geo-time-convergence}, consistent with \(a_N=O(h^2)\) on these meshes (\cref{fig:geo-time-convergence}).

#### 299. PDF l. 1019-1021 — tex l. 3642–3643 — mineur — C1.2 Action and density-path refinement
*Règle :* §1 Write the relation behind a comparison; §3 no hedge without a number (aussi : §3 vague wording; §1 write the relation)

*Passage :*
```latex
The common-time density differences also decrease for both pairs, but their empirical orders are less regular than the action orders.
```
*Problème :* 'less regular' and 'larger differences' are comparisons with no range or ratio. 'At the same M' covers M=63, which Table 32 does not report.

*Correction proposée :* In \cref{tab:geo-time-convergence}, \(r_\nu\) ranges from 0.97 to 2.65, whereas \(r_A\) ranges from 1.82 to 2.42. At \(M=127\) and each \(N\), \(\Delta_N\) of the peaked pair is 31 to 142 times \(\Delta_N\) of the diffuse pair. Either report the \(M=63\) values of \(\Delta_N\) or restrict the statement to \(M=127\).

#### 300. PDF l. 1021-1023 — tex l. 3644–3644 — mineur — C1.2 Action and density-path refinement
*Règle :* §8 Claims supported by results in the paper; §5 Connect facts to the larger argument

*Passage :*
```latex
For the peaked pair at $M=127$, the maximum in $\Delta_N$ occurs at the first or last interior time node on every tested mesh;
```
*Problème :* No table or figure shows where the maximum in Δ_N occurs, and the sentence does not say what this observation establishes.

*Correction proposée :* Add to \cref{tab:geo-time-convergence} the index \(j\) at which the maximum defining \(\Delta_N\) is attained. Then state the observation as such: 'for the peaked pair at \(M=127\), the largest differences between paths on the meshes \(N\) and \(2N\) occur at the time nodes adjacent to \(t=0\) and \(t=1\)', without causal explanation. Otherwise delete the sentence.

#### 301. PDF l. 1023-1024 — tex l. 3645–3645 — mineur — C1.2 Action and density-path refinement
*Règle :* §1 Write the relation behind a comparison; §5 Connect facts to the larger argument

*Passage :*
```latex
The path modifications and the finest-mesh tolerance-repeat differences in \cref{tab:geo-time-validation} are smaller than the corresponding final refinement differences $\Delta_{256}$.
```
*Problème :* 'smaller' gives no ratio; Delta_256 is not reported at M=63, so 'corresponding' can be checked only at M=127; the consequence for the reading of Delta_N is not stated.

*Correction proposée :* At \(M=127\), \(\max_Nc_N\le4.81\cdot10^{-15}\) and \(R_{512}\le9.59\cdot10^{-8}\) in \cref{tab:geo-time-validation}, whereas \(\Delta_{256}\ge9.97\cdot10^{-5}\) in \cref{tab:geo-time-convergence}. The post-solve modification and the effect of the solver tolerance are therefore below \(10^{-3}\Delta_{256}\), so \(\Delta_N\) records the change of the selected path between time meshes.

#### 302. PDF l. 1025-1029 — tex l. 3661–3666 — mineur — C1.2 Action and density-path refinement
*Règle :* AGENTS.md style: ambiguous references; §1 do not repeat; §4 define terms

*Passage :*
```latex
The two spatial grids give separate time-refinement series.
They do not establish a joint space--time limit, convergence of diffusivity, or pointwise convergence at vacuum.
```
*Problème :* 'They' in the third sentence has two possible referents (the grids or the series); the remark repeats the statement in the caption of Table 33; 'diffusivity' should be tied to the quantity \kappa of \eqref{eq:kappa}.

*Correction proposée :* The interval bounds in \cref{tab:geo-time-validation} certify the optimization accuracy of the action on each grid. The comparisons \(\Delta_N\) and \(R_{512}\) concern the selected paths: they do not prove uniqueness of the minimizing path of \eqref{eq:geodesic} and do not bound its distance to the selected path. The series at \(M=63\) and \(M=127\) are separate time refinements and do not establish a joint limit \((h,\Delta x)\to(0,0)\), the convergence of the signed diffusivity \(\kappa\) of \eqref{eq:kappa}, or pointwise convergence of the density where it tends to zero. Remove from the caption of \cref{tab:geo-time-validation} or from this remark the repeated statement on the distance to a minimizer.

### C2 Modified JKO time convergence

#### 303. PDF l. 3260 (Table 34 caption) — tex l. 3706–3706 — MAJEUR — C2.1 Initial data, time meshes and comparison evolution
*Règle :* §8 Claims supported by results; §1 delete editorial history

*Passage :*
```latex
The existing solver clips raw densities below $10^{-300}$ before normalization; every retained raw density was positive, so clipping did not change any retained candidate.
```
*Problème :* The inference is invalid: a positive entry below 10^{-300} is changed by the clipping, so positivity does not imply that clipping changed nothing. 'existing' is editorial history.

*Correction proposée :* The entropic solver replaces raw density entries below \(10^{-300}\) by \(10^{-300}\) before normalization. Every retained raw density entry was at least \(10^{-300}\), so this replacement did not change any retained candidate. (Check the minimum raw entry in the saved records before stating this.)

#### 304. PDF l. 1047-1051 — tex l. 3728–3736 — MAJEUR — C2.2 Trajectory differences and observed orders
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols (aussi : writing-rules.md §1 and §4 (remove a notation collision by changing a symbol; different objects, different symbols); §1 Base style (remove a notation collision by changing a symbol); §4 Different objects, different symbols)

*Passage :*
```latex
D_\tau(M)&=\max_{0\le k\le n}\|\nu_{\tau}^{k}-\nu_{\tau/2}^{2k}\|_{1,M}.
```
*Problème :* D_τ(χ) is the dual functional (16) of the entropic step, used in (17), Table 18 and Algorithm I.12. In (62) D_τ(M) is a difference between two computed trajectories, and Table 35 has a column 'D_τ'. In the same display E_T(M,τ) and E_path(M,τ) are trajectory errors, while E_{M,N} is the minimum geodesic action of (2) and ℰ the grid entropy. D also denotes D_G, D_ref, D_lo, D_N, D_{τ,a}, the difference matrix D of App. C, the DR map 𝒟 (l. 4118) and the distance 𝖣.

*Correction proposée :* Rename the three quantities of (62) as $\mathrm{err}_T(M,\tau)$, $\mathrm{err}_{\rm path}(M,\tau)$ and $\Delta_\tau(M)$. Update Table 35, its caption and ll. 3769-3793.

#### 305. PDF l. 1067-1068 — tex l. 3822–3822 — MAJEUR — C2.3 Density minima and spatial sensitivity
*Règle :* §7 Refer clearly to tables and plots and where to read in them; §1 Name the precise quantity; §8 Claims supported by results in the paper

*Passage :*
```latex
For the peaked profile, the minimum decreases further as $\tau$ is reduced and approaches the fixed-grid ODE minimum in the recorded comparisons.
```
*Problème :* The claim concerns dependence on \tau, but the cited table (tab:merged-minima) contains only n=256; the evidence is in the left panel of fig:merged-minima, which is not cited. "the minimum" may mean the minimum at a time, the minimum over time, or the ratio, and "further" has no reference point. The closeness to the ODE value is not quantified.

*Correction proposée :* "For the peaked profile at $M=128$, the ratio $\min_{k,i}\nu_i^k/\min_i\nu_i^0$ decreases as $n$ increases (\cref{fig:merged-minima}, left; verify the monotonic decrease on the saved arrays). At $n=256$ it exceeds the ODE ratio by $3.0\cdot10^{-3}$ on both grids $M=64$ and $M=128$ (\cref{tab:merged-minima})."

#### 306. PDF l. 1037-1044 — tex l. 3674–3689 — mineur — C2.1 Initial data, time meshes and comparison evolution
*Règle :* AGENTS.md style: use one stable term for each object (aussi : AGENTS.md style: one stable term for each object; §3 no unexplained jargon)

*Passage :*
```latex
For each grid, the comparison evolution is the ordinary differential equation
```
*Problème :* One equation and its numerical solution have six names: 'corresponding grid evolution' (abstract l. 219), 'comparison evolution' (heading C2.1, here), 'reference trajectory' (l. 3687), '(numerical) ODE reference' (Table 34, l. 3735), 'fixed-grid ODE solution' (Table 35 caption), 'fixed-grid ODE minimum' (l. 3822).

*Correction proposée :* Use 'fixed-grid ODE' for the equation and 'ODE reference' for its computed solution (as in Table 34) at ll. 219, 3674-3822.

#### 307. PDF l. 1034-1036 — tex l. 3675–3678 — mineur — C2.1 Initial data, time meshes and comparison evolution
*Règle :* §1 connected argument; §3 do not give intentions to objects; AGENTS.md style: name the precise quantity

*Passage :*
```latex
A smooth positive profile tests the consistency expansion in \cref{prop:step-consistency}.
```
*Problème :* 'A smooth positive profile tests the consistency expansion' and 'whether refinement changes the decrease of the minimum' do not name the quantities compared.

*Correction proposée :* For the smooth positive profile, the computed trajectories are compared with the solution of \eqref{eq:merged-ode}, whose right-hand side is the first-order term in \cref{prop:step-consistency}. For the peaked profile, the study records how the relative minimum \(d_{M,\mathcal T}\) of \eqref{eq:dip} changes under time refinement.

#### 308. PDF l. 3245 (Table 34, row Peaked initial profile) — tex l. 3698–3698 — mineur — C2.1 Initial data, time meshes and comparison evolution
*Règle :* §4 two names for one object; §1 do not restate a formula

*Passage :*
```latex
Peaked initial profile & $\nu_i^0=Z_M^{-1}\bigl(\sqrt{\varepsilon}+((1+\cos(2\pi x_i))/2)^{16}\bigr)^2$;
```
*Problème :* The row restates (eq:flowdata) with p=16 and renames its normalizing constant Z as Z_M.

*Correction proposée :* Peaked initial profile & \(\nu^0\) from \eqref{eq:flowdata} with \(p=16\) and \(\varepsilon=10^{-3}\); \(M\in\{64,128\}\); \(T=8\cdot10^{-5}\).

#### 309. PDF l. 3275 (Algorithm C2.1 step 2) — tex l. 3716–3721 — mineur — C2.1 Initial data, time meshes and comparison evolution
*Règle :* §5 Algorithms with explicit operations; §4 define every object

*Passage :*
```latex
Save both references at $257$ common times.
```
*Problème :* Step 2 saves the references at '257 common times' without stating them.

*Correction proposée :* Step 2: 'Save both references at \(t_k=kT/256\), \(0\le k\le256\), which contain the nodes of every mesh \(n\in\{16,\ldots,256\}\).'

#### 310. PDF l. 1048 — tex l. 3730–3732 — mineur — C2.2 Trajectory differences and observed orders
*Règle :* AGENTS.md style: define symbols before use, one stable notation; §4 Definitions, notation and names

*Passage :*
```latex
E_T(M,\tau)&=\|\nu^n-u_M(T)\|_{1,M},\\
```
*Problème :* The computed trajectory gets three index conventions in two displays: \nu^n and \nu^k carry neither \tau nor M, D_\tau uses \nu_\tau^k, and \eqref{eq:merged-spatial} uses \nu_{M,i}^k. The trajectory \nu^k is never defined in this section. In addition, \nu_\tau denotes the one-step minimizer from \nu^{\rm old} in prop:step-consistency and app:step-consistency.

*Correction proposée :* Before \eqref{eq:merged-errors}, insert: "For the grid with $M$ nodes and $\tau=T/n$, let $\nu_{M,\tau}^k$ be the density after $k$ entropic steps \eqref{eq:step} started from $\nu^0$; the index $M$ or $\tau$ is omitted when it is fixed." Use this notation in $E_T$, $E_{\rm path}$, the successive-mesh difference and \eqref{eq:merged-spatial}.

#### 311. PDF l. 1049-1051 — tex l. 3735–3736 — mineur — C2.2 Trajectory differences and observed orders
*Règle :* §4 Different objects, different symbols; AGENTS.md style: name the precise quantity, avoid ambiguous references

*Passage :*
```latex
Here $u_M$ denotes the numerical ODE reference, and $\|z\|_{1,M}=M^{-1}\sum_i|z_i|$ as in Part~A.
The last comparison uses only entropic trajectories and therefore does not depend on the ODE integrator.
```
*Problème :* In \eqref{eq:merged-ode}, u_M is the exact solution of the ODE. Here the same symbol is redefined as its Radau approximation. "as in Part~A" is an imprecise reference. "The last comparison" leaves the reader to identify D_\tau.

*Correction proposée :* "Here $u_M^{\rm ref}$ denotes the Radau solution of \eqref{eq:merged-ode} with the tighter tolerances of \cref{tab:merged-protocol}, and $\|z\|_{1,M}$ is the norm of \cref{sec:grid-notation}. The difference $\Delta_\tau(M)$ compares two entropic trajectories only, so it does not depend on the ODE integrator." Replace $u_M$ by $u_M^{\rm ref}$ in \eqref{eq:merged-errors}.

#### 312. PDF l. not found (Figure 19 caption, unnumbered, after line 1048 table 35) — tex l. 3764–3764 — mineur — C2.2 Trajectory differences and observed orders
*Règle :* §3 Do not hedge without a number; AGENTS.md style: captions give the relevant stopping tolerances

*Passage :*
```latex
Each colored curve holds $M$ fixed; the spatial-grid curves overlap at this scale. The gray dashed lines have slope one
```
*Problème :* The caption of Figure 19 says the spatial-grid curves 'overlap at this scale' without a number, and says 'interval gap acceptance' and 'tightening its integration tolerances' without giving the thresholds or tolerances (AGENTS.md style: captions give the stopping tolerances).

*Correction proposée :* Replace the hedge by a number computed from the saved arrays: "for each profile, $E_T$ at a given $n$ differs between the plotted values of $M$ by at most <value from the arrays>" (or drop the claim). Replace the last sentence by: "Each entropic step is accepted only if its 133-bit interval upper gap is at most $10^{-14}$. The ODE reference is the Radau solve with tolerances $(10^{-12},10^{-14})$; its difference from the $(10^{-10},10^{-12})$ solve is in \cref{tab:merged-validation}."

#### 313. PDF l. 1052-1054 — tex l. 3769–3770 — mineur — C2.2 Trajectory differences and observed orders
*Règle :* §3 Do not hedge without a number; §1 Name the precise quantity (aussi : §1 write the relation behind a comparison)

*Passage :*
```latex
The smooth-profile differences decrease at approximately first order in $\tau$ over the tested range.
For the peaked profile, the final-time orders approach one, but the maximum trajectory differences decrease more slowly.
```
*Problème :* The text states 'approximately first order' and 'decrease more slowly' without numbers; 'maximum trajectory differences' does not name E_path or \Delta_\tau, and the order of E_path is not tabulated.

*Correction proposée :* Add a column $r_{\rm path}=\log_2(E_{\rm path}(2\tau)/E_{\rm path}(\tau))$ to \cref{tab:merged-convergence}. Then write: "For the smooth profile, the observed orders of $E_T$, $E_{\rm path}$ and $\Delta_\tau$ lie between 0.92 and 1.01. For the peaked profile, $r_T$ increases from 0.92 to 0.98, whereas $r_{\rm path}$ increases from 0.51 to 0.87 (\cref{tab:merged-convergence})."

#### 314. PDF l. 1054-1056 — tex l. 3771–3772 — mineur — C2.2 Trajectory differences and observed orders
*Règle :* §3 No personifying or vague wording; AGENTS.md style: write the relation behind a comparison

*Passage :*
```latex
\Cref{fig:merged-minima} locates the largest peaked-profile discrepancies near the beginning of the evolution.
A final-time comparison alone would therefore understate the time-discretization effect on the full trajectory.
```
*Problème :* The figure is made the agent ('locates'); 'discrepancies' does not name the plotted quantity, 'near the beginning' gives no time, and 'time-discretization effect' is undefined. The comparison of E_path with E_T, on which the conclusion rests, is not written.

*Correction proposée :* "In the right panel of \cref{fig:merged-minima}, the largest difference $\|\nu^k-u_M^{\rm ref}(t_k)\|_{1,M}$ occurs at $t_k\le t_*$ for every $n$ (state $t_*$ from the saved arrays). The ratio $E_{\rm path}/E_T$ increases from 6.1 at $n=16$ to 11.3 at $n=256$ (\cref{tab:merged-convergence}), so $E_T$ alone understates the maximum difference along the trajectory."

#### 315. PDF l. not found (Table 36 caption, unnumbered, near 1057) — tex l. 3778–3787 — mineur — C2.2 Trajectory differences and observed orders
*Règle :* §4 Tables are self-explanatory; §4 one name per object

*Passage :*
```latex
Interval gaps and step density bounds concern the minimizer with the recorded input density, as in \cref{app:mass}; they are not trajectory error bounds.
```
*Problème :* The caption calls the column 'Maximum step $L^1$ bound' 'step density bounds'; it does not define the interval gap or the bound, and 'fallback events' and 'additional variant checks' are not defined.

*Correction proposée :* Caption: "Maximum interval gap: the largest $\eta=\sup(V-D_{\tau,a})$ over all steps, where $V$ is the interval upper bound of the objective and $D_{\tau,a}$ the dual lower bound \eqref{eq:dualmass}. Maximum step $L^1$ bound: the largest $\sqrt{2a\eta}+|\avg{\widehat\nu}-a|$, which bounds $\|\widehat\nu-\nu^*\|_{1}$ for the recorded input (\cref{app:mass}). A fallback event is a step for which the first variant of \cref{alg:jko-robust} was rejected; an additional variant check is <define from the algorithm: the repeated attempt of the next variant>." Use the same term 'step $L^1$ bound' in the caption and in the text.

#### 316. PDF l. Table 36 caption (no lineno); text at merged-pdf.txt lines 3395-3396 — tex l. 3787–3787 — mineur — C2.2 Trajectory differences and observed orders
*Règle :* §4 define every term; tables self-explanatory

*Passage :*
```latex
The logs record \MergedFallbackCount\ fallback events and \MergedSecondLookCount\ additional variant checks.}
```
*Problème :* 'additional variant checks' is not defined in the text, the caption or Alg. jko-robust.

*Correction proposée :* The logs record \MergedFallbackCount\ fallback events and \MergedSecondLookCount\ cases in which a candidate passed the gap test without solver status \texttt{Solved}, so that \cref{alg:jko-robust} attempted the next variant once.

#### 317. PDF l. 1057-1061 — tex l. 3792–3794 — mineur — C2.2 Trajectory differences and observed orders
*Règle :* AGENTS.md style: write the relation behind a comparison; §3 No vague wording

*Passage :*
```latex
The step bounds in \cref{tab:merged-validation} are smaller than the observed changes under time refinement.
```
*Problème :* The text does not say which quantity is compared with which: "observed changes under time refinement" may be E_T, E_path or D_\tau. The last sentence ("the step bounds are not added as though such stability were known") is awkward and leaves implicit what is not done.

*Correction proposée :* "The step $L^1$ bounds in \cref{tab:merged-validation} are at most $1.78\cdot10^{-8}$, whereas the smallest $\Delta_\tau$ in \cref{tab:merged-convergence} is $3.05\cdot10^{-5}$. The step bounds concern each optimization problem with its recorded input; $E_T$, $E_{\rm path}$ and $\Delta_\tau$ compare complete trajectories. A trajectory bound would require a stability estimate of the entropic step with respect to its input density. No such estimate is proved here, so no trajectory bound is derived."

#### 318. PDF l. 1065 — tex l. 3802–3802 — mineur — C2.3 Density minima and spatial sensitivity
*Règle :* §1 Do not restate a formula; AGENTS.md style: pronouns remain explicit

*Passage :*
```latex
This samples both solutions at the same spatial locations and the same times.
```
*Problème :* The sentence 'This samples both solutions at the same spatial locations and the same times' restates \eqref{eq:merged-spatial} and does not give the reason for the index 2i.

*Correction proposée :* Replace by: "Node $2i$ of the grid with $2M$ nodes is the point $x_i=i/M$, so $S_M$ compares the two solutions at the same points and the same times."

#### 319. PDF l. not found (Table 37 caption, near line 1066) — tex l. 3809–3818 — mineur — C2.3 Density minima and spatial sensitivity
*Règle :* AGENTS.md style: use one stable term for each object

*Passage :*
```latex
Each minimum ratio divides the smallest sampled density, including the initial time, by the initial minimum on that grid.
```
*Problème :* 'Minimum ratio' (headers 'Computed minimum ratio' and 'ODE minimum ratio', l. 3809; 'sampled minimum ratios', l. 3837) is the relative minimum d_{M,𝒯} of (27), called 'relative minimum' in Sec. A5.4 and the Technical-terms table, and 'Relative density minimum' in Table 23.

*Correction proposée :* Headers 'Relative minimum, computed' and 'Relative minimum, ODE reference'; at l. 3837 write 'the sampled relative minima'.

#### 320. PDF l. 1068-1070 — tex l. 3823–3824 — mineur — C2.3 Density minima and spatial sensitivity
*Règle :* AGENTS.md style: write the mathematical relation behind a comparison (numerator, denominator, what is held fixed) (aussi : §1 numerator, denominator and what is held fixed)

*Passage :*
```latex
The nested-grid differences in \cref{tab:merged-minima} are smaller than the temporal differences in \cref{tab:merged-convergence}.
Thus time refinement is the larger observed effect on these grids
```
*Problème :* S_M is computed at n=256 on M=32 or 64, whereas tab:merged-convergence is at M=128 and gives three quantities. D_\tau is not available at n=256. The text does not say which pair of numbers is compared or at what n. "time refinement is the larger observed effect" is a loose label.

*Correction proposée :* "For each profile, $\max_M S_M$ at $n=256$ (\cref{tab:merged-minima}) is smaller than $E_{\rm path}$ at $M=128$, $n=256$ (\cref{tab:merged-convergence}) by a factor larger than $3\cdot10^3$. On these grids, the nested-grid difference is therefore much smaller than the difference from the ODE reference; this comparison does not bound the spatial discretization error."

#### 321. PDF l. 1067-1075 — tex l. 3824–3838 — mineur — C2.3 Density minima and spatial sensitivity
*Règle :* §7 Each numerical study ends with its conclusion

*Passage :*
```latex
Thus time refinement is the larger observed effect on these grids, although this comparison does not provide a spatial error bound.
```
*Problème :* The modified JKO refinement study (sec:merged-refinement) ends with two remarks and no consolidated conclusion on what the study shows.

*Correction proposée :* Before the remarks, add: "On the tested grids and horizons, $E_T$ decreases with observed order between 0.92 and 1.01 for both profiles, in agreement with the first-order expansion of \cref{prop:step-consistency}. For the peaked profile, $E_{\rm path}$ decreases with observed order between 0.51 and 0.87. At $n=256$, the minimum-density ratio exceeds the ODE ratio by $3.0\cdot10^{-3}$, and $S_M$ is smaller than $E_{\rm path}$ by more than three orders of magnitude. These are observations on finite grids; they prove neither \eqref{jko:eq:floor} nor a space--time limit."

#### 322. PDF l. 1073-1075 — tex l. 3837–3837 — mineur — C2.3 Density minima and spatial sensitivity
*Règle :* §3 No vague wording; §1 Distinguish proved results and numerical observations

*Passage :*
```latex
The sampled minimum ratios support a refinement study of that condition, but they neither prove a uniform lower bound nor exclude vacuum for other data or longer times.
```
*Problème :* 'support a refinement study of that condition' does not say what the sampled ratios show about \eqref{jko:eq:floor}.

*Correction proposée :* "In \cref{tab:merged-minima}, the minimum ratio at $n=256$ is $0.209587$ for the peaked profile, and the ODE ratio is $0.206598$; \cref{fig:merged-minima} shows the ratio at every computed time. These values are consistent with \eqref{jko:eq:floor} on the tested grids, but they neither prove a lower bound uniform in $\tau$ and $M$ nor exclude vacuum for other data or longer times."

#### 323. PDF l. 1081 — tex l. 3844–3844 — mineur — C2.3 Density minima and spatial sensitivity
*Règle :* writing-rules.md §1 (delete editorial history and asides)

*Passage :*
```latex
The continuous-space proof sources are retained in the same directory; Part~A retains the evidence described in \cref{app:records,app:notebooks}.
```
*Problème :* 'proof sources retained in the same directory' refers to the authors' working files, not to anything the reader uses. 'retains the evidence' is revision narration.

*Correction proposée :* Delete the sentence, or replace it by: 'The records for Part~A are described in \cref{app:records,app:notebooks}.'

### Conclusions and space–time convergence

#### 324. PDF l. 1083-1086 — tex l. 3848–3851 — MAJEUR
*Règle :* writing-rules.md §8 (no claim stronger than the evidence; consistency between sections); §1 (ambiguous references) (aussi : §8 No claim stronger than the evidence; AGENTS.md style: avoid ambiguous references)

*Passage :*
```latex
Part~A provides optimization bounds for the grid problems, while Part~B identifies their continuous-space time limits: geodesics without a density floor, and modified JKO under assumption \eqref{jko:eq:floor}.
```
*Problème :* 'their' refers to the grid problems, but Part B proves limits of the time-discrete problems in continuous space ($\mathsf G_{\Lc,N}$ and scheme (49)), not of the Fourier-grid problems of Part A. L. 3853 says that this grid result is missing. 'Part A provides optimization bounds for the grid problems' overstates Part A: interval bounds exist only for Tables 9, 14, 17, 18, 20 (and 33, 36 in Part C). The minimum-density surveys (Tables 26, 28), the finer profiles (Tables 13, 23) and the DR gaps of Figs. 2-3 are floating-point estimates (l. 1030, 2935, 3050).

*Correction proposée :* Part~A bounds the optimization error of selected grid computations by interval primal--dual bounds (\cref{tab:ipmvalidation,tab:baseline-validation,tab:common-entropic,tab:flowcontrast}); the other reported gaps are floating-point estimates. Part~B proves the limits of the time discretizations with space continuous: for geodesics without a density lower bound (\cref{geo:thm:time-discrete-convergence}), and for modified JKO under assumption \eqref{jko:eq:floor} (\cref{jko:thm:main}).

#### 325. PDF l. 1086 — tex l. 3852–3852 — mineur
*Règle :* writing-rules.md §7 (each numerical study ends with its conclusion); §5 Headings (aussi : §7 Each numerical study ends with its conclusion; §3 No metaphorical wording)

*Passage :*
```latex
Part~C tests time refinement at fixed spatial resolution.
```
*Problème :* The sentence 'Part C tests time refinement at fixed spatial resolution' states no result; the observed orders are not reported in the conclusions.

*Correction proposée :* On fixed spatial grids, the action change between $N$ and $2N$ time cells decreases at observed orders between 1.8 and 2.4 (\cref{tab:geo-time-convergence}). The final-time difference of the modified JKO scheme from the fixed-grid ODE solution decreases at observed orders between 0.92 and 1.01 (\cref{tab:merged-convergence}).

#### 326. PDF l. 1096-1097 — tex l. 3862–3862 — mineur
*Règle :* §1 Short sentences must form a connected argument

*Passage :*
```latex
Consistency of the Fourier operator on smooth functions therefore needs to be combined with estimates that apply to the minimizing sequences, whose spatial regularity is not prescribed.
```
*Problème :* 'therefore' links the sentence to the remark on trigonometric interpolants although the conclusion does not follow from it; the actual reason, unknown spatial regularity of the grid minimizers, appears only at the end.

*Correction proposée :* "Consistency of the Fourier operator on smooth functions is not sufficient, because the spatial regularity of the grid minimizers is not known. It must be combined with estimates on these minimizers that hold uniformly as $M\to\infty$."

#### 327. PDF l. 1098-1101 — tex l. 3865–3866 — mineur
*Règle :* §4 Standard names only, no invented names; AGENTS.md style: avoid ambiguous references, use one stable term

*Passage :*
```latex
The time-only theorem permits zero densities and singular endpoints.
Extending it to the grid action requires weak compactness and a lower bound for limiting actions, together with discrete competitors whose actions approach the continuum minimum.
```
*Problème :* "The time-only theorem" is an invented name for \cref{geo:thm:time-discrete-convergence}. The verbal descriptions replace the standard terms that this theorem and app:merged-geodesics use: equicoercivity, liminf inequality, recovery sequence.

*Correction proposée :* "\Cref{geo:thm:time-discrete-convergence} permits zero densities and singular endpoints. Extending its $\Gamma$-convergence argument to the grid action requires equicoercivity, the $\Gamma$-liminf inequality, and a recovery sequence of grid paths whose actions converge to the continuum minimum."

#### 328. PDF l. 1102-1106 — tex l. 3868–3869 — mineur
*Règle :* §3 No vague wording, formulas instead of verbal mathematics; AGENTS.md style: name the precise constraint

*Passage :*
```latex
its spatial discretization still requires estimates on the action cost of correcting the constraint.
Near vacuum, such corrections are delicate because the action contains the ratio of squared momentum to density.
```
*Problème :* "the constraint" may be the conservation equation, nonnegativity or the endpoint constraints. "heat regularization" is a second name for the heat-semigroup recovery construction of app:merged-geodesics. "delicate" is vague, and the reason is given in words instead of with the formula of a.

*Correction proposée :* "The recovery sequence of \cref{app:merged-geodesics} uses heat-semigroup paths in continuous space. A grid version must correct these paths so that they satisfy $Lm^j=\nu^{j+1}-\nu^j$ and $\nu^j\ge0$, and it must bound the resulting change of action. Near vacuum, a momentum correction $\delta m$ changes $a(q,m)$ by $(2m\,\delta m+\delta m^2)/(2q)$, which is unbounded as $q\to0$ for fixed $\delta m$."

#### 329. PDF l. 1107-1114 — tex l. 3872–3875 — mineur
*Règle :* AGENTS.md style: name the precise quantity; §3 Exact terms

*Passage :*
```latex
to turn weighted action estimates into spatial regularity of the potential and then strong compactness of the densities.
```
*Problème :* "the potential" is not identified; it is the chemical potential \xi of \eqref{jko:eq:chemical-potential}. "identify the nonlinear flux" (line 3875) does not say which discrete quantity must converge to which limit.

*Correction proposée :* "... into spatial regularity of the chemical potential $\xi$ \eqref{jko:eq:chemical-potential} (estimate \eqref{jko:eq:limit-regularity}) and then strong compactness of the densities." And: "the grid proof must show that the discrete flux $\nu\,L\log\nu$ converges to $\rho\,\partial_{xx}\log\rho$, including the error from evaluating products and logarithms at grid nodes."

#### 330. PDF l. 1123 — tex l. 3885–3885 — mineur
*Règle :* writing-rules.md §8 (no claim stronger than the evidence) (aussi : §3 No vague wording; AGENTS.md style: name the precise quantity)

*Passage :*
```latex
Joint space--time convergence would connect the validated grid computations to continuum geodesics and entropic evolution.
```
*Problème :* 'validated grid computations' suggests that all computations are validated. Only the optimization error of selected computations is bounded by intervals, and no computation has a bound on discretization error.

*Correction proposée :* A joint space--time convergence theorem would relate the grid minimizers, whose optimization error Part~A bounds in selected cases, to continuum geodesics and entropic evolution.

### A Existence and positivity

#### 331. PDF l. 1181 — tex l. 3990–3990 — MAJEUR — A.4 Proof of fixed-grid time consistency
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols (aussi : AGENTS.md style: define symbols before use; §1 Every sentence supports the argument)

*Passage :*
```latex
Write $a=\nu^{\rm old}$ and $u=m/\tau$.
```
*Problème :* In \eqref{eq:perspective}, a is the action density a(q,m). It is used as such in A.1 (line 3902) and again in B.1 (line 4014). Here a becomes the input density vector, so the expression aL\log a can be misread. u also denotes the ODE reference density u_M in Part C, whereas here it is a momentum rate.

*Correction proposée :* Write \nu^{\rm old} throughout this proof instead of a, e.g. $u(\tau)=-\nu^{\rm old}L\log\nu^{\rm old}+O(\tau)$ and $\min_i\nu^{\rm old}_i>0$. Replace u=m/tau by a symbol distinct from u_M of Part C, e.g. $\bar m=m/\tau$.

#### 332. PDF l. 1141-1142 — tex l. 3918–3920 — mineur — A.1 Closed action and momentum bound
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
&\le\left(\dx\sum_{q_i>0}q_i\right)
```
*Problème :* The final equality =2\A(q,m) uses \dx\sum_i q_i=\avg q=1, but this step is not stated.

*Correction proposée :* After the display, add: "The last equality uses $\dx\sum_{q_i>0}q_i=\avg q=1$ for $q\in\mathcal P_M$, and $\dx\sum_{q_i>0}m_i^2/q_i=2\A(q,m)$ since $m_i=0$ where $q_i=0$."

#### 333. PDF l. 1148-1149 — tex l. 3934–3935 — mineur — A.2 Proof for discrete geodesics
*Règle :* §6 Say why a step is taken; AGENTS.md style: pronouns remain explicit

*Passage :*
```latex
All midpoint weights are positive, so this path has finite action.
It gives a finite upper bound for the infimum.
```
*Problème :* The reason the weights are positive (the endpoints lie in \mathcal P_M^+) is not stated. "It" has no explicit antecedent.

*Correction proposée :* "Since $\nu^0,\nu^N\in\mathcal P_M^+$, each $\nu^j$ is positive, hence every midpoint weight $q^j=(\nu^j+\nu^{j+1})/2$ of this path is positive. The action of this path is therefore finite and is an upper bound for $E_{M,N}$ in \eqref{eq:geodesic}."

#### 334. PDF l. 1162-1165 — tex l. 3952–3956 — mineur — A.3 Proof for an entropic step
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
Mass conservation, compactness of $\mathcal P_M$, and the momentum estimate give a convergent subsequence of any bounded minimizing sequence.
```
*Problème :* The proof of l.3955 places the densities of a minimizing sequence in P_M without justification: problem (4) has no explicit constraint nu>=0 or avg nu=1.

*Correction proposée :* Replace line 3955 with: 'Along a minimizing sequence with finite objective, finiteness of $\E(\nu_i)$ gives $\nu_i\ge0$ (with the convention for $e$ on negative arguments), and $\avg{Lm_i}=0$ gives $\avg{\nu_i}=\avg{\nu^{\rm old}}=1$, so $\nu_i\in\mathcal P_M$. The estimate $\normone m^2\le2\A(\nu,m)$ of \cref{app:existence} bounds $m_i$, and compactness of $\mathcal P_M$ gives a convergent subsequence.'

#### 335. PDF l. 1168, 1173 — tex l. 3964–3979 — mineur — A.3 Proof for an entropic step
*Règle :* §6 Detailed derivations, no skipped steps; §1 Do not restate

*Passage :*
```latex
Convexity gives $\A(\nu_\epsilon,m_\epsilon)\le(1-\epsilon)\A(\nu^*,m^*)$.
```
*Problème :* The inequality \A(\nu_\epsilon,m_\epsilon)\le(1-\epsilon)\A(\nu^*,m^*) uses \A(\nu^{\rm old},0)=0, which is not stated.

*Correction proposée :* "Convexity of $\A$ and $\A(\nu^{\rm old},0)=0$ give $\A(\nu_\epsilon,m_\epsilon)\le(1-\epsilon)\A(\nu^*,m^*)\le\A(\nu^*,m^*)$." Then replace line 3979 by "The action term therefore does not increase, and the change of the objective is at most $\E(\nu_\epsilon)-\E(\nu^*)$."

#### 336. PDF l. 1188-1191 — tex l. 4006–4008 — mineur — A.4 Proof of fixed-grid time consistency
*Règle :* AGENTS.md style: avoid ambiguous references; pronouns remain explicit

*Passage :*
```latex
Its stationary equations are sufficient for optimality by convexity.
```
*Problème :* "Its" has no clear antecedent: the branch, F, or the pair (\nu_\tau,\tau u(\tau)). "proves the expansion" does not name the expansion.

*Correction proposée :* The pair $(\nu_\tau,\tau u(\tau))$ with $\nu_\tau=\nu^{\rm old}+\tau Lu(\tau)$ satisfies the stationarity conditions, which are sufficient for optimality because \eqref{eq:step} is convex. Uniqueness in \cref{prop:positive} identifies this pair with the minimizer. Substitution of $u(\tau)$ into $\nu_\tau=\nu^{\rm old}+\tau Lu(\tau)$ gives the expansion of \cref{prop:step-consistency}.

### B Proximal maps and DR convergence

#### 337. PDF l. 1401-1404 — tex l. 4408–4410 — MAJEUR — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* AGENTS.md style: justify claims such as finite identification of zeros; §6 Detailed derivations, no skipped steps

*Passage :*
```latex
Because the limiting inequalities are strict, they continue to hold for all sufficiently close inputs.
For sufficiently close inputs, $u\mapsto\max(u,0)$ returns zero on the limiting density zero set, and \eqref{eq:prox} returns $(0,0)$ on the limiting action zero set.
```
*Problème :* Prop. B.2 states an equivalence for every l >= l_0: (nu^l)=0 exactly when nu_*=0, and (q^l)=0 exactly when q_*=0. The proof gives only the direction 'zero limit gives zero output', and only for inputs close to z_*. It never uses z^l -> z_* to produce the iteration l_0. It omits the converse (a positive limiting entry gives a positive output for large l). It also never says that this paragraph proves the identification statement. A reader may think the statement comes from the LFP theorem.

*Correction proposée :* After the sentence ending 'on the limiting action zero set', add: 'By \cref{prop:drglobal}, $z^\ell\to z_*$ and $x^\ell\to x_*$. Hence there is $\ell_0$ such that, for $\ell\ge\ell_0$, $z^\ell$ satisfies \eqref{eq:dr-strict-input}'s strict inequalities at every zero entry of $x_*$, so $(\nu^\ell)_i^j=0$ and $(q^\ell)_i^j=0$ there. After enlarging $\ell_0$, $(\nu^\ell)_i^j>0$ and $(q^\ell)_i^j>0$ at every entry where $\nu_{*,i}^j>0$ or $q_{*,i}^j>0$, because $x^\ell\to x_*$. This proves the identification statement of \cref{prop:lfp}.'

#### 338. PDF l. 1501-1503 — tex l. 4581–4583 — MAJEUR — B.7 Parameter balance for the entropic model
*Règle :* §7 Numerical results (comparisons in tables, conclusion of each study); §8 Claims supported by results; §5 Connect facts (no invented causal explanations) (aussi : §1 name the precise quantity; §3 vague wording)

*Passage :*
```latex
Its heuristic choice minimizes the tested update count for these three inputs.
The final local spectral radius does not rank all three full solve costs correctly, since it describes the final regime rather than the earlier transient.
```
*Problème :* The sentence cites Table 38 for update counts that are recorded only in Table 18 (tab:common-entropic, column Iter.). It does not say which ranking fails (row M=64, eps=1e-6: rho(T) is smaller at f=0.3 than at f=3, while 21750 > 18900 iterations). The clause 'since it describes the final regime rather than the earlier transient' is an untested causal explanation. 'The balance' and 'heuristic choice' are not the names used in the main text ('parameter rule', 'proposed omega').

*Correction proposée :* For the three inputs of \cref{tab:common-entropic}, \cref{tab:entropic-parameter-check} gives $\rho(T)$ at the final iterate for $\omega=f\sqrt{\nu_{\min}\nu_{\max}}$, $f=0.3,1,3$. In every row, $f=1$ has the smallest $\rho(T)$ and the smallest iteration count in \cref{tab:common-entropic}. For $M=64$, $\varepsilon=10^{-6}$, $\rho(T)$ is smaller at $f=0.3$ than at $f=3$, but \cref{tab:common-entropic} records more iterations at $f=0.3$ (21750) than at $f=3$ (18900). Hence the final $\rho(T)$ does not order the three factors by iteration count. Delete the causal clause, or label it as an untested interpretation.

#### 339. PDF l. 1524-1526 — tex l. 4621–4622 — MAJEUR — B.8 Numerical comparison of local contraction factors
*Règle :* §7 Each numerical study ends with its conclusion; AGENTS.md style: write the relation behind a comparison; §1 avoid 'the result'-type references

*Passage :*
```latex
The centered-difference comparison in \cref{tab:spectralchecks} checks the analytic matrix over three perturbation sizes.
The agreement supports the local diagnostic for these runs; it is not a convergence-rate bound or evidence that the final local rate predicts the whole iteration history.
```
*Problème :* The quantity in the column 'FD difference' is not defined. The text says only that the comparison 'checks the analytic matrix', and the caption calls it 'the largest spectral-factor discrepancy', an invented name. It does not say which finite-difference matrix is formed, which spectral quantity is compared, or whether the difference is absolute or relative. 'The agreement' and 'the local diagnostic' do not name the compared quantities, so the study has no precise conclusion. The gap between rho_an and the observed range is at most 6.6e-5 in three rows but 6.4e-4 in the row beta=1e6, b=0.1.

*Correction proposée :* Before the table, define the column: for each step $\delta\in\{10^{-5},10^{-7},10^{-9}\}$, state the centered-difference matrix $T^{\rm FD}_\delta$ (the Jacobian at the final iterate of the DR update map of the preceding paragraph), and state that FD difference is $\max_\delta|\rho(T^{\rm FD}_\delta)-\rho_{\rm an}|$ (adjust to the quantity actually computed by the script). Then conclude: 'In the four runs, $\rho_{\rm an}$ differs from the observed late-decay factors by less than $10^{-3}$ (largest gap $6.4\cdot10^{-4}$ at $\beta=10^6$, $b=0.1$) and from the finite-difference value by less than $10^{-7}$. These are evaluations at a final iterate; they are not a bound on the convergence rate.'

#### 340. PDF l. 1198 — tex l. 4018–4021 — mineur — B.1 Local proximal maps
*Règle :* §4 Use one stable term/symbol for each object

*Passage :*
```latex
Its minimizing pair $(q_*,\widetilde m_*)$ is
```
*Problème :* In the local proximal problem the minimization variable is v, the minimizer is called $\widetilde m_*$ and the input $\widehat m$, whereas in the entropic and nonnegative cases and in prop:prox-error the same objects are $v$, $v_*$, $\widehat v$: one object has two names.

*Correction proposée :* Use one momentum symbol in the local problem: either minimize over $(q,\widetilde m)$ with input $\widehat m$ and output $(q_*,\widetilde m_*)$ (matching \eqref{eq:prox} and \cref{sec:dr-algorithm}) and rename the intermediate variable $v$ of lines 4031-4037 accordingly, or write $v$, $\widehat v$, $v_*$ everywhere. State once that $\widehat v$ of the entropic map plays the role of $\widehat m$.

#### 341. PDF l. 1209 — tex l. 4044–4050 — mineur — B.1 Local proximal maps
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
Hence $f$ is the reduced objective on the closed half-line $q\ge0$.
```
*Problème :* The conclusion requires f(0)=\tfrac12\widehat q^2+\tfrac12\widehat m^2, which the text never states. The reader must check that b\widehat m^2/(2b)=\tfrac12\widehat m^2.

*Correction proposée :* This value equals $f(0)=\tfrac12\widehat q^2+\dfrac{b\widehat m^2}{2b}$. Hence $f$ is the reduced objective on the closed half-line $q\ge0$.

#### 342. PDF l. 1211-1213 — tex l. 4056–4060 — mineur — B.1 Local proximal maps
*Règle :* §3 Formulas instead of verbal mathematics; §1 Connected sentences

*Passage :*
```latex
The minimum is at zero exactly when $f'(0)\ge0$.
Here $f'(0)$ is the derivative from the right.
This condition is $2b\widehat q+\widehat m^2\le0$.
Otherwise, $f'$ starts negative and increases to infinity.
```
*Problème :* Four disconnected short sentences. "starts negative and increases to infinity" is verbal mathematics. The value of f'(0) that links the condition to the formula is not written.

*Correction proposée :* Since $f''>0$, $f'$ is increasing. The minimizer over $q\ge0$ is therefore $q_*=0$ exactly when the right derivative $f'(0)=-\widehat q-\widehat m^2/(2b)$ is nonnegative, that is, when $2b\widehat q+\widehat m^2\le0$. Otherwise $f'(0)<0$ and $f'(q)\to+\infty$ as $q\to\infty$, so $f'$ has a unique zero in $(0,\infty)$, which is the minimizer; the equation $f'(q_*)=0$ is the second case of \eqref{eq:prox}.

#### 343. PDF l. 1214-1223 — tex l. 4062–4082 — mineur — B.1 Local proximal maps
*Règle :* §3 Formulas instead of verbal mathematics; §6 Detailed derivations; AGENTS.md style: precise equation reference

*Passage :*
```latex
The objective decreases immediately to the right of zero, so zero cannot minimize it.
```
*Problème :* The entropic paragraph does not reference the map \eqref{eq:entropic-prox} it analyzes, and the exclusion of q=0 is stated verbally ('decreases immediately to the right of zero') instead of through g.

*Correction proposée :* Begin: "For the map \eqref{eq:entropic-prox} with input $(\widehat q,\widehat v)$, elimination of $v$ gives ..." Replace line 4081 by: "Let $q_*$ be the zero of $g$. Since $f_{\rm ent}'=g<0$ on $(0,q_*)$ and $f_{\rm ent}$ is continuous at $0$, $f_{\rm ent}(q)<f_{\rm ent}(0)$ for $0<q\le q_*$. Hence zero is not a minimizer, and the minimizer is $q_*$ with $v=q_*\widehat v/(q_*+b)$."

#### 344. PDF l. 1230 — tex l. 4092–4101 — mineur — B.2 Proximal residual and accumulated error
*Règle :* AGENTS.md style: define symbols and quantities before use; one stable term

*Passage :*
```latex
The scalar residual provides an inner stopping test separate from the DR update norm.
```
*Problème :* "The scalar residual" is used before g_\omega is defined, and "DR update norm" is not defined. g_\omega duplicates g of the previous paragraph (equal for \omega>0) without saying so.

*Correction proposée :* Place the sentence after the definition of $g_\omega$ and write: "For $\omega>0$, $g_\omega(q)$ is the function $g$ of \cref{app:localprox}; we call it the scalar residual of the candidate $q$. It gives a stopping test for each local proximal solve, independent of the DR update norm $\|z^{\ell+1}-z^\ell\|_2$."

#### 345. PDF l. 1238-1241 — tex l. 4109–4110 — mineur — B.2 Proximal residual and accumulated error
*Règle :* AGENTS.md style: state which solver quantity is used (auxiliary iterate, proximal output, affine projection); one stable term

*Passage :*
```latex
the approximate DR inputs converge to a fixed point and their proximal outputs converge to a minimizer under the assumptions of \cref{prop:drglobal}.
```
*Problème :* "approximate DR inputs" is not the term of sec:dr-algorithm, which calls z^\ell the auxiliary vector. "nodal projection" (line 4109) is a second name for the nodal-density update \widehat\nu\mapsto\max(\widehat\nu,0) of line 559.

*Correction proposée :* "... evaluate the nodal-density update $\widehat\nu\mapsto\max(\widehat\nu,0)$ and the zero branch of \eqref{eq:prox} exactly. If $\sum_\ell\varepsilon_\ell<\infty$, the auxiliary iterates $z^\ell$ converge to a DR fixed point $z_*$, and the proximal outputs $x^\ell$ converge to $x_*=\prox_{\gamma J}(z_*)$, a minimizer under the assumptions of \cref{prop:drglobal}."

#### 346. PDF l. 1257-1258 — tex l. 4138–4139 — mineur — B.2 Proximal residual and accumulated error
*Règle :* §4 Different objects, different symbols; define every object

*Passage :*
```latex
$|g_{\omega,i}|\le\varepsilon_0(\ell+1)^{-1-\alpha}/\sqrt n$, with $\alpha>0$, is one sufficient schedule in exact arithmetic.
```
*Problème :* n denotes the number of time steps in Part C, and \alpha the first subgradient component in B.3 a few lines later. \varepsilon_0 is not defined.

*Correction proposée :* "For $n_{\rm b}$ scalar blocks and constants $\varepsilon_0>0$, $\kappa>0$, the tolerance $|g_{\omega,i}|\le\varepsilon_0(\ell+1)^{-1-\kappa}/\sqrt{n_{\rm b}}$ gives $\varepsilon_\ell=\varepsilon_0(\ell+1)^{-1-\kappa}$ and $\sum_\ell\varepsilon_\ell<\infty$, a sufficient schedule in exact arithmetic."

#### 347. PDF l. 1258-1260 — tex l. 4140–4145 — mineur — B.2 Proximal residual and accumulated error
*Règle :* §1 Delete editorial history; §4 one stable term; §3 No unexplained jargon (aussi : writing-rules.md §1 (delete editorial history); §4 (standard names))

*Passage :*
```latex
The revised binary64 kernel instead checks
```
*Problème :* "revised" is editorial history. "binary64 kernel" is a third name for the checked proximal kernel of tab:checked-prox and alg:geo-prox/alg:jko-prox. "raises a failure" is programming jargon.

*Correction proposée :* "The checked proximal solves of \cref{alg:geo-prox,alg:jko-prox} accept a computed $q$ only if $|g_{\omega,i}|\le2\cdot10^{-14}(1+\max\{|\widehat q_i|,|\widehat v_i|\})$ for every scalar block; otherwise the solve stops with a failure status."

#### 348. PDF l. 1269-1270 — tex l. 4160–4160 — mineur — B.3 Subdifferential at vacuum
*Règle :* §3 Exact terms; formulas instead of verbal mathematics

*Passage :*
```latex
At every other point outside the domain of finite action, $a(q,m)=+\infty$, so the supporting inequality is automatically satisfied.
```
*Problème :* "every other point outside the domain" does not say which points remain. "supporting inequality" is a third name for the subgradient inequality.

*Correction proposée :* "At the remaining points, where $q<0$ or $q=0\ne m$, $a(q,m)=+\infty$, so the subgradient inequality holds."

#### 349. PDF l. 1271-1278 — tex l. 4165–4180 — mineur — B.4 Scaled splitting and global convergence
*Règle :* AGENTS.md style: use one stable term for each object

*Passage :*
```latex
Set $\K_\beta=Q_\beta\K$.
```
*Problème :* Sec. A2.1 (l. 507) already defines J=F∘Q_β^{-1} and 𝒮_β=Q_β𝒦. App. B.4 renames the same objects F_β and 𝒦_β, and l. 4180 leaves the identification to the reader.

*Correction proposée :* Delete F_beta and K_beta and write the identities with the objects of Sec. A2.1: $\prox_{\gamma J}=Q_\beta\prox_{\gamma F}^\beta Q_\beta^{-1}$ and $P_{\mathcal S_\beta}=Q_\beta P_\K^\beta Q_\beta^{-1}$, preceded by 'Recall $J=F\circ Q_\beta^{-1}$ and $\mathcal S_\beta=Q_\beta\K$.'

#### 350. PDF l. 1274-1278 — tex l. 4170–4180 — mineur — B.4 Scaled splitting and global convergence
*Règle :* §4 Use one stable symbol for each object; §3 No vague wording

*Passage :*
```latex
Thus the two scaled pairs $(J,\mathcal S_\beta)$ in \cref{sec:dr-algorithm} describe the original algorithms.
```
*Problème :* F_\beta=F\circ Q_\beta^{-1} and \K_\beta=Q_\beta\K are new names for J and \mathcal S_\beta, which sec:dr-algorithm defined with the same formulas. "describe the original algorithms" does not state the equivalence that is proved.

*Correction proposée :* Delete $F_\beta$ and $\K_\beta$. Write: "Recall $J=F\circ Q_\beta^{-1}$ and $\mathcal S_\beta=Q_\beta\K$. Since $\|Q_\beta U\|_2=\|U\|_\beta$, a change of variables gives $\prox_{\gamma J}=Q_\beta\prox^\beta_{\gamma F}Q_\beta^{-1}$ and $P_{\mathcal S_\beta}=Q_\beta P^\beta_\K Q_\beta^{-1}$; the same identities hold for the entropic objective and its affine set. Hence DR \eqref{eq:dr} in scaled coordinates is the image under $Q_\beta$ of DR for $(F,\K)$ in the norm $\|\cdot\|_\beta$."

#### 351. PDF l. 1289 — tex l. 4197–4197 — mineur — B.4 Scaled splitting and global convergence
*Règle :* §4 Different objects, different symbols

*Passage :*
```latex
Choose $g\in\partial J(x_*)$ with $-g\in V_\beta^\perp$, and define $z_*=x_*+\gamma g$.
```
*Problème :* In the same appendix, g is the scalar residual function g(q) of app:localprox; g_N is also the relative interval gap of Part C. Here g is a subgradient vector.

*Correction proposée :* Use $w$ for the subgradient: "Choose $w\in\partial J(x_*)$ with $-w\in V_\beta^\perp$, and define $z_*=x_*+\gamma w$", and change lines 4202 and 4209 accordingly.

#### 352. PDF l. 1298-1299 — tex l. 4218–4218 — mineur — B.4 Scaled splitting and global convergence
*Règle :* AGENTS.md style: name the precise theorem and solver quantities; avoid ambiguous references

*Passage :*
```latex
From any initial vector, the global DR theorem gives convergence to a fixed point and convergence of both outputs to its minimizing proximal image \cite{LM79,BC11}.
```
*Problème :* "the global DR theorem" names no theorem. "both outputs" does not say which iterates (x^\ell and y^\ell of \eqref{eq:dr}). "its minimizing proximal image" is a loose description of x_*=\prox_{\gamma J}(z_*).

*Correction proposée :* "Since a fixed point exists, the convergence theorem for DR of Lions and Mercier \cite{LM79}, \cite{BC11} gives, for every $z^0$, $z^\ell\to z_*$ for some fixed point $z_*$, and $x^\ell\to x_*$ and $y^\ell\to x_*$ with $x_*=\prox_{\gamma J}(z_*)$ a minimizer of $J$ over $\mathcal S_\beta$." (Add the theorem number of \cite{BC11} after verifying it in the source.)

#### 353. PDF l. 1300 — tex l. 4221–4221 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §5 Headings and navigation (headings name the subject); §9 References

*Passage :*
```latex
\subsection{Liang--Fadili--Peyr\'e: hypotheses and local rates}\label{app:lfp}
```
*Problème :* The subsection heading names the authors instead of the subject, and the source \cite{LFP17} is first cited only at line 4450, after Proposition B.2 and most of its proof; the acronym LFP used in the paragraphs is never defined.

*Correction proposée :* Use the heading '\subsection{Local linear convergence of DR}' (keep both labels). After the first sentence of the subsection add: 'This subsection applies the local convergence theory of Liang, Fadili and Peyr\'e \cite{LFP17}, abbreviated LFP, to the DR iteration \eqref{eq:dr}.'

#### 354. PDF l. 1301-1302 — tex l. 4224–4227 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* AGENTS.md style: one stable term for each object; §1 Do not restate a formula

*Passage :*
```latex
When the proximal derivative $R=D\prox_{\gamma J}(z_*)$ exists, it satisfies
```
*Problème :* R is already defined in Section A2.2 (lines 567-570, 'input derivative'), and the expansion is displayed again. R also receives four names in this range: 'proximal derivative' (4224), 'input derivative' (4376, 4410, 4542), 'the derivative of the proximal map with respect to its input' (4431) and 'block derivative' (4602).

*Correction proposée :* Replace lines 4224-4227 by: 'Let $R$ be the input derivative of $\prox_{\gamma J}$ at $z_*$ defined in \cref{sec:dr-local}, when it exists.' Use the single term 'input derivative $R$' at lines 4431 and 4602, and in the main text where 'proximal derivative' denotes this $R$.

#### 355. PDF l. 1307 — tex l. 4231–4231 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* AGENTS.md style: use the notation or a precise equation reference for an already defined formula

*Passage :*
```latex
Each action block depends on $b=\gamma\dx/(h\beta)$.
```
*Problème :* This repeats the definition \eqref{eq:b} (line 556) instead of citing it.

*Correction proposée :* Each action block depends on $b$ defined in \eqref{eq:b}.

#### 356. PDF l. 1323-1331 — tex l. 4262–4273 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §1 Do not restate; §3 Concise

*Passage :*
```latex
If $\rho(T)<1$, the local error can be bounded geometrically, with a factor $\eta$ chosen between $\rho(T)$ and one.
```
*Problème :* Lines 4262-4263 repeat the definition of rho(T) and the geometric-rate statement of Section A2.2 (line 577). Line 4270 and line 4273 state conclusions of Prop. B.2 immediately before the proposition states them again.

*Correction proposée :* Delete lines 4262-4263, 4270 and 4273. Keep the definition of $T_\infty$, the decomposition, and the two sentences 'It gives no rate for $T_\infty e^\ell$, which can change through the nonlinear remainder. Both components tend to zero by global convergence.' Start them with 'Proposition~\ref{prop:lfp} bounds only the component $(I-T_\infty)e^\ell$.'

#### 357. PDF l. 1332 — tex l. 4277–4278 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §4 Define every object; AGENTS.md style: name the precise hypothesis

*Passage :*
```latex
Fix the grid, positive data, and $\beta,\gamma>0$.
Use exact DR with the update $z^{\ell+1}=z^\ell+y^\ell-x^\ell$.
```
*Problème :* 'Positive data' and 'exact DR' are not defined. The hypotheses should be those of Prop. A2.2, stated explicitly. The update formula only repeats \eqref{eq:dr}.

*Correction proposée :* Assume the hypotheses of \cref{prop:drglobal}: $M\ge3$, $\beta,\gamma>0$, and either a geodesic with $N\ge2$ and endpoints $\nu^0,\nu^N\in\mathcal P_M^+$, or an entropic step with $\tau>0$ and $\nu^{\rm old}\in\mathcal P_M^+$. Let $(x^\ell,y^\ell,z^\ell)$ be generated by \eqref{eq:dr} with exact proximal maps and projections.

#### 358. PDF l. 1346-1349 — tex l. 4314–4319 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §1 Distinguish proved results and sufficient conditions; AGENTS.md style: name the precise quantity

*Passage :*
```latex
For a minimizing geodesic with positive densities and midpoint weights, a sufficient condition for $T_\infty=0$ is
```
*Problème :* For a positive path, R=(I+H)^{-1} gives ker(I-T)=V_beta ∩ ker H (line 4479), and H is positive semidefinite. So \eqref{eq:constrained-hessian} is equivalent to T_infty=0, not only sufficient. The proof is about 160 lines later and is not cited. 'The three unprojected error norms' is an invented phrase.

*Correction proposée :* Under the hypotheses of \cref{prop:lfp}, if all densities and midpoint weights of $x_*$ are positive, then $T_\infty=0$ if and only if \eqref{eq:constrained-hessian} holds, because $\ker(I-T)=V_\beta\cap\ker\mathcal H$ (paragraph 'Directions unchanged by the linearized DR map') and $\mathcal H=\gamma\nabla^2J(x_*)$ is positive semidefinite. Under \eqref{eq:constrained-hessian}, \cref{prop:lfp} gives $\|z^\ell-z_*\|_2$, $\|x^\ell-x_*\|_2$ and $\|y^\ell-x_*\|_2\le C_\eta\eta^\ell$.

#### 359. PDF l. 1350 — tex l. 4320–4321 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §1 Distinguish proved results, numerical observations and open questions

*Passage :*
```latex
Positive densities alone do not establish \eqref{eq:constrained-hessian}.
```
*Problème :* 'Positive densities alone do not establish (67)' can be read as 'known not to imply' or 'no proof available'. It does not point to \cref{app:geocontrast}, which states that (67) is equivalent to mu_s>0 for a positive path.

*Correction proposée :* We do not know whether positivity of all densities and midpoint weights implies \eqref{eq:constrained-hessian}. For such paths, \cref{app:geocontrast} shows that \eqref{eq:constrained-hessian} is equivalent to $\mu_s>0$. Keep the next sentence on the entropic step.

#### 360. PDF l. 1353-1356 — tex l. 4323–4326 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* AGENTS.md style: name the precise quantity/hypothesis; §4 stable terms; §8 Consistency

*Passage :*
```latex
First, the assumptions \eqref{eq:dr-strict-input} have not been verified for the saved geodesic runs with zeros; a zero output alone does not imply them.
```
*Problème :* 'The saved geodesic runs with zeros' does not name the runs; 'the theorem' (line 4326) is a second name for Proposition B.2; the exact-proximal restriction is attributed only to the geodesic code although \cref{alg:jko-prox} is also a finite bracketed Newton solve.

*Correction proposée :* Two hypotheses of \cref{prop:lfp} are not verified for the computations. First, \eqref{eq:dr-strict-input} has not been checked for the geodesic runs (name the runs or tables here) whose proximal outputs contain zero entries; a zero output does not imply it. Second, \cref{prop:lfp} assumes exact proximal maps and fixed parameters, whereas \cref{alg:geo-prox,alg:jko-prox} solve the scalar proximal equations with a finite number of Newton iterations up to a residual tolerance; \cref{prop:lfp} does not bound the effect of these errors.

#### 361. PDF l. 1357-1359 — tex l. 4329–4483 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §1 Organise as question, assumptions, derivation, conclusion; §5 Side material as remarks; AGENTS.md style: avoid a succession of vague run-in headings (aussi : AGENTS.md style: name the precise equation; §1 Every sentence supports the argument)

*Passage :*
```latex
\paragraph{Optimality at the limit.}
```
*Problème :* Nothing marks the paragraphs from 'Optimality at the limit' to 'Directions unchanged' as the proof of Prop. B.2, and the reader cannot find where each claim is proved. Lines 4358-4384 (kappa identity, action-block estimate, Remark B.3) are not used in that proof. The claim at line 4257 that T is the derivative of the DR map is proved at line 4344 without a cross-reference.

*Correction proposée :* Insert 'Proof of \cref{prop:lfp}.' before line 4329 with one sentence listing the steps (optimality at the limit, linearization, zero entries, entropic step, application of \cite{LFP17}, fixed directions) and end with 'This proves \cref{prop:lfp}.' Place the kappa identity, the action-block estimate and Remark B.3 outside this proof, after it. At line 4257 add a pointer such as 'proved in the paragraph on the linearization of the DR update'.

#### 362. PDF l. 1366-1368 — tex l. 4350–4351 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §3 No vague wording / hedges without a number; §1 Do not restate a formula

*Passage :*
```latex
Thus a feasible perturbation receives a small DR correction whenever its proximal correction is small, as described in \cref{sec:dr-local}.
```
*Problème :* The sentence restates the identity ||Tw-w||=||Rw-w|| in vague words: 'small' has no bound, 'receives' gives agency to a vector, and 'DR correction' and 'proximal correction' are not defined.

*Correction proposée :* Hence $\|(T-I)w\|_2=\|(R-I)w\|_2$ for every $w\in V_\beta$: a feasible perturbation is changed by the DR update exactly as much as by the proximal derivative, and $Tw=w$ if and only if $Rw=w$.

#### 363. PDF l. 1368-1369 — tex l. 4352–4352 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §5 Connect facts to the larger argument; §1 avoid ambiguous references

*Passage :*
```latex
Returning to the original coordinates gives the matrix $Q_\beta^{-1}TQ_\beta$, with $T$ defined in \eqref{eq:T}; this change of coordinates preserves its eigenvalues.
```
*Problème :* Nothing in the argument uses physical coordinates, so the sentence has no stated role. 'Its eigenvalues' does not say whose eigenvalues.

*Correction proposée :* Delete the sentence, or state its use: 'In the physical variables $(\nu,m,q)$ the linearized iteration has matrix $Q_\beta^{-1}TQ_\beta$, which has the same eigenvalues as $T$; hence $\rho(T)$ does not depend on the coordinates used to measure the error.'

#### 364. PDF l. 1372 — tex l. 4358–4365 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §5 No detours; §1 Do not restate

*Passage :*
```latex
Also, since $m$ is integrated over a cell of length $h$,
```
*Problème :* The identity s=sqrt(beta) h kappa follows from the definition of kappa in \eqref{eq:scaledkappa}; the clause 'since m is integrated over a cell of length h' justifies no step. The calculation serves Section A2.2 and has no role in the linearization proof where it sits.

*Correction proposée :* Delete 'Also, since $m$ is integrated over a cell of length $h$,' and state: 'By the definition of $\kappa$ in \eqref{eq:scaledkappa}, $s=\widetilde m/q=\sqrt\beta\,m/q=\sqrt\beta\,h\kappa$ for $q>0$.' Place this where \eqref{eq:scaledkappa} is used, outside the linearization proof.

#### 365. PDF l. 1376-1379 — tex l. 4368–4377 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §4 Define every object; §5 Connect facts to the larger argument; §1 notation collision

*Passage :*
```latex
Thus the proximal correction to a momentum perturbation tends to zero as $|s|\to\infty$.
```
*Problème :* 'Proximal correction' is undefined (it means (I-R_a)e_m). The estimate is not used in the proof of Prop. B.2, and its link to the claim of Section A2.2 (lines 721-723) is not stated. The symbol e_m collides with the error e.

*Correction proposée :* Rename $e_m$ to $u_m$. Write: 'Thus $\|(I-R_a)u_m\|_2\le(1+s^2)^{-1/2}$, so $R_a$ changes a unit momentum perturbation by at most $(1+s^2)^{-1/2}$. This quantifies the statement after \eqref{eq:scaledkappa} for large $|s|$; it concerns the action block $R_a$ of $R$, not $T$.'

#### 366. PDF l. 1382-1386 — tex l. 4379–4384 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §3 Do not hedge without a number; no vague wording

*Passage :*
```latex
A useful diagnostic is whether $\sqrt\beta h|\kappa|$ becomes much larger than one on a substantial part of the path.
```
*Problème :* 'Useful', 'much larger' and 'substantial part' are hedges without numbers. The remark does not say what the diagnostic detects. It does not say where the values |kappa|=0.15 and 0.05 come from. 'Mark a rotation' is vague.

*Correction proposée :* Remark (Rotation of the flat direction with $\beta$). By \eqref{eq:scaledkappa}, $|s|=\sqrt\beta\,h|\kappa|>1$ exactly when $\beta>1/(h^2\kappa^2)$; the flat direction $(1,s)$ then makes an angle smaller than $45^\circ$ with the momentum axis. For $h=1/64$ this threshold is $1.8\cdot10^5$ at $|\kappa|=0.15$ and $1.6\cdot10^6$ at $|\kappa|=0.05$. State the source of these two values of $|\kappa|$ (for example the color-scale limit $0.15$ of \cref{fig:geocolormaps}(b), $N=64$). The threshold describes the local geometry; it is not a proved convergence threshold.

#### 367. PDF l. 1389-1397 — tex l. 4389–4397 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §4 Different objects, different symbols

*Passage :*
```latex
The resulting set $\mathcal M$ is open in the linear space $E$ obtained by fixing these zero coordinates.
```
*Problème :* The set $\mathcal M$ of partial smoothness (l. 4389) has the same symbol as the space $\M(\T)$ of finite signed measures (ll. 3124, 3197), and $E$ names a linear space while $\E$ is the grid entropy.

*Correction proposée :* Write the manifold as $\mathfrak M$ and its ambient linear space as $\mathfrak E$ at ll. 4389-4397, and keep $\M(\T)$ for measures.

#### 368. PDF l. 1390-1391 — tex l. 4390–4390 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §1 Delete announcements of later topics; AGENTS.md style: name the precise object

*Passage :*
```latex
This construction concerns the domain of $J$; the affine conservation constraints will be treated separately.
```
*Problème :* The sentence announces later material. 'Concerns the domain of J' is imprecise: \mathcal M is the set relative to which J is partly smooth, not its domain.

*Correction proposée :* Delete the sentence. If kept, write: 'The set $\mathcal M$ depends only on $J$; the affine set $\mathcal S_\beta$ enters through $G=\iota_{\mathcal S_\beta}$ in the paragraph on the application of LFP.'

#### 369. PDF l. 1397-1399 — tex l. 4397–4399 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §4 Define every object (acronyms); AGENTS.md style: define acronyms before use

*Passage :*
```latex
These properties verify the LFP partial-smoothness requirements:
```
*Problème :* The acronym LFP is never defined; only the heading expands it, and the reference appears at line 4450. 'Partial smoothness' is defined only through the list of properties that follows, without a reference to its definition.

*Correction proposée :* Define LFP at the start of the subsection (see finding 3). Then write: 'By the definition of partial smoothness in \cite{LFP17} (cite the definition number), $J$ is partly smooth at $x_*$ relative to $\mathcal M$ if (i) $J$ is $C^2$ on $\mathcal M$ near $x_*$, (ii) the span of the differences of subgradients of $J$ at $x_*$ equals $E^\perp$, and (iii) $\partial J$ is continuous along $\mathcal M$. The three properties above are (i)-(iii).'

#### 370. PDF l. 1404-1407 — tex l. 4411–4412 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §1 Name the precise result (avoid 'the result'); §4 Stable terms, no invented names

*Passage :*
```latex
The proof does not assert differentiability when an input satisfies one of the zero-output inequalities with equality.
```
*Problème :* 'The proof' does not say which proof. 'Zero-output inequalities' is an invented name. 'Positive action weights' on the preceding line is a new name for positive midpoint weights.

*Correction proposée :* At positive midpoint weights, the action block of $R$ is $(I+bH)^{-1}$. \Cref{prop:lfp} does not cover limiting inputs with $\widehat\nu_i^j=0$ or $2b\widehat q_i^j+(\widehat{\widetilde m}_i^j)^2=0$, where differentiability of $\prox_{\gamma J}$ is not claimed.

#### 371. PDF l. 1408-1409 — tex l. 4416–4416 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §6 Say why a step is taken

*Passage :*
```latex
Thus $J$ is smooth near its minimizer, and its non-degeneracy condition is automatic.
```
*Problème :* 'Automatic' replaces the one-line reason.

*Correction proposée :* Thus $J$ is smooth near $x_*$, so $\partial(\gamma J)(x_*)=\{\gamma\nabla J(x_*)\}$. A single point is its own relative interior, and $z_*-x_*\in\gamma\partial J(x_*)$ by the optimality relation, so $z_*-x_*\in\operatorname{ri}\partial(\gamma J)(x_*)$.

#### 372. PDF l. 1409-1410 — tex l. 4417–4424 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols

*Passage :*
```latex
Write $q$ for one density entry of a positive proximal output and put $\zeta=v/q$.
```
*Problème :* The entropic density is nu: the main text writes H_JKO=∇²φ(ν_i,v_i) (line 748), while q is the geodesic midpoint weight. The paragraph thus uses a second name for the density. ζ already denotes the second subgradient coordinate in the same subsection (line 4405) and in \eqref{eq:vacsubdiff}.

*Correction proposée :* Write $\nu$ for one density entry of a positive proximal output and put $s=v/\nu$. Replace $q$ by $\nu$ and $\zeta$ by $s$ in lines 4417-4443, including $H_{\rm JKO}=\nabla^2\phi(\nu,v)$ and the factor $b/\nu>0$ at line 4433.

#### 373. PDF l. 1420 — tex l. 4434–4438 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §4 Different objects, different symbols

*Passage :*
```latex
If $0<\mu\le\Lambda$ are the extreme eigenvalues of $\mathcal H$, then
```
*Problème :* At l.4434-4438 the extreme eigenvalues of the Hessian are called mu and Lambda, whereas l.4520-4523 calls the eigenvalues of the same operator lambda_min and lambda_max, and mu denotes probability measures elsewhere in the paper. One object has two names and mu has two meanings.

*Correction proposée :* Write 'If $0<\lambda_{\min}\le\lambda_{\max}$ are the extreme eigenvalues of $\mathcal H$', and in the bound replace $\mu$ by $\lambda_{\min}$ and $\Lambda$ by $\lambda_{\max}$, as at l.4523.

#### 374. PDF l. 1424 — tex l. 4443–4443 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §3 No vague wording

*Passage :*
```latex
This argument uses the exact Hessian at the minimizer for any value of its momentum.
```
*Problème :* The point of the sentence is not stated. The bound needs no assumption on the momentum, in contrast with the model R_model of Appendix B.7.

*Correction proposée :* This bound needs only that the minimizing densities are positive. It holds for every minimizing momentum, without the substitutions that define $R_{\rm model}$ in \cref{app:entropicbalance}.

#### 375. PDF l. 1425-1432 — tex l. 4446–4451 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §4 Define every object; AGENTS.md style: name the precise theorem

*Passage :*
```latex
For the second function, $G=\iota_{\mathcal S_\beta}$, the domain $\mathcal S_\beta$ is affine and its direction space is $V_\beta$.
```
*Problème :* 'The second function' refers to a splitting J+G that is not written; 'M_J=R, M_G=P' use M, which is also the grid size; 'the LFP theorem' does not name the theorem cited at line 4450.

*Correction proposée :* The reference \cite{LFP17} treats $\min_x J(x)+G(x)$; here $G=\iota_{\mathcal S_\beta}$, whose domain $\mathcal S_\beta$ is affine with direction space $V_\beta$. Replace 'The LFP matrices are $M_J=R$ and $M_G=P$' by: 'The linearizations of $\prox_{\gamma J}$ and $\prox_{\gamma G}=P_{\mathcal S_\beta}$ at the fixed point are $R$ and $P$.' Replace 'the LFP theorem' by 'Theorem 5.6(i) of \cite{LFP17}'.

#### 376. PDF l. 1440-1445 — tex l. 4469–4475 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §3 Formulas instead of verbal mathematics; §6 no skipped steps; §1 notation collision

*Passage :*
```latex
In an orthonormal eigenbasis of $R$, this inner product is the sum of $\theta(1-\theta)$ times the squared component of $e$ for each eigenvalue $\theta\in[0,1]$.
```
*Problème :* The sum over eigenvalues is narrated in words instead of a formula, the use of PRe=Re is skipped, and the eigenvalue symbol theta is also used for the constraint angles theta_{k,n}, theta_min and the reduction factor.

*Correction proposée :* Since $Re\in V_\beta$, $PRe=Re$, so $P(2R-I)e=Re$ gives $2Re-Pe=Re$, that is $Pe=Re$. With the spectral decomposition $R=\sum_\vartheta\vartheta\,\Pi_\vartheta$ (orthogonal spectral projectors $\Pi_\vartheta$, $\vartheta\in[0,1]$), $\langle Re,(I-R)e\rangle=\sum_\vartheta\vartheta(1-\vartheta)\|\Pi_\vartheta e\|_2^2=0$. Every term is nonnegative, so $\Pi_\vartheta e=0$ for $\vartheta\notin\{0,1\}$.

#### 377. PDF l. 1447-1450 — tex l. 4478–4483 — mineur — B.5 Liang–Fadili–Peyré: hypotheses and local rates
*Règle :* §3 No vague wording; §4 Stable terms

*Passage :*
```latex
It therefore does not imply a change in the minimizing density path.
```
*Problème :* The last sentence has no clear subject ('It') and states the consequence vaguely; 'fully positive path' is a further name for a minimizing geodesic with positive densities and midpoint weights (also 'positive geodesic' at 581 and 4183).

*Correction proposée :* If all densities and midpoint weights of $x_*$ are positive, $R=(I+\mathcal H)^{-1}$ is invertible, so $\ker(I-T)=V_\beta\cap\ker\mathcal H$. At zero outputs, $V_\beta^\perp\cap\ker R$ can be nonzero. For $e$ in it, $Re=0$ and $P(2R-I)e=0$, so replacing $z_*$ by $z_*+te$ changes neither output to first order in $t$. Such a fixed direction of $T$ concerns the auxiliary variable $z$, not the minimizer $x_*$. (Use one term for the positive case, e.g. 'positive geodesic'.)

#### 378. PDF l. 1452 — tex l. 4485–4487 — mineur — B.6 Contrast in the constrained geodesic Hessian
*Règle :* §5 Connect facts to the larger argument / remove what has no use; §4 stable names

*Passage :*
```latex
To assess the positivity condition \eqref{eq:constrained-hessian}, we separate the effect of density contrast from the geometry of the feasible perturbations.
```
*Problème :* Appendix B.6 is not cited anywhere, and C_q (a ratio of midpoint weights q) is called 'density contrast' at its opening sentence but 'midpoint-weight contrast' at 4778; the heading 'Contrast in ...' does not name the quantity.

*Correction proposée :* Heading: 'Midpoint-weight contrast in the constrained geodesic Hessian'. First sentence: 'This subsection rewrites \eqref{eq:constrained-hessian} as $\mu_s>0$ and bounds the condition number of the constrained Hessian by the midpoint-weight contrast $C_q$ times $\Lambda_s/\mu_s$.' Cite the subsection after \eqref{eq:constrained-hessian} (line 4320), or remove it.

#### 379. PDF l. 1461-1463 — tex l. 4504–4505 — mineur — B.6 Contrast in the constrained geodesic Hessian
*Règle :* §3 Formulas instead of verbal mathematics; no vague wording

*Passage :*
```latex
If these ratios vary, both the eigenvalue and its direction can vary.
```
*Problème :* The eigenvalue and its direction are explicit, but the text describes them in words with 'can vary'. The sentence plays no role in the bound that follows, which holds for every $s$. The preceding sentence also states a ratio in words.

*Correction proposée :* Replace lines 4504-4505 with: 'In cell $(i,j)$, the local Hessian $(b/q_{*,i}^j)\begin{pmatrix}(s_i^j)^2&-s_i^j\\-s_i^j&1\end{pmatrix}$ in the variables $(\delta q,\delta\widetilde m)$ has eigenvalue $0$ in the direction $(1,s_i^j)$ and eigenvalue $b(1+(s_i^j)^2)/q_{*,i}^j$ in the direction $(s_i^j,-1)$. If $s_i^j$ does not depend on $(i,j)$, the largest positive eigenvalue divided by the smallest is $C_q$.'

#### 380. PDF l. 1474-1478 — tex l. 4535–4537 — mineur — B.6 Contrast in the constrained geodesic Hessian
*Règle :* AGENTS.md style: name the precise bound; §6 Say why

*Passage :*
```latex
The displayed bound compares Hessian eigenvalues; a DR convergence factor still requires the matrix $T$.
```
*Problème :* 'The displayed bound' does not name the bound (the condition-number bound on cond_2(H_V)), and the equivalence of mu_s>0 with V_beta ∩ ker H={0} is stated without the reason.

*Correction proposée :* Since $q_*>0$ and $\mathcal H$ is positive semidefinite, the identity for $\langle w,\mathcal Hw\rangle$ gives $\ker\mathcal H=\ker B_s$. Hence $\mu_s>0$ if and only if $V_\beta\cap\ker\mathcal H=\{0\}$, which is equivalent to \eqref{eq:constrained-hessian}, and then $T_\infty=0$ by the identity $\ker(I-T)=V_\beta\cap\ker\mathcal H$ above. The bound on $\operatorname{cond}_2(\mathcal H_V)$ does not bound $\rho(T)$, which requires the matrix $T$.

#### 381. PDF l. 1480-1481 — tex l. 4541–4542 — mineur — B.7 Parameter balance for the entropic model
*Règle :* §4 Different objects, different symbols; AGENTS.md style: one stable term

*Passage :*
```latex
Fix positive numbers $\nu_i$ and a parameter $\omega>0$.
```
*Problème :* The numbers nu_i are a second name for nu_i^old of \cref{sec:drflow} (where nu_i denotes the minimizing density), and nu_min, nu_max are used here as extrema of them.

*Correction proposée :* Fix $\nu^{\rm old}_i>0$ and $\omega>0$. In the model of \cref{sec:drflow}, $R_{\rm model}$ has the two diagonal entries $r_i=\nu^{\rm old}_i/(\nu^{\rm old}_i+\omega)$ at each node. Write $\nu_{\min}$, $\nu_{\max}$ for the extrema of $\nu^{\rm old}$ and $C=\nu_{\max}/\nu_{\min}$, as in \cref{sec:drflow}.

#### 382. PDF l. 1495-1499 — tex l. 4572–4578 — mineur — B.7 Parameter balance for the entropic model
*Règle :* §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
For the linear recurrence $e^{k+1}=T_{\rm model}e^k$, the bound is $\|e^k\|_2\le\eta^k\|e^0\|_2$.
```
*Problème :* The linear recurrence uses k as iteration index although the paper indexes DR iterations by ell and uses k for the Fourier frequency (Appendices C and D); eta (a free factor in Prop. B.2) here is a specific value; theta is also the constraint angle.

*Correction proposée :* Write $e^{\ell+1}=T_{\rm model}e^\ell$ and $\|e^\ell\|_2\le\eta_{\rm model}^\ell\|e^0\|_2$ with $\eta_{\rm model}=\sqrt C/(1+\sqrt C)$. For a prescribed reduction factor $\epsilon_{\rm red}\in(0,1)$, it suffices that $\ell\ge\log(1/\epsilon_{\rm red})/(-\log\eta_{\rm model})$; this count is $O(\sqrt C)$ for fixed $\epsilon_{\rm red}$.

#### 383. PDF l. 1499-1500 — tex l. 4579–4579 — mineur — B.7 Parameter balance for the entropic model
*Règle :* §1 Distinguish proved results and illustrative models; avoid 'the result'

*Passage :*
```latex
This proof bounds the linear recurrence with matrix $T_{\rm model}$; the substitutions defining $R_{\rm model}$ are not justified for every entropic minimizer.
```
*Problème :* 'This proof' is not identified and 'the substitutions ... are not justified' is vague; the text should say that the bound concerns T_model only and that no estimate of the difference between T and T_model is proved.

*Correction proposée :* The bound $\|T_{\rm model}\|_2\le\sqrt C/(1+\sqrt C)$ concerns the matrix $T_{\rm model}$ only. $T_{\rm model}$ differs from the DR matrix $T$ at the minimizer because $R_{\rm model}$ replaces the minimizing density by $\nu^{\rm old}$ and the momentum-to-density ratio by zero. No bound on $\|T-T_{\rm model}\|_2$ is proved here.

#### 384. PDF l. Table 38 caption, after 1504 — tex l. 4596–4596 — mineur — B.7 Parameter balance for the entropic model
*Règle :* §4 Tables are self-explanatory; AGENTS.md style: captions identify what each column records

*Passage :*
```latex
The spectra use analytic positive-branch proximal derivatives and the exact linear projection matrix at the final checked iterates; no unit-circle cutoff is applied. The scan time sums the complete three-run cost, before choosing a factor.
```
*Problème :* The caption does not define f (the factor of omega, listed as 'Solver (f)' in Table 18), does not say that the scan time is the sum of the three DR Total times of Table 18, and uses undefined terms ('positive-branch', 'final checked iterates', 'unit-circle cutoff').

*Correction proposée :* Spectral radius $\rho(T)$ of \eqref{eq:T} for the three entropic inputs of \cref{tab:common-entropic}, with $\beta=1/\tau$, $\omega=f\sqrt{\nu_{\min}\nu_{\max}}$ and $f=0.3,1,3$. $T$ is formed from the exact proximal derivative at the last DR iterate of each run and from the projector $P$; all eigenvalues are retained. Scan time is the sum of the three DR Total times of \cref{tab:common-entropic} (f=0.3, 1, 3). The iteration counts, in which $f=1$ is smallest, are in \cref{tab:common-entropic}; a smaller final spectral radius need not predict the total work from the initial iterate.

#### 385. PDF l. 1505-1527 — tex l. 4600–4622 — mineur — B.8 Numerical comparison of local contraction factors
*Règle :* §5 Algorithms in pseudocode (do not replace the procedure by a prose summary)

*Passage :*
```latex
At the final checked input, construct the block derivative $R$ using \eqref{eq:rankone} on positive action outputs, zero on strict zero branches, and the derivative of the nodal projection where its input is nonzero.
```
*Problème :* The multi-stage computation behind Table 39 (stop the DR run, assemble R and P, form T, detect fixed directions with several thresholds, compute rho_an, select eligible residuals, estimate windowed rates, centered-difference check) is given only as prose, unlike the other experiments with numbered procedures in Appendix I.

*Correction proposée :* Add to Appendix I a numbered procedure 'Local spectrum and observed decay' with input, output and steps (1) to (7) following l.4602-4621 in order, taking all parameter values (grid, beta, b, stopping tolerance, iteration cap, thresholds, window lengths, difference steps) from Table 39 and its caption, and shorten l.4601-4620 to a reference to it.

#### 386. PDF l. 1506-1512 — tex l. 4601–4604 — mineur — B.8 Numerical comparison of local contraction factors
*Règle :* §4 Define every object; AGENTS.md style: one stable term, state which solver quantity is used (aussi : §4 Standard names only; §4 Define every object before using it)

*Passage :*
```latex
A nonzero branch margin at this finite iterate justifies its local derivative; it does not verify strict complementarity at the unknown limiting input.
```
*Problème :* The paragraph uses undefined terms ('final checked input', 'strict zero branches', 'nodal projection', 'branch margin'), calls the assumptions \eqref{eq:dr-strict-input} 'strict complementarity' (elsewhere 'LFP non-degeneracy condition'), and says 'small nonuniform geodesic problems' for the four runs of Table 39 (peaked pair, M=15, N=16).

*Correction proposée :* This test compares $\rho(T)$ with the late decay of the residual $r_\ell$ for the peaked pair at $M=15$, $N=16$ and the four pairs $(\beta,b)$ of \cref{tab:spectralchecks}. Let $z^{\ell_{\rm end}}$ be the last DR input of a run. Form $R$ blockwise: $(I+bH)^{-1}$ with $H$ from \eqref{eq:rankone} on cells where the action output is positive, $0$ on cells where $2b\widehat q+\widehat{\widetilde m}^2<0$, and $1$ or $0$ for the nodal density according to the sign of the input. Define the branch margin explicitly (the smallest absolute value of the quantities whose sign selects the branch). A positive margin at $z^{\ell_{\rm end}}$ shows that the proximal map is differentiable there; it does not verify \eqref{eq:dr-strict-input} at $z_*$.

#### 387. PDF l. 1513-1519 — tex l. 4606–4615 — mineur — B.8 Numerical comparison of local contraction factors
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Define every object; §1 Do not restate a formula

*Passage :*
```latex
Let $Q$ contain the resulting orthonormal fixed directions and let $U$ span their orthogonal complement.
We report $\rho_{\rm an}=\rho(U^\top T U)$ without an eigenvalue-modulus cutoff.
```
*Problème :* The matrix U (basis of the orthogonal complement) has the same name as the variable U=(nu,m,q); Q resembles the scaling Q_beta; 'eigenvalue-modulus cutoff' is undefined and the same idea is phrased differently in Table 38 ('unit-circle cutoff') and Table 39; it is not stated that the bases are orthonormal; the identity of Appendix B.5 is displayed again.

*Correction proposée :* Cite the identity of \cref{app:lfp} instead of repeating it. Write: 'Let the columns of $Q_{\rm fix}$ be an orthonormal basis of $\ker(I-T)$ and the columns of $U_\perp$ an orthonormal basis of its orthogonal complement. We report $\rho_{\rm an}=\rho(U_\perp^\top TU_\perp)$, computed from all eigenvalues of this matrix.' Use the same phrase ('all eigenvalues are retained') in Tables 38 and 39. Rename $F_1,F_0$ to $\Phi_1,\Phi_0$.

#### 388. PDF l. 1521-1523 — tex l. 4618–4620 — mineur — B.8 Numerical comparison of local contraction factors
*Règle :* §1 Remove a notation collision; AGENTS.md style: state which solver quantity is being used

*Passage :*
```latex
For the last $L+1$ eligible consecutive residuals, calculate $(r_{\ell+L}/r_\ell)^{1/L}$.
```
*Problème :* 'Residual' is not linked to the normalized residual r_l of Section 4.1 (sec:geodata). Table 39 calls the same quantity 'relative update norm', since z^{l+1}-z^l=y^l-x^l. L is already the spatial operator, used at lines 4247, 4251 and 4560. r also denotes (1+b)^{-1} (Appendix D) and r_i (B.7).

*Correction proposée :* Let $r_\ell$ be the residual of \cref{sec:geodata}. Keep the indices $\ell>\ell_{\rm end}/3$ with $r_\ell>10^3\min_{\ell'}r_{\ell'}$. For a window length $\Delta\ell\in\{500,1000,2000\}$ (or the whole eligible segment if it is shorter), compute $(r_{\ell+\Delta\ell}/r_\ell)^{1/\Delta\ell}$ on the last eligible window, and report the range over the three windows. In Table 39, replace 'relative update norm' by $r_\ell$.

#### 389. PDF l. 1525 — tex l. 4622–4622 — mineur — B.8 Numerical comparison of local contraction factors
*Règle :* §3 hedge without a number

*Passage :*
```latex
The agreement supports the local diagnostic for these runs; it is not a convergence-rate bound or evidence that the final local rate predicts the whole iteration history.
```
*Problème :* 'The agreement' is not quantified: in Table 39 the difference between rho_an and the observed range is 6.6e-5 (beta=1e4, b=1), 1.0e-5 (beta=1e4, b=10), 6.4e-4 (beta=1e6, b=0.1) and 1.1e-5 (beta=1e6, b=1).

*Correction proposée :* The observed factors differ from $\rho_{\rm an}$ by at most $1.1\cdot10^{-5}$ for $(\beta,b)=(10^4,10)$ and $(10^6,1)$, by $6.7\cdot10^{-5}$ for $(10^4,1)$ and by $6.4\cdot10^{-4}$ for $(10^6,0.1)$ (\cref{tab:spectralchecks}); this is not a convergence-rate bound, and it does not show that the final local rate predicts the whole iteration history.

#### 390. PDF l. Table 39 row 3 (after 1527) — tex l. 4630–4636 — mineur — B.8 Numerical comparison of local contraction factors
*Règle :* §7 Check results that look wrong and explain them; §4 Tables are self-explanatory

*Passage :*
```latex
$1\cdot10^{6}$ & 0.1 & 0.9818062 & 0.9811645--0.9811645 & $3.19\cdot10^{-8}$ & 0\\
```
*Problème :* In this row, the three window lengths give the same observed value to 7 digits. Its gap to rho_an (6.4e-4) is about ten times the largest gap in the other rows (6.6e-5). The text does not explain this, for example by an eligible segment shorter than 500 updates. The caption does not define rho_an and uses the undefined 'relative update norm'.

*Correction proposée :* State the number of eligible updates for each row and explain the collapsed range and the larger gap for $\beta=10^6$, $b=0.1$ (if the eligible segment is shorter than 500 updates, say so). In the caption, add '$\rho_{\rm an}=\rho(U_\perp^\top TU_\perp)$' and 'stopping when $r_\ell\le10^{-12}$ ($r_\ell$ from \cref{sec:geodata})'.

#### 391. PDF l. Table 39 caption (no lineno); caption at merged-pdf.txt after line 1525 table — tex l. 4636–4636 — mineur — B.8 Numerical comparison of local contraction factors
*Règle :* AGENTS.md style: state which solver quantity is used

*Passage :*
```latex
using the checked proximal kernel and stopping at relative update norm $10^{-12}$ (cap 16000).
```
*Problème :* 'relative update norm' is not defined for geodesic DR; Alg. geo-dr stops on r_ell/r_ref, and Alg. jko-dr on ||Y-X||/||Z||. The stopping quantity is ambiguous.

*Correction proposée :* stopping when the normalized residual $r_\ell$ of \cref{sec:geodata} satisfies $r_\ell\le10^{-12}$ (cap 16000 iterations).

### C The weighted projection in Fourier coordinates

#### 392. PDF l. 1530-1531 — tex l. 4643–4643 — mineur
*Règle :* §3 Exact terms

*Passage :*
```latex
Substitution leaves a quadratic problem in the time variable alone.
```
*Problème :* 'In the time variable alone' is imprecise. The remaining unknowns are the N-1 interior density coefficients at frequency k.

*Correction proposée :* Substitution leaves a strictly convex quadratic problem in the $N-1$ interior density coefficients at the spatial frequency $k$.

#### 393. PDF l. 1532-1533 — tex l. 4646–4647 — mineur
*Règle :* §4 Different objects, different symbols (aussi : §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols)

*Passage :*
```latex
Write $z=(\widehat\nu_k^1,\ldots,\widehat\nu_k^{N-1})$ for the unknown interior density coefficients.
```
*Problème :* In App. C (ll. 4646-4651) z denotes the vector of interior Fourier density coefficients, while z^l, z^0 denote the DR auxiliary vector (l. 522); z^0=z^N=0 can be read as the initial DR vector.

*Correction proposée :* Write $\boldsymbol\nu_k=(\widehat\nu_k^1,\ldots,\widehat\nu_k^{N-1})$, extend it by $\widehat\nu_k^0=\widehat\nu_k^N=0$ for the definitions of $D$ and $B$, and use it in (Dz)^j, (Bz)^j and the following formulas of App. C. Leave the other uses of z unchanged unless they collide in the same section.

#### 394. PDF l. 1547 — tex l. 4688–4688 — mineur
*Règle :* §3 No vague wording

*Passage :*
```latex
The symbol $p(k)$ is real, which fixes the coefficients on the right side.
```
*Problème :* 'Fixes the coefficients' does not say what the realness of p(k) gives.

*Correction proposée :* Since $p(k)$ is real, $\overline{p(k)}=p(k)$, which gives the factor $\beta|p(k)|^{-2}D^*(p(k)\widehat m_{\rm in}-d)$ on the right side. (Place this sentence before the display.)

#### 395. PDF l. 1551-1554 — tex l. 4696–4705 — mineur
*Règle :* §4 Define every object before using it

*Passage :*
```latex
D^*D\varphi_n=d_n\varphi_n,\qquad
```
*Problème :* d_n is used at line 4698 but defined only at line 4704.

*Correction proposée :* Write $D^*D\varphi_n=d_n\varphi_n$ with $d_n=4\sin^2\frac{\pi n}{2N}$ in the first display, and remove the definition from \eqref{eq:projection}.

### D DR spectrum at the uniform path

#### 396. PDF l. 1636-1641 — tex l. 4872–4878 — MAJEUR — D.2 Step-by-step illustrations
*Règle :* §4 Define every object before using it; §1 Distinguish illustrative models from computed cases

*Passage :*
```latex
\Cref{fig:drgeometry} follows one Fourier--sine mode of the linearized iteration.
```
*Problème :* The text of D.2 does not state that the angle theta of the panels (and of 'At $10^\circ$') is the mode angle theta_{k,n} of (eq:sigma) between the constraint line and the horizontal axis, nor that 10 and 45 degrees are chosen parameter values and not computed from a grid; the reader may take the panels for one grid computation.

*Correction proposée :* After the first sentence add: "Fix $k\ne0$ and $1\le n<N$. The gray constraint line spanned by $v_n$ makes the angle $\theta=\theta_{k,n}$ with the horizontal axis, where $\sin\theta_{k,n}=\sigma_{k,n}$ in \eqref{eq:sigma}. The panels treat $\theta$ as a free parameter and use $\theta=10^\circ$ and $\theta=45^\circ$." (Delete the t_{k,n} example.)

#### 397. PDF l. 1636-1640 — tex l. 4873–4877 — MAJEUR — D.2 Step-by-step illustrations
*Règle :* §1/§4 One symbol for one object; remove a notation collision by changing a symbol

*Passage :*
```latex
Its horizontal and vertical coordinates are orthonormal density/weight and scaled-momentum directions. The restriction of $R$ to this plane is $\diag(1,(1+b)^{-1})$.
```
*Problème :* The coordinates of the figure (horizontal along density/weight, vertical along scaled momentum, R=diag(1,r)) are in reverse order with respect to the basis e_1=w_n/||w_n||, e_2=(v_n-w_n)/||v_n-w_n|| of the previous subsection (R=diag(r,1)), and the text does not say so nor name the two unit vectors; the reader who carries over the earlier matrices gets R e^0 != e^0.

*Correction proposée :* "In the plane $\operatorname{span}(v_n,w_n)$ of \cref{app:spectrum}, the horizontal coordinate is along $(v_n-w_n)/\|v_n-w_n\|_2$ (density and midpoint-weight components, zero momentum) and the vertical coordinate is along $w_n/\|w_n\|_2$ (scaled momentum). These are the coordinates $(e_2,e_1)$ of \cref{app:spectrum}, so $R=\diag(1,r)$ with $r=(1+b)^{-1}$."

#### 398. PDF l. 1639-1647 — tex l. 4876–4890 — MAJEUR — D.2 Step-by-step illustrations
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols (aussi : §1 Do not restate a formula in words; §1 Name the precise object; avoid ambiguous references)

*Passage :*
```latex
v^1=P(2u^1-e^1),\qquad e^2=e^1+(v^1-u^1).
```
*Problème :* The symbols u^ell and v^ell are used as linearized errors of the proximal output and of the projection output without saying so or linking them to (eq:dr); v^ell also collides with v^j=m^j/h (sec:geocone), with the scaled momentum v of the cone constraints and with the directions v_n of the preceding subsection, and u with the epigraph variable u of the exponential cone.

*Correction proposée :* "Write $e^\ell=T^\ell e^0$ for the auxiliary error, $\delta x^\ell=Re^\ell$ and $\delta y^\ell=P(2\delta x^\ell-e^\ell)$ for the first-order errors of $x^\ell$ and $y^\ell$ in \eqref{eq:dr}. Then $e^{\ell+1}=e^\ell+\delta y^\ell-\delta x^\ell$, which is \eqref{eq:T}. Since $Re^0=e^0$, $e^1=Pe^0$." Use $\delta x^\ell,\delta y^\ell$ in place of $u^\ell,v^\ell$ in the text, the figure labels and the captions (also \cref{fig:drangle}), or at least state this correspondence once.

#### 399. PDF l. 1650 — tex l. 4894–4894 — MAJEUR — D.2 Step-by-step illustrations
*Règle :* AGENTS.md style: one stable term for each object; §4 Different objects, different names (aussi : §7 Each numerical study ends with its conclusion; §5 Connect facts to the larger argument)

*Passage :*
```latex
Panels (e,f) show the proximal errors $u^0,\ldots,u^{20}$ generated by repeating these two steps.
```
*Problème :* "Proximal error" here means the linearized error u^ℓ=Re^ℓ of the proximal output x^ℓ relative to x_*. In Prop. prop:prox-error (line 4103) and line 551, "proximal error" means the error of an inexact evaluation of the proximal map, ||(q,v)-(q_*,v_*)||. The same term denotes two different quantities (also at lines 5053, 5204, 5349 and in the caption of Fig. drangle, line 711).

*Correction proposée :* Define once: "the proximal-output error $u^\ell=Re^\ell$, the first-order part of $x^\ell-x_*$ in \eqref{eq:dr}". Use 'proximal-output error' at the appendix text, the captions of the three figures and \cref{fig:drangle}, and keep 'proximal error' only for \cref{prop:prox-error}.

#### 400. PDF l. 1653-1657 — tex l. 5062–5064 — MAJEUR — D.2 Step-by-step illustrations
*Règle :* §1 Distinguish proved results and numerical observations; §3 formulas instead of verbal mathematics, no metaphors; §1 write the relation behind a comparison

*Passage :*
```latex
The first proximal displacement grows with $b$, but the reflected point moves past the horizontal axis when $b>1$.
The subsequent DR trajectories then oscillate; a larger proximal displacement does not ensure faster convergence.
```
*Problème :* (1) "The first proximal displacement" is u^1-e^1. The first displacement is u^0-e^0=0, since Re^0=e^0. (2) "moves past" and "oscillate" are vague. (3) Line 5064 compares only b=3 and b=10 with b=1, although Fig. drbgeometry also shows b=0.3 (||u^20||_2≈4.2·10^{-2}, the largest error). The compared quantity ||u^20||_2 is not named. (4) The text presents as an observation a statement that follows from (eq:poly). With σ²=1/2, π(μ)=μ²-μ+b/(2(1+b)). Its roots are complex for b>1, with modulus √(b/(2(1+b))), and real for b≤1, the larger being (1+√((1-b)/(1+b)))/2. The spectral radius on this mode is therefore smallest at b=1: 0.867, 0.5, 0.612 and 0.674 for b=0.3, 1, 3, 10.

*Correction proposée :* "At $\theta=45^\circ$, $e^1=(1/2,1/2)$ and $u^1-e^1=(0,-b/(2(1+b)))$, whose length increases with $b$. The reflected point $2u^1-e^1=(1/2,(1-b)/(2(1+b)))$ has a negative vertical coordinate when $b>1$. With $\sigma_{k,n}^2=1/2$, \eqref{eq:poly} becomes $\mu^2-\mu+b/(2(1+b))=0$. For $b>1$ its roots are complex with modulus $\sqrt{b/(2(1+b))}$, so the coordinates of $u^\ell$ change sign along the trajectory; for $b\le1$ they are real and the larger is $(1+\sqrt{(1-b)/(1+b)})/2$. The spectral radius on this mode is smallest at $b=1$ ($0.867$, $0.5$, $0.612$, $0.674$ for $b=0.3,1,3,10$), so a larger proximal displacement does not give a smaller spectral radius." Report $\rho$ and $\|u^{20}\|_2$ for $b=0.3,1,3,10$ in a table.

#### 401. PDF l. 1562-1564 — tex l. 4720–4721 — mineur — D.1 Mode angles and convergence factor
*Règle :* §4 Define every object before using it; AGENTS.md style: one stable term

*Passage :*
```latex
For a nonzero feasible mode $w=(\delta\nu,\delta\widetilde m,\delta q)$, let $\theta_{k,n}$ be its angle with the subspace $\delta\widetilde m=0$ in scaled Euclidean coordinates.
```
*Problème :* The angle theta_{k,n} is defined for a 'nonzero feasible mode w' before the mode (k,n) is defined; the same object is then named 'feasible Fourier-sine perturbation', 'directions parallel to the scaled affine set' and 'constraint direction'.

*Correction proposée :* For $k\ne0$ and $1\le n<N$, the feasible perturbations of spatial frequency $k$ and temporal sine mode $n$ are the multiples of $v_{k,n}=(\varphi_n,c_kD\varphi_n,B\varphi_n)$ with $c_k=\sqrt\beta/p(k)$ (\cref{app:projection}). Let $\theta_{k,n}$ be the angle between $v_{k,n}$ and the subspace $\delta\widetilde m=0$. Use 'mode $v_{k,n}$' in what follows.

#### 402. PDF l. 1566 — tex l. 4728–4728 — mineur — D.1 Mode angles and convergence factor
*Règle :* AGENTS.md style: explain where each nontrivial assumption comes from

*Passage :*
```latex
Assume $M$ is odd and set $K=(M-1)/2$.
```
*Problème :* The text does not give the reason for odd M.

*Correction proposée :* Assume $M$ is odd, so that the Fourier index set is $\mathcal I_M=\{-K,\ldots,K\}$ with $K=(M-1)/2$ and contains no unpaired Nyquist index.

#### 403. PDF l. 1568-1569 — tex l. 4735–4735 — mineur — D.1 Mode angles and convergence factor
*Règle :* §6 Detailed derivations, no skipped steps; §1 Do not restate

*Passage :*
```latex
The smallest angle occurs at the highest spatial frequency $|k|=K$ and the lowest temporal frequency $n=1$.
```
*Problème :* The location of the minimum is asserted without proof. It is asserted again at line 4839.

*Correction proposée :* Since $\sigma_{k,n}^2=1/\bigl(1+(2-d_n/4)/t_{k,n}\bigr)$ increases with $t_{k,n}$ and with $d_n$, and since $t_{k,n}$ increases with $n$ and decreases with $|k|$, the minimum of $\sigma_{k,n}$ over $k\ne0$, $1\le n<N$ is attained at $|k|=K$, $n=1$. Delete the repetition at line 4839.

#### 404. PDF l. 1576-1627 — tex l. 4750–4859 — mineur — D.1 Mode angles and convergence factor
*Règle :* §1 Organise as assumptions, derivation, conclusion; §5 Announce the role of each paragraph (aussi : §1 Do not restate a formula; §3 Concise)

*Passage :*
```latex
For a feasible Fourier--sine perturbation $w=(\delta\nu,\delta\widetilde m,\delta q)$, conservation and the midpoint equations give
```
*Problème :* No marker shows where the proof of \cref{prop:constant} starts or ends; side computations (4761-4778) and the T_infty=0 argument (4783-4787, not in the statement and not used by the proposition) are placed before the plane decomposition that proves it.

*Correction proposée :* Insert 'Proof of \cref{prop:constant}.' before line 4789 and end with 'This proves \cref{prop:constant}.' after line 4859. Move lines 4761-4778 into a remark before the proof. Introduce lines 4783-4787 with a sentence stating their role (the uniform path satisfies \eqref{eq:constrained-hessian}, hence $T_\infty=0$), or move them into the remark.

#### 405. PDF l. 1581-1585 — tex l. 4761–4772 — mineur — D.1 Mode angles and convergence factor
*Règle :* §5 Remove what has no use; §1 Do not restate a formula

*Passage :*
```latex
At fixed $\beta$ and temporal mode, it decreases as $|k|^{-4}$.
```
*Problème :* Lines 4761-4772 (the ratio of momentum to density-plus-weight norms, its |k|^{-4} decay, and the relative decrease of the squared norm under R) are not used later and the sentence restates the displayed formula.

*Correction proposée :* Delete lines 4761-4772, or state their role in one sentence, for example: 'One application of $R$ removes the fraction $(1-r^2)\sigma_{k,n}^2$ of $\|w\|_2^2$, which is smallest at $(k,n)=(K,1)$.'

#### 406. PDF l. 1586-1590 — tex l. 4773–4778 — mineur — D.1 Mode angles and convergence factor
*Règle :* §3 No vague wording; AGENTS.md style: write the mathematical relation

*Passage :*
```latex
Thus midpoint-weight contrast alone cannot give a convergence factor uniformly below one over these grids.
```
*Problème :* The conclusion is not written as a relation and the condition 'beta d_1/|p(K)|^2 << 1' is a hedge without a limit.

*Correction proposée :* As $N\to\infty$ and $M\to\infty$ at fixed $\beta$, $t_{K,1}=\beta d_1/|p(K)|^2\to0$ and $\sigma_{K,1}^2\sim\beta/(32\pi^2N^2K^4)$. Hence, at $b=1$, $\rho(T)=1-\sigma_{K,1}^2\to1$ although $C_q=1$ at the uniform path. No bound $\rho(T)\le g(C_q)<1$ with $g$ independent of $M$ and $N$ can hold at fixed $\beta$.

#### 407. PDF l. 1591-1592 — tex l. 4780–4781 — mineur — D.1 Mode angles and convergence factor
*Règle :* §3 Do not hedge without a number

*Passage :*
```latex
Fourier and sine coordinates therefore reduce the linearized iteration $e^+=Te$ to small invariant subspaces.
```
*Problème :* 'Small' gives no dimension.

*Correction proposée :* Fourier and sine coordinates therefore reduce $e^+=Te$ to invariant subspaces of dimension at most two: the planes $\operatorname{span}(v_n,w_n)$ and the eigenvectors described below.

#### 408. PDF l. 1599 — tex l. 4795–4815 — mineur — D.1 Mode angles and convergence factor
*Règle :* §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
The momentum components are $w_n=(0,c_kD\varphi_n,0)$.
```
*Problème :* In this subsection w denotes a generic feasible perturbation (lines 4720, 4750, 4758), while w_n is the momentum-only component of v_n; one symbol is used for two objects.

*Correction proposée :* Rename the momentum component, for example $z_n=(0,c_kD\varphi_n,0)$, and replace w_n by z_n at lines 4795-4815 (including $\|z_n\|_2$, $\operatorname{span}(v_n,z_n)$, $Pz_n=\sigma_{k,n}^2v_n$, $Rz_n=rz_n$, $e_1=z_n/\|z_n\|_2$, $e_2=(v_n-z_n)/\|v_n-z_n\|_2$). Keep e_1, e_2.

#### 409. PDF l. 1611 — tex l. 4825–4829 — mineur — D.1 Mode angles and convergence factor
*Règle :* §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
\pi_{k,n}(\mu)=\mu^2-
```
*Problème :* π denotes the constant in d_n, p(k) and the asymptotic formula of the same subsection, and here also the characteristic polynomial.

*Correction proposée :* Rename the polynomial, for example $\chi_{k,n}(\mu)=\mu^2-(1+\bar r-2\bar r\sigma_{k,n}^2)\mu+\bar r(1-\sigma_{k,n}^2)$ in \eqref{eq:poly}, and at line 4853 write $\chi_{k,n}(1)=\bar r\sigma_{k,n}^2$ (the product $|1-\mu_1||1-\mu_2|$ equals $\chi_{k,n}(1)$). Check first that chi_{k,n} does not clash with the multiplier $\chi_i$ used later (line 5745); if it does, use $\Pi$ replaced by $q_{k,n}$ or $\phi$-free letter such as $P_{k,n}$ is not advisable since P is a projector; choose $\kappa_{k,n}$.

#### 410. PDF l. 1630-1631 — tex l. 4864–4864 — mineur — D.1 Mode angles and convergence factor
*Règle :* §3 Do not hedge without a number

*Passage :*
```latex
\Cref{prop:constant} also shows that changing $b$ alone cannot remove slow convergence when $\sigma_{K,1}$ is small.
```
*Problème :* 'Slow convergence' and 'small' replace the bound that the proposition proves.

*Correction proposée :* By \cref{prop:constant}, at fixed $\beta$ every $b>0$ gives $1-\rho(T)\le\sigma_{K,1}$; hence no choice of $b$ makes $1-\rho(T)$ larger than $\sigma_{K,1}$.

#### 411. PDF l. 1635 — tex l. 4871–4872 — mineur — D.2 Step-by-step illustrations
*Règle :* §5 Structure: headings name their subject; announce the role of each paragraph; connect facts to the larger argument

*Passage :*
```latex
\subsection{Step-by-step illustrations}\label{app:drillustrations}
```
*Problème :* The heading does not say what is illustrated. The subsection starts with a figure description and never says which question it answers: how the constraint angle θ_{k,n} in (eq:rate) and the parameter b in Prop. prop:constant control the error reduction of one DR iteration. The main text cites this subsection only once, for the oscillations caused by b (line 731), so the reader does not know why the θ study comes first.

*Correction proposée :* Heading: \subsection{Geometry of one linearized DR iteration}. First sentence: "For one mode of the uniform path, this subsection draws the two steps of the linearized iteration \eqref{eq:T} and shows how the constraint angle $\theta_{k,n}$ in \eqref{eq:rate} and the parameter $b$ in \cref{prop:constant} determine the error reduction."

#### 412. PDF l. 1642-1646 — tex l. 4880–4887 — mineur — D.2 Step-by-step illustrations
*Règle :* §3 No verbs that give actions to objects; §1 Every sentence supports the argument, concise; AGENTS.md style: avoid a succession of run-in headings

*Passage :*
```latex
Repeat the blue displacement starting at $u^1$ to reach $2u^1-e^1$ (dotted gray arrow).
The orange arrow projects this point onto the gray constraint line at $v^1$.
Copy the dashed black arrow from $u^1$ to $v^1$ so that it starts at $e^1$.
```
*Problème :* The imperatives "Repeat" and "Copy" are drawing instructions, not mathematical statements. "The orange arrow projects" gives an action to an arrow. The text does not name the reflected point, which line 5062 and the captions use later, or the DR correction v^1-u^1, which line 4892 calls "this correction". The same construction is described three times: in the two run-in headings (lines 4880, 4883), in the figure row titles (lines 4898, 4929) and in the caption (lines 5050-5052).

*Correction proposée :* Replace lines 4880-4890 by: "In panels (a,b), the blue arrow is the proximal displacement $u^1-e^1$, with $u^1=Re^1$. In panels (c,d), the dotted gray arrow ends at the reflected point $2u^1-e^1=u^1+(u^1-e^1)$. The orange arrow ends at its orthogonal projection $v^1=P(2u^1-e^1)$ onto the gray constraint line. The DR correction $v^1-u^1$ is drawn dashed at $u^1$ and solid at $e^1$; its endpoint at $e^1$ is $e^2=e^1+(v^1-u^1)$." Then shorten caption items (a,b) and (c,d) to the color code only.

#### 413. PDF l. 1648-1649 — tex l. 4892–4893 — mineur — D.2 Step-by-step illustrations
*Règle :* §3 Do not hedge without a number; formulas instead of verbal mathematics (aussi : §3 hedge without a number)

*Passage :*
```latex
At $10^\circ$, this correction is almost vertical and removes little of the horizontal component of the error.
```
*Problème :* "almost vertical" and "removes little" are hedges without numbers. At 10° the correction makes an angle of about 20° with the vertical, and the reduction factor of the horizontal component has a closed form: e^1=c(c,s) and e^2=(c^4, cs(c^2+1/2)) with c=cos θ, s=sin θ (b=1). The horizontal component is therefore multiplied by cos²θ.

*Correction proposée :* "With $c=\cos\theta$ and $s=\sin\theta$, $e^1=c\,(c,s)$ and $e^2=(c^4,\,cs(c^2+1/2))$. The correction $v^1-u^1$ thus multiplies the horizontal component by $\cos^2\theta$: by $0.970$ at $\theta=10^\circ$, and by $1/2$ at $\theta=45^\circ$, where the correction is horizontal."

#### 414. PDF l. not found — tex l. 5045–5049 — mineur — D.2 Step-by-step illustrations
*Règle :* §7 Captions with formulas, self-contained; AGENTS.md style: captions identify what each curve records

*Passage :*
```latex
Read each column from top to bottom: $\theta=10^\circ$ on the left and $45^\circ$ on the right.
```
*Problème :* The caption does not define θ (the angle between the gray constraint line and the horizontal axis, θ=θ_{k,n}). "The horizontal coordinate combines density and midpoint weight" (line 5048) does not say which unit vector spans the axis. "their repeated effect" (line 5045) is vague.

*Correction proposée :* "Two steps of one linearized DR iteration \eqref{eq:T}, then twenty iterations, on one mode of the uniform path. $\theta=\theta_{k,n}$ in \eqref{eq:sigma} is the angle between the gray constraint line and the horizontal axis: $10^\circ$ left, $45^\circ$ right. The horizontal axis is along $(v_n-w_n)/\|v_n-w_n\|_2$ (density and midpoint weight, no momentum); the vertical axis is along $w_n/\|w_n\|_2$ (scaled momentum)."

#### 415. PDF l. 1651-1653 — tex l. 5059–5061 — mineur — D.2 Step-by-step illustrations
*Règle :* §1 Concise; do not repeat material; name the precise quantity (avoid "this effect"); §4 no invented names

*Passage :*
```latex
At a fixed minimizing path and fixed $\beta$, changing $b$ changes the contraction of each block of $R$ perpendicular to its flat direction.
The flat directions and the constraint projector $P$ stay fixed.
```
*Problème :* The two sentences repeat lines 596-598 nearly verbatim, 'this effect' is an ambiguous reference, and 'the uniform-path plane' is an unnamed object (the plane span(v_n,w_n) of the spectrum appendix).

*Correction proposée :* Delete the first two sentences and write: "By \cref{sec:dr-choices}, $b$ changes neither $P$ nor the flat directions. \Cref{fig:drbgeometry,fig:drbgeometry-large} show the dependence on $b=0.3,1,3,10$ in the plane $\operatorname{span}(v_n,w_n)$ of a mode with $\theta_{k,n}=45^\circ$."

#### 416. PDF l. not found — tex l. 5071–5313 — mineur — D.2 Step-by-step illustrations
*Règle :* §4 Tables and figures are self-explanatory; §7 figures readable

*Passage :*
```latex
\node[font=\small] at (.44,.88) {(e) $b=0.3$};
```
*Problème :* Panel letters run continuously over two figures (fig:drbgeometry has a,b,e,f,i,j; fig:drbgeometry-large has c,d,g,h,k,l), so each figure shows missing letters.

*Correction proposée :* Label each figure (a)-(f), or drop the letters and identify the panels by row and by the value of $b$.

#### 417. PDF l. not found — tex l. 5349–5351 — mineur — D.2 Step-by-step illustrations
*Règle :* §3 Formulas instead of verbal mathematics; §1 delete asides

*Passage :*
```latex
The reflected point crosses the horizontal axis, and the proximal errors oscillate.
```
*Problème :* "crosses the horizontal axis" and "oscillate" are verbal descriptions of exact facts: the reflected point has a negative vertical coordinate, and the eigenvalues of T are complex for b>1. The last sentence, "The nonuniform experiment is reported separately in \cref{fig:drbcomparison}", is an aside. "The nonuniform experiment" does not name the experiment.

*Correction proposée :* "For $b=3$ and $b=10$, the reflected point $2u^1-e^1=(1/2,(1-b)/(2(1+b)))$ has a negative vertical coordinate. The eigenvalues of $T$ on this mode are complex, and the coordinates of $u^\ell$ change sign along the trajectory." Delete the last sentence, or write "\Cref{fig:drbcomparison} compares the same values of $b$ on nonuniform geodesics."

### E Conic equivalence and dual error bounds

#### 418. PDF l. 1667-1668 — tex l. 5374–5376 — mineur — E.1 Cone constraints
*Règle :* §3 Exact terms, no vague wording; §4 no invented names

*Passage :*
```latex
Here $z>0$ is specified.
This is the continuous entropy convention at zero.
```
*Problème :* "specified" is vague: it means that z is fixed positive data. "the continuous entropy convention at zero" is an invented name, and "This" has no clear antecedent. The intended statement is that u ≥ 0 equals the bound u ≥ ν log(ν/z) at ν=0 with the convention 0 log 0 = 0 of Sec. sec:entropic-step.

*Correction proposée :* "Since $z=\nu_i^{\rm old}>0$ is fixed data, only $u\ge0$ remains at $\nu=0$. This is the bound $u\ge\nu\log(\nu/z)$ at $\nu=0$ with the convention $0\log0=0$ of \cref{sec:entropic-step}."

#### 419. PDF l. 1669-1670 — tex l. 5378–5379 — mineur — E.1 Cone constraints
*Règle :* §6 Detailed derivations, no skipped steps; §1 name the precise quantity

*Passage :*
```latex
Thus minimization gives $t=a(\nu,v)$ and $u=\nu\log(\nu/z)$, with the zero-density values specified above, and proves equivalence with \eqref{eq:step}.
```
*Problème :* "The objective" (line 5378) is not identified: it is the objective of (eq:conic). The equivalence with (eq:step) needs two more steps: the entropy identity (lines 803-806), and A(ν,m)=τA(ν,v) for m=√τ v. Together they give the objective value M(H_τ−1) of line 819. The text omits both steps.

*Correction proposée :* "The objective of \eqref{eq:conic} increases with each $t_i$ and $u_i$. Minimization over $(t,u)$ at fixed $(\nu,v)$ thus gives $t_i=a(\nu_i,v_i)$ and $u_i=\nu_i\log(\nu_i/\nu_i^{\rm old})$, with the zero-density values above. With $m=\sqrt\tau\,v$, $\A(\nu,m)=\tau\A(\nu,v)$, and the entropy identity before \eqref{eq:conic} gives the objective value $M(H_\tau(\nu,m)-1)$. Hence \eqref{eq:conic} and \eqref{eq:step} have the same minimizers."

#### 420. PDF l. 1672 — tex l. 5383–5383 — mineur — E.2 Square-completion identity
*Règle :* §1 Avoid ambiguous references ("the result")

*Passage :*
```latex
The dual formula follows by separating the primal--dual difference into nonnegative terms.
```
*Problème :* "The dual formula" does not identify what is proved: the inequalities (eq:gap) and the equality max_χ D_τ = H_τ^* of Prop. prop:gap. "separating ... into nonnegative terms" does not name the identity.

*Correction proposée :* "\Cref{prop:gap} follows from an identity that writes $H_\tau(\nu,m)-D_\tau(\chi)$ as the sum of two nonnegative terms."

#### 421. PDF l. 1673-1675 — tex l. 5385–5389 — mineur — E.2 Square-completion identity
*Règle :* §4 Define every object and acronym; standard names

*Passage :*
```latex
For two unit-mass densities $\nu$ and $w>0$, write
```
*Problème :* The acronym KL is used without its name (Kullback–Leibler divergence, or relative entropy), and this name does not appear anywhere in the manuscript.

*Correction proposée :* "For unit-mass densities $\nu$ and $w>0$, define the Kullback--Leibler divergence (relative entropy) with grid weights, $\KL_M(\nu\mid w)=\avg{\nu\log(\nu/w)}$, with $0\log0=0$."

#### 422. PDF l. 1676-1677 — tex l. 5392–5392 — mineur — E.2 Square-completion identity
*Règle :* §4 One name per object; §1 remove notation collisions

*Passage :*
```latex
Set $s=\chi+\tfrac\tau2(L\chi)^2$, $Z_\chi=\avg{e^s}$, and $w=e^s/Z_\chi$.
```
*Problème :* s(chi) and the Gibbs density w(chi) are redefined here identically to (eq:gibbs) without citing it or using its name.

*Correction proposée :* "Use $s(\chi)$ and the Gibbs density $w(\chi)$ of \eqref{eq:gibbs}, and set $Z_\chi=\avg{e^{s(\chi)}}$."

#### 423. PDF l. 1677-1679 — tex l. 5394–5401 — mineur — E.2 Square-completion identity
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
Self-adjointness of $L$ and completion of the square give
```
*Problème :* The central identity of the appendix is stated without the intermediate expansion. The derivation also uses ⟨ν⟩=1 (so E(ν)=⟨ν log ν⟩), which the text does not mention.

*Correction proposée :* Insert: "Since $\avg\nu=1$, $\E(\nu)=\avg{\nu\log\nu}$. Self-adjointness gives $\ip\chi{Lm}=\ip{L\chi}m$, and
\[\frac1{2\tau}\avg{\frac{(m+\tau\nu L\chi)^2}{\nu}}=\tau^{-1}\A(\nu,m)+\ip{L\chi}m+\frac\tau2\ip{\nu}{(L\chi)^2},\quad \KL_M(\nu\mid w)=\avg{\nu\log\nu}-\ip{s}{\nu}+\log Z_\chi.\]
Adding these two equalities, and using the zero term and \eqref{eq:dual}, gives"

#### 424. PDF l. 1683 — tex l. 5408–5414 — mineur — E.2 Square-completion identity
*Règle :* §6 Say why a step is taken; §4 no invented names

*Passage :*
```latex
At the positive minimizer, the affine first-order conditions give multipliers $\chi^*$ and $\lambda\in\R$ such that
```
*Problème :* The existence of the multipliers is asserted without citing the positivity of the minimizer (Prop. prop:positive) that makes H_tau differentiable there, and without saying why the unit-mass constraint is redundant.

*Correction proposée :* By \cref{prop:positive}, $\nu^*>0$, so $H_\tau$ is differentiable at $(\nu^*,m^*)$. Since the constraints are affine, there exist multipliers $\chi^*\in\R^M$ for $Lm=\nu-\nu^{\rm old}$ and $\lambda\in\R$ for $\avg\nu=1$ such that [display]. The unit-mass constraint follows from conservation, since $\avg{Lm}=0$ and $\avg{\nu^{\rm old}}=1$; it is kept so that $\lambda$ is determined by normalization.

#### 425. PDF l. 1690 — tex l. 5420–5423 — mineur — E.2 Square-completion identity
*Règle :* §1 Name the precise equation; avoid "the identity"

*Passage :*
```latex
For any other feasible pair, use the same optimal multiplier.
The identity gives
```
*Problème :* "The identity" and "use the same optimal multiplier" leave the reader to reconstruct the step: the square-completion identity is applied with χ=χ^*, and then D_τ(χ^*)=H_τ^* and w(χ^*)=ν^* are used.

*Correction proposée :* Apply the square-completion identity with $\chi=\chi^*$. Since $D_\tau(\chi^*)=H_\tau^*$ and $w(\chi^*)=\nu^*$, every feasible finite-action pair $(\nu,m)$ satisfies

#### 426. PDF l. 1697 — tex l. 5433–5437 — mineur — E.3 Pinsker's inequality with grid weights
*Règle :* §1 Remove a notation collision by changing a symbol; §6 say why a step holds

*Passage :*
```latex
Set $P_i=\dx\nu_i$ and $Q_i=\dx\nu_i^*$.
These are probability vectors, and each $Q_i$ is positive.
```
*Problème :* Positivity of each Q_i is asserted without the reason nu*>0 (Prop. prop:positive); the local names p, q (and P, Q) reuse symbols that denote the Fourier symbol p(k), the midpoint weight q^j, and the projector P elsewhere.

*Correction proposée :* Set $\varpi_i=\dx\nu_i$ and $\varpi_i^*=\dx\nu_i^*$. These are probability vectors, and $\varpi_i^*>0$ because $\nu^*>0$ (\cref{prop:positive}). Define $\varpi_A=\sum_{i\in A}\varpi_i$ and $\varpi_A^*=\sum_{i\in A}\varpi_i^*$ in place of $p,q$.

#### 427. PDF l. 1708 — tex l. 5459–5461 — mineur — E.3 Pinsker's inequality with grid weights
*Règle :* §6 Detailed derivations; §4 one symbol for one object

*Passage :*
```latex
For $0<p<1$, we have $f_q(q)=f_q'(q)=0$ and $f_q''(p)=1/p+1/(1-p)\ge4$.
Integration gives $f_q(p)\ge2(p-q)^2$.
Continuity includes $p=0$ and $p=1$.
```
*Problème :* p denotes both the fixed number Σ_{i∈A}P_i and the variable of f_q. "Integration" does not name the argument (Taylor's formula with integral remainder at q). The case p=0 cannot occur, since 0<q<p (line 5437); only p=1 needs the continuity argument.

*Correction proposée :* Define $f(x)=x\log(x/q)+(1-x)\log((1-x)/(1-q))$ for $0<x\le1$ (value at $x=1$ by continuity). Then $f(q)=f'(q)=0$ and $f''(x)=1/x+1/(1-x)\ge4$ for $0<x<1$. Taylor's formula with integral remainder at $q$ gives $f(x)\ge2(x-q)^2$ for $0<x<1$, and continuity of $f$ extends this to $x=1$. Since $0<q<p\le1$, this applies at $x=p$.

#### 428. PDF l. 1711 — tex l. 5465–5465 — mineur — E.4 Relative bound from dual exponents
*Règle :* §3 No vague wording; §4 one name per object

*Passage :*
```latex
For density entries too small to be resolved by \eqref{eq:pointwise}, control of the dual exponents gives a relative bound.
```
*Problème :* "too small to be resolved" is not quantified: the condition is ν_i ≤ M√(2η), below which (eq:pointwise) gives no relative accuracy. "dual exponents" is a new name for s(χ) of (eq:gibbs). The main text calls the conclusion the "two-sided density bound" (line 3080); this section calls it a "relative bound".

*Correction proposée :* For entries with $\nu_i\le M\sqrt{2\eta}$, \eqref{eq:pointwise} gives no relative accuracy. A bound on $\|s(\chi)-s(\chi^*)\|_\infty$, with $s$ from \eqref{eq:gibbs}, gives the two-sided density bound stated after \eqref{eq:gibbs}.

#### 429. PDF l. 1712 — tex l. 5466–5476 — mineur — E.4 Relative bound from dual exponents
*Règle :* §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
Suppose $\|s(\chi)-s(\chi^*)\|_\infty\le a$.
```
*Problème :* The scalar bound a clashes with the action density a(nu,v) of the same appendix; the same symbol appears at lines 3048 and 3075-3078 and must change consistently.

*Correction proposée :* Use $\epsilon_s$ for the scalar bound: $\|s(\chi)-s(\chi^*)\|_\infty\le\epsilon_s$, with bounds $e^{\pm\epsilon_s}$ and $e^{\pm2\epsilon_s}$, and the same change at lines 3075-3078.

#### 430. PDF l. 1714 — tex l. 5474–5477 — mineur — E.4 Relative bound from dual exponents
*Règle :* §1 Avoid ambiguous references; delete repetitions

*Passage :*
```latex
Dividing their bounds gives $e^{-2a}w_i(\chi)\le w_i(\chi^*)\le e^{2a}w_i(\chi)$.
```
*Problème :* "their bounds" has no clear antecedent: the entrywise bound on e^{s_i(χ^*)} is divided by the bound on Z_{χ^*}. "the relative density bound" does not point to the displayed bound after (eq:gibbs), which has no label. The last sentence repeats line 3049 and contains the vague reference "this hypothesis".

*Correction proposée :* Dividing the bound on $e^{s_i(\chi^*)}$ by the bound on $Z_{\chi^*}$ gives [display]. Since $w(\chi^*)=\nu^*$, this is the two-sided density bound stated after \eqref{eq:gibbs}. Delete the last sentence (it repeats the remark after \eqref{eq:gibbs}).

### F Dual bounds for geodesics and rounded masses

#### 431. PDF l. 1739 — tex l. 5516–5520 — MAJEUR — F.2 Interval action bounds for the IPM geodesics
*Règle :* §4 Define every object; one name per object; remove notation collisions

*Passage :*
```latex
The interval check starts from the saved positive action-evaluation path $a^j$ and the conic multiplier array $\psi^j$.
```
*Problème :* a^j is a new symbol, colliding with the action density a, for the positive path selected by alg:geo-candidates (called 'saved positive candidate densities' at line 1333); psi^j is defined only in alg:geo-ipm, which is not cited here.

*Correction proposée :* The interval check starts from the positive density path selected by \cref{alg:geo-candidates} for each IPM run, denoted $\nu_{\rm sel}^j$, and from the equality multipliers $\psi^j$ of \cref{alg:geo-ipm}. Set $\bar\nu^j=\nu_{\rm sel}^j/\avg{\nu_{\rm sel}^j}$ for every time level, including the endpoints.

#### 432. PDF l. 1747 — tex l. 5530–5530 — MAJEUR — F.2 Interval action bounds for the IPM geodesics
*Règle :* §3 Exact terms; §1 name the precise quantity

*Passage :*
```latex
The interval midpoint densities are strictly positive, so every division is defined.
```
*Problème :* In interval arithmetic, "interval midpoint" means the center of an interval. Positivity of the centers does not make interval division defined: the lower endpoints must be positive. The intended statement concerns the interval enclosures of the midpoint weights q^j=(\bar ν^j+\bar ν^{j+1})/2. As written, the argument can be read as invalid.

*Correction proposée :* The interval enclosures of the midpoint weights $\bar q_i^j=(\bar\nu_i^j+\bar\nu_i^{j+1})/2$ have positive lower endpoints, so every division by $\bar q_i^j$ in \eqref{eq:geovalue} is defined in interval arithmetic.

#### 433. PDF l. 1750-1751 — tex l. 5535–5536 — MAJEUR — F.2 Interval action bounds for the IPM geodesics
*Règle :* §1 Remove a notation collision by changing a symbol; §1 name the precise quantity

*Passage :*
```latex
If $[a_i,b_i]$ encloses each component of an interior dual coefficient, then
$[\min_i a_i,\min_i b_i]$ encloses its minimum.
```
*Problème :* In the same subsection, a^j_i is an entry of the density path (line 5516), so a_i reads as an entry of that path. b is the DR parameter (eq:b). "an interior dual coefficient" is not named: it is Θ^j of (eq:geodual).

*Correction proposée :* If $[\underline\Theta_i^j,\overline\Theta_i^j]$ encloses $\Theta_i^j$ for each $i$, then $[\min_i\underline\Theta_i^j,\min_i\overline\Theta_i^j]$ encloses $\min_i\Theta_i^j$ in \eqref{eq:geodual}.

#### 434. PDF l. 1769-1771 — tex l. 5565–5570 — MAJEUR — F.3 Rounded input mass
*Règle :* §4 define every object before using it; §1 name the precise quantity; §6 no skipped steps

*Passage :*
```latex
If interval arithmetic bounds the gap by $\eta$, Pinsker's inequality for $\nu/a$ and $\nu^*/a$ gives
```
*Problème :* (eq:step), H_τ^*, J_τ, ν^* and Proposition prop:gap are defined only for ν^old∈P_M^+ and ν∈P_M (lines 398-405, 841-864). For an input of mass a≠1, 'the gap' (which primal value minus which dual value), ν^* and η are not defined. The step from the gap bound to Pinsker's inequality (J-J^* ≥ a·KL_M(ν/a|ν^*/a), which produces the factor a in √(2aη)) is also not shown. The reader cannot check the bound.

*Correction proposée :* Let $(\nu_a^*,m_a^*)$ minimize $H_\tau$ subject to $Lm=\nu-\nu^{\rm old}$ for the supplied input, and let $J_{\tau,a}(\nu)$ be the reduced objective of a density of mass $a$. Suppose interval arithmetic gives $J_{\tau,a}(\nu)-D_{\tau,a}(\chi)\le\eta$. The identity of \cref{app:gap}, written with $\nu=a\mu$, gives $J_{\tau,a}(\nu)-J_{\tau,a}(\nu_a^*)\ge a\,\KL_M(\nu/a\mid\nu_a^*/a)$, and \cref{app:pinsker} then gives $\normone{\nu-\nu_a^*}\le\sqrt{2a\eta}$. Replace $\nu^*$ by $\nu_a^*$ in the next display.

#### 435. PDF l. 1836-1838 — tex l. 5684–5696 — MAJEUR — F.6 Nonnegative momentum: feasibility and dual bound
*Règle :* §4 (one symbol for one object; different objects, different symbols); §1 notation collision

*Passage :*
```latex
If $0<D_-\le E_{M,N}\le V_-$ and $D_+\le E^+_{M,N}\le V_+$, then
```
*Problème :* Line 5684 defines V_+ as the exact action Σ_j h^{-1}A(q^j,m_+^j) of a path, and line 5692 reuses V_+ for a computed interval endpoint. The subscript '-' in D_-, V_- labels the signed problem, two lines after s_- denotes the negative part. Appendix F.2 calls the same kind of endpoints V_up and D_lo. The reader cannot tell whether the ratio enclosure uses exact values or interval endpoints.

*Correction proposée :* Let $D_{\rm lo},V_{\rm up}$ be the interval endpoints for $E_{M,N}$ from \cref{app:geointerval}, and $D^+_{\rm lo},V^+_{\rm up}$ the corresponding endpoints for $E^+_{M,N}$. If $D_{\rm lo}>0$, then $D^+_{\rm lo}/V_{\rm up}\le E^+_{M,N}/E_{M,N}\le V^+_{\rm up}/D_{\rm lo}$.

#### 436. PDF l. 1718 — tex l. 5479–5479 — mineur
*Règle :* writing-rules.md §5 Headings ('each naming its subject')

*Passage :*
```latex
\section{Dual bounds for geodesics and rounded masses}
```
*Problème :* The heading does not cover F.4 (sign transitions and vanishing density, Lemma F.1) or F.5 (action minimization at fixed momentum). These are not dual bounds, so a reader looking for Lemma F.1 cannot find it from the table of contents.

*Correction proposée :* Rename the appendix, for example 'Dual bounds, rounded masses and sign transitions', or move F.4-F.5 (sign transitions, fixed-momentum minimization) to a separate appendix titled accordingly.

#### 437. PDF l. 1722 — tex l. 5487–5488 — mineur — F.1 Geodesic dual bound
*Règle :* §4 Define every object before use; §1 name the precise quantity

*Passage :*
```latex
The vector $\Theta^j$ is the coefficient of the interior density $\nu^j$ in the reduced Lagrangian.
A lower bound for \eqref{eq:geodesic} is
```
*Problème :* "the reduced Lagrangian" is used before it is defined, in the proof that follows (lines 5497-5503). "A lower bound for (eq:geodesic)" does not state the inequality: D_G(χ) ≤ E_{M,N} for every χ.

*Correction proposée :* For every $\chi$, the function \eqref{eq:geodual} satisfies $D_G(\chi)\le E_{M,N}$. [Move the sentence on $\Theta^j$ after the proof:] After minimization over the momenta, $\Theta^j$ is the coefficient of $\nu^j$ in the Lagrangian.

#### 438. PDF l. 1727 — tex l. 5497–5505 — mineur — F.1 Geodesic dual bound
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
For fixed $q^j$, minimization over $m^j$ gives $-h\avg{q^j(L\chi^j)^2}/2$.
```
*Problème :* The weak-duality step is missing. The added sum vanishes on feasible paths, so the action equals the Lagrangian there, and the infimum of the Lagrangian over all m^j and ν^j∈P_M is at most E_{M,N}. The text also does not say which expression is minimized over m^j, or where the minimum is attained.

*Correction proposée :* The added sum vanishes on every feasible path, so the infimum of the Lagrangian over all $m^j$ and all $\nu^j\in\mathcal P_M$ is at most $E_{M,N}$. By self-adjointness, $\ip{\chi^j}{Lm^j}=\ip{L\chi^j}{m^j}$. For fixed $q^j$, the minimum over $m^j$ of the $m^j$-dependent terms is $-\tfrac h2\avg{q^j(L\chi^j)^2}$, attained at $m^j=-hq^jL\chi^j$.

#### 439. PDF l. 1735-1736 — tex l. 5507–5513 — mineur — F.1 Geodesic dual bound
*Règle :* §1 Connected argument, no asides; §1 name the precise quantity

*Passage :*
```latex
The zero counts use the DR proximal arrays $X^\ell$ before mass normalization or addition of positive density.
The solver-comparison gaps in \cref{sec:geocompare} are floating-point estimates.
```
*Problème :* The sentence on zero counts does not concern the upper bound and repeats lines 999-1001; 'solver-comparison gaps' is a second name for the gap defined in sec:geocompare.

*Correction proposée :* Delete 'The zero counts use the DR proximal arrays $X^\ell$ before mass normalization or addition of positive density.' and write: 'The gaps $\eta(V)$ of \cref{sec:geocompare} are floating-point estimates.'

#### 440. PDF l. 1741-1743 — tex l. 5517–5521 — mineur — F.2 Interval action bounds for the IPM geodesics
*Règle :* §3 Exact terms, no unexplained jargon; §4 no invented names

*Passage :*
```latex
This defines the precise endpoint data of the certified grid problem and enforces unit mass in exact arithmetic.
All entries of $a^j$ in the checked archives are positive.
No further density floor is introduced.
```
*Problème :* 'the precise endpoint data of the certified grid problem', 'the checked archives' and 'density floor' are undefined; the text does not say that the certified endpoints can differ from the prescribed ones by the rounding of the stored arrays.

*Correction proposée :* The certified problem is \eqref{eq:geodesic} with the unit-mass endpoints $\bar\nu^0,\bar\nu^N$, which can differ from the prescribed endpoints by the rounding of the stored arrays; this normalization gives unit mass in exact arithmetic. All entries of $\nu_{\rm sel}^j$ for the runs of \cref{tab:ipmvalidation} are positive, so no positive lower bound is imposed on $\bar\nu$.

#### 441. PDF l. 1744 — tex l. 5523–5527 — mineur — F.2 Interval action bounds for the IPM geodesics
*Règle :* §3 Register; §4 one name per object; §1 remove notation collisions

*Passage :*
```latex
For odd $M$, the paper's inverse Laplacian is the circulant matrix
```
*Problème :* "the paper's inverse Laplacian" is informal and introduces a second name for the operator \mathcal C. Sec. sec:grid-notation defines \mathcal C by its symbol 1/p(k), and the symbol table (line 457) calls it the inverse of L on mean-zero vectors. The column index ℓ in \C_{iℓ} is the DR iteration index elsewhere.

*Correction proposée :* For odd $M$, the operator $\C$ of \cref{sec:grid-notation} (symbol $1/p(k)$ for $k\ne0$, zero for $k=0$) is the circulant matrix $\C_{ii'}=-\frac2M\sum_{k=1}^{(M-1)/2}\frac{\cos(2\pi k(i-i')/M)}{4\pi^2k^2}$.

#### 442. PDF l. 1749 — tex l. 5532–5534 — mineur — F.2 Interval action bounds for the IPM geodesics
*Règle :* §3 No vague wording; §6 say why a step is taken

*Passage :*
```latex
The archived multiplier uses the opposite operator sign.
```
*Problème :* 'The archived multiplier uses the opposite operator sign' does not say which equation or sign convention; the IPM equality rows are written with C and xi^j=-m^j/h, not with L m^j=nu^{j+1}-nu^j.

*Correction proposée :* The equality rows of \cref{alg:geo-ipm} are $\xi^j+\C(\nu^{j+1}-\nu^j)/h-c^j\one=0$ with $\xi^j=-m^j/h$, so their multiplier $\psi^j$ is not directly the multiplier of $Lm^j=\nu^{j+1}-\nu^j$ used in \eqref{eq:geodual}. The conversion below, $\chi^j=-\C\psi^j$ after centering, makes $\chi^j$ a multiplier for \eqref{eq:geodual}.

#### 443. PDF l. 1752 — tex l. 5537–5537 — mineur — F.2 Interval action bounds for the IPM geodesics
*Règle :* §4 One name per object; §3 exact terms

*Passage :*
```latex
This operation retains the nonsmooth minimum in the analytic dual; no smoothing or dual optimization is needed.
```
*Problème :* "the analytic dual" is a second name for D_G of (eq:geodual), which App. F.1 calls the geodesic dual bound. "retains" does not say what is computed.

*Correction proposée :* Hence the term $\min_i\Theta_i^j$ of $D_G(\chi)$ in \eqref{eq:geodual} is enclosed exactly as defined for the given $\chi$; it is not replaced by a smooth approximation, and $\chi$ is not optimized further.

#### 444. PDF l. 1761 — tex l. 5548–5576 — mineur — F.3 Rounded input mass
*Règle :* §1 Base style (remove a notation collision by changing a symbol); §4 different objects, different symbols

*Passage :*
```latex
Suppose the exact quadrature mass of the supplied input is $a=\avg{\nu^{\rm old}}>0$.
```
*Problème :* In Appendix F.4 the letter a denotes the input mass, while a(q,m) denotes the action density in (eq:perspective) and in Appendix F.5 (line 5652). One symbol names two objects.

*Correction proposée :* Rename the mass, e.g. $\varsigma=\avg{\nu^{\rm old}}$ and $D_{\tau,\varsigma}$ (also in eq:dualmass and Algorithm alg:jko-interval). Leave the local interval endpoints unchanged.

#### 445. PDF l. 1761-1768 — tex l. 5549–5563 — mineur — F.3 Rounded input mass
*Règle :* §6 Mathematics (detailed derivations, no skipped steps); §1 (short sentences must keep the reasoning)

*Passage :*
```latex
Indeed, write $\nu=a\mu$ with $\avg\mu=1$.
```
*Problème :* The derivation of (eq:dualmass) does not give the reason for the mass of feasible successors (the mean of Lm vanishes) nor the identity min over mu of {<mu log mu> - <s,mu>} = -log<e^s>, and it does not say that the formula reduces to (eq:dual) for a=1.

*Correction proposée :* Every feasible successor has mass $a$, because $\avg{Lm}=0$. Write $\nu=a\mu$ with $\avg\mu=1$; then [display]. Since $\min_{\mu\in\mathcal P_M}\{\avg{\mu\log\mu}-\ip{s(\chi)}\mu\}=-\log\avg{e^{s(\chi)}}$, minimization over $\mu$ gives \eqref{eq:dualmass}, which equals \eqref{eq:dual} for $a=1$.

#### 446. PDF l. 1762 — tex l. 5550–5550 — mineur — F.3 Rounded input mass
*Règle :* §3 Register and wording (no hedge without a number)

*Passage :*
```latex
The input is stored in floating-point arithmetic, so this exact mass can differ slightly from its intended value one.
```
*Problème :* 'can differ slightly from its intended value one' gives no size for |a-1|, although the necessity of the correction depends on it.

*Correction proposée :* Replace by 'Because $\nu^{\rm old}$ is stored in binary64 arithmetic, its exact quadrature mass $a$ can differ from one by rounding error; the recorded maximum of $|a-1|$ is [value from the archive].' If no value is available, write 'can differ from one'.

#### 447. PDF l. 1769-1773 — tex l. 5565–5576 — mineur — F.3 Rounded input mass
*Règle :* §1 notation collision; §4 different objects, different symbols

*Passage :*
```latex
For a positive candidate $\widehat\nu$, use $\nu=a\widehat\nu/\avg{\widehat\nu}$.
```
*Problème :* The hat denotes Fourier coefficients (\widehat{\Delta\nu}_k, \widehat w_{M,k}), yet \widehat\nu in Appendix F.4 is a physical-space candidate density.

*Correction proposée :* Write the candidate as $\nu^{\rm cand}$ (also in Algorithm alg:jko-interval where it appears) and keep the hat for Fourier coefficients.

#### 448. PDF l. 1772 — tex l. 5571–5572 — mineur — F.3 Rounded input mass
*Règle :* §1 (short sentences must keep the reasoning); §6 (say why a step is taken)

*Passage :*
```latex
All entries of $\widehat\nu$ have the same sign, so
```
*Problème :* The entries of \widehat ν are positive by assumption, so stating this adds nothing. The fact the identity needs is that \widehat ν-ν=(1-a/<\widehat ν>)\widehat ν is a scalar multiple of a positive vector, so its entries have one sign. This step is not stated.

*Correction proposée :* Since $\widehat\nu-\nu=(1-a/\avg{\widehat\nu})\widehat\nu$ and $\widehat\nu>0$, we have $\normone{\widehat\nu-\nu}=|1-a/\avg{\widehat\nu}|\,\avg{\widehat\nu}=|\avg{\widehat\nu}-a|$.

#### 449. PDF l. 1774 — tex l. 5578–5578 — mineur — F.3 Rounded input mass
*Règle :* §1 (write the relation behind a comparison); §3 (no vague wording)

*Passage :*
```latex
The mass correction cannot be omitted at a precision comparable to the input mass error.
```
*Problème :* 'At a precision comparable to the input mass error' does not say which quantities are compared (η and |a-1|), or what fails when the correction is omitted.

*Correction proposée :* Without the correction, a candidate of mass one is infeasible for $\nu^{\rm old}$, and for a fixed $\chi$, $D_{\tau,a}(\chi)-D_\tau(\chi)=1-a+a\log a-(a-1)\log\avg{e^{s(\chi)}}$, whose first-order term in $a-1$ is $-(a-1)\log\avg{e^{s(\chi)}}$. The correction therefore matters whenever $\eta$ is not large compared with $|a-1|\,|\log\avg{e^{s(\chi)}}|$.

#### 450. PDF l. 1790-1795 — tex l. 5611–5620 — mineur — F.4 Sign transitions and vanishing density
*Règle :* §6 (detailed derivations, say why a step is taken); §4 (define every object)

*Passage :*
```latex
Let $w_M$ be the trigonometric interpolant of $m^j/h$.
```
*Problème :* 'positivity and unit mass imply |hat Delta nu_k| <= ||Delta nu||_1 <= 2' attributes to positivity an inequality that holds for every vector; the hypothesis is nonnegativity, used only in the second inequality together with unit mass.

*Correction proposée :* Here $\widehat{\Delta\nu}_k=M^{-1}\sum_i\Delta\nu_i e^{-2\pi\mathrm i ki/M}$, so $|\widehat{\Delta\nu}_k|\le\normone{\Delta\nu}$ for every $k$; nonnegativity and unit mass of $\nu^j,\nu^{j+1}$ give $\normone{\Delta\nu}\le2$.

#### 451. PDF l. 1803-1805 — tex l. 5639–5640 — mineur — F.4 Sign transitions and vanishing density
*Règle :* §3 (no vague wording or hedges: 'degenerates', 'such as'); §8 (consistency between sections)

*Passage :*
```latex
This estimate degenerates when $h\to0$.
```
*Problème :* 'Degenerates' does not say what happens to the bound. 'A refinement relation such as Mh²→∞' presents an exact condition as one example: the adjacent-node bound tends to zero if and only if Mh²→∞. The main text (line 1870) writes the same condition as h√M→∞, so one condition appears in two forms.

*Correction proposée :* At fixed $M$, the bound $1/(c_\kappa\sqrt{3M}\,h)$ tends to infinity as $h\to0$. Under simultaneous refinement it tends to zero if and only if $h\sqrt M\to\infty$. A momentum estimate uniform in $h$ would remove this requirement.

#### 452. PDF l. 1821-1824 — tex l. 5669–5671 — mineur — F.6 Nonnegative momentum: feasibility and dual bound
*Règle :* §1 Do not restate; every sentence supports the argument; §3 Concise, exact terms

*Passage :*
```latex
At least one entry of this least-action momentum is zero in each cell. ... Hence strict positivity of momentum would exclude a minimizer.
```
*Problème :* The zero entry of the least-action nonnegative momentum follows directly from c=-min_i v_{0,i}^j (l.5667); l.5670-5671 prove it again by a perturbation argument and end with the vague statement that strict positivity 'would exclude a minimizer'.

*Correction proposée :* Replace lines 5669-5671 with: 'With $c=-\min_i v_{0,i}^j$, the entry of the least-action nonnegative momentum at an index attaining $\min_i v_{0,i}^j$ is zero, so every cell has a zero entry.'

#### 453. PDF l. 1833-1836 — tex l. 5689–5691 — mineur — F.6 Nonnegative momentum: feasibility and dual bound
*Règle :* §1 (name the precise quantity; do not restate); AGENTS.md style: remove sentences that merely restate

*Passage :*
```latex
Thus the computed upper and lower endpoints bound the same normalized discrete problem.
```
*Problème :* The sentence 'the computed upper and lower endpoints bound the same normalized discrete problem' does not name the quantity bounded (E_{M,N} and E^+_{M,N} with the endpoint normalization of app:geointerval) and 'Thus' does not follow from the two enclosure rules.

*Correction proposée :* Replace by: 'The upper endpoint of the enclosure of $V_+$ and the lower endpoint of the enclosure of $D_G^+(\chi)$ then bound $E^+_{M,N}$, for the endpoint data normalized as in \cref{app:geointerval}.'

#### 454. PDF l. 1842-1844 — tex l. 5701–5702 — mineur — F.6 Nonnegative momentum: feasibility and dual bound
*Règle :* §3 (no unexplained jargon); §1 (name the precise quantity)

*Passage :*
```latex
The IPM runs use QDLDL and stopping tolerances $10^{-11}$.
```
*Problème :* 'stopping tolerances 10^-11' does not say which tolerances (feasibility, absolute gap, relative gap), and 'the finer signed run' does not identify the grid.

*Correction proposée :* The IPM runs use QDLDL, with Clarabel's feasibility, absolute-gap and relative-gap tolerances set to $10^{-11}$. For the nonnegative-momentum runs and the signed run with $M=\dots$, $N=\dots$ [grid of tab:positive-cost], equilibration is enabled, static regularization is $10^{-7}$, and iterative refinement uses absolute and relative tolerances $10^{-14}$ with at most 50 steps. [Check each tolerance assignment against the archive.]

### G Rescaling near an isolated minimum

#### 455. PDF l. 1847 — tex l. 5707–5707 — mineur
*Règle :* AGENTS.md style: explain where each nontrivial assumption comes from / state assumptions; §3 vague wording

*Passage :*
```latex
Suppose $\rho$ is positive and has the derivatives in \eqref{eq:dlss}.
```
*Problème :* The main text (line 2965) says that this appendix 'states the regularity assumptions', but 'has the derivatives in (5)' does not state them: which derivatives, what continuity, on which domain.

*Correction proposée :* Let $\rho$ be a positive classical solution of \eqref{eq:dlss}: $\rho$ is continuously differentiable in $t$ and four times continuously differentiable in $x$, so that every term of \eqref{eq:dlss} is defined and continuous.

#### 456. PDF l. 1854-1856 — tex l. 5725–5725 — mineur
*Règle :* §4 (standard names only, no invented names)

*Passage :*
```latex
This homogeneity justifies the unit-mass normalization and subsequent amplitude recovery used in the rescaled computations of \cref{sec:inner}.
```
*Problème :* 'Amplitude recovery' is not defined. Section sec:inner (line 2999) describes the operation as multiplying the computed densities by the initial mass.

*Correction proposée :* This homogeneity justifies normalizing the initial profile to unit mass before the solve and multiplying the computed densities by the initial mass afterwards (\cref{sec:inner}).

### H Numerical conventions and source records

#### 457. PDF l. 1889-1891 — tex l. 5768–5769 — MAJEUR — H.2 Specified Fourier operator
*Règle :* §8 (consistency between sections); AGENTS.md: attach numerical claims to the operator convention

*Passage :*
```latex
The geodesic certificates in \cref{app:geointerval} use the exact Fourier symbol, whereas the entropic certificates use the supplied rounded symbol.
```
*Problème :* Not every entropic certificate uses the rounded reference symbol. The caption of tab:common-entropic (line 2586) uses 'the binary64 Fourier symbol specified in the archive', and Section sec:merged-refinement (line 3685) uses the binary64 symbol -(2πk)². The blanket statement assigns the wrong operator to these certificates. 'Each certificate therefore identifies its operator' does not follow from the first sentence, and does not say where the identification is recorded.

*Correction proposée :* Replace both sentences by a per-table list: 'The geodesic certificates of \cref{app:geointerval,app:positive-dual} use the exact symbol $p$. The entropic certificates of [tables] use $p_{\rm round}$; those of \cref{tab:common-entropic} and \cref{sec:merged-refinement} use the binary64 symbol $-(2\pi k)^2$ of their archives.' Check each assignment against the archives.

#### 458. PDF l. Table 40 caption, pdf.txt line 5166 (author lineno about 1892) — tex l. 5781–5781 — MAJEUR — H.2 Specified Fourier operator
*Règle :* §1 notation collision; §4 different objects, different symbols

*Passage :*
```latex
The second compares the reference $p=16$ entropic trajectory with a recomputation using double-precision frequencies, at the same saved times.
```
*Problème :* In this caption p(k) is the Fourier symbol and p=16 is the exponent of (eq:flowdata). The defaults table (line 5964) repeats 'p=16' next to Algorithms I.2 and I.4, which use p(k). Algorithm I.1 uses p for a third object, the vector Δx·a^j of node masses (5983-5991).

*Correction proposée :* Write 'the reference entropic trajectory with exponent 16 in \eqref{eq:flowdata}' in this caption and in the defaults table (replace $p=16$ by 'exponent 16'); in Algorithm I.1 rename the mass vector, e.g. $u=\dx\,y_\nu^j$ with $u_{(1)}\ge\dots\ge u_{(M)}$ and $u_i^+$.

#### 459. PDF l. 1870-1877 — tex l. 5748–5754 — mineur — H.1 Multiplier scaling and acceptance
*Règle :* §5 Algorithms in pseudocode (do not replace the procedure by a prose summary); §3 (no vague wording)

*Passage :*
```latex
If necessary, the implementation uses an equivalent scaling or a different linear-system backend.
```
*Problème :* The paragraph is a prose summary of Algorithm alg:jko-robust (lines 6368-6396) and does not cite it. 'Borderline gaps', 'If necessary', 'an equivalent scaling', 'a different linear-system backend' and 'an equivalent formulation' do not state the conditions, or the variants listed in tab:ipm-fallback. 'The gap calculation outside the solver' does not name the gap.

*Correction proposée :* Replace lines 5749-5754 by: 'Acceptance follows \cref{alg:jko-robust}. With the floating-point gap $g=J_\tau(\nu)-D_\tau(\chi)$, a step is accepted if $g\le10^{-14}$, or if $10^{-14}<g\le10^{-12}$ and its interval upper gap bound is at most $10^{-14}$. \Cref{tab:ipm-fallback} lists the solver variants tried after a rejection, and the selection between two accepted candidates.'

#### 460. PDF l. 1878-1879 — tex l. 5756–5757 — mineur — H.1 Multiplier scaling and acceptance
*Règle :* §1 (name the precise quantity; avoid ambiguous references); §3

*Passage :*
```latex
The interval-validated baseline and contrast tests include each retained step.
```
*Problème :* 'The interval-validated baseline and contrast tests' and 'the larger minimum-density surveys' do not identify the tables, and 'include each retained step' does not say that each step has an interval gap bound.

*Correction proposée :* Name the tables: 'Every retained step in \cref{tab:baseline-validation,tab:flowcontrast} has an interval gap bound. The minimum-density surveys of [list their tables, e.g. \cref{tab:isolatedsurvey,tab:dip}] use the floating-point acceptance of \cref{alg:jko-robust} unless an interval check is stated.' Verify the lists against the tables.

#### 461. PDF l. 1880 — tex l. 5758–5758 — mineur — H.1 Multiplier scaling and acceptance
*Règle :* §1 notation collision; §4 different objects, different symbols

*Passage :*
```latex
The comparison of $\nu$ with the Gibbs density $w(\chi)$ from \eqref{eq:gibbs} checks relative agreement at the smallest entries.
```
*Problème :* The letter w denotes both the momentum rate w_M (Lemma F.1, F.5) and the Gibbs density w(chi) of (eq:gibbs) used in line 5758.

*Correction proposée :* Rename the Gibbs density, e.g. $\nu_G(\chi)$ (in eq:gibbs, app:gap and line 5758), and keep $w$ for the momentum rate $m/h$.

#### 462. PDF l. 1884-1888 — tex l. 5762–5766 — mineur — H.2 Specified Fourier operator
*Règle :* §4 (one stable term per object; no two names for one object); AGENTS.md style: remove sentences that restate

*Passage :*
```latex
The legacy reference code first forms $2\pi k$ in single precision, then converts it to double precision.
```
*Problème :* The text gives one rounded operator six names: 'legacy reference code' (5763), 'legacy outputs' and 'supplied rounded symbol' (5765, 5768), 'legacy Fourier operator' and p_round (Table 40), 'reference implementation' and 'one specified rounded operator' (5920-5922), and 'reference rounded Fourier operator' (2934). The exact symbol is called 'exact mathematical symbol', 'ideal Fourier operator' and 'exact Fourier symbol'. Precision is written 'single/double precision' here and 'float32/float64' at line 5920. Line 5762 restates the definition of p(k) from line 310.

*Correction proposée :* Define once: 'The reference code uses the rounded symbol $p_{\rm round}(k)$: it forms $2\pi k$ in binary32, converts it to binary64 and squares it in binary64.' Then use $p_{\rm round}$ and 'the exact symbol $p$' consistently in Appendices H.2 and I.2, and use binary32/binary64 throughout.

#### 463. PDF l. Table 40 caption, pdf.txt line 5166-5170 — tex l. 5781–5781 — mineur — H.2 Specified Fourier operator
*Règle :* §7 (captions say what each entry records); §3 (vague wording)

*Passage :*
```latex
These floating-point checks do not enlarge the interval certificates, which concern their specified operator.
```
*Problème :* The caption of Table 40 describes the second row in words only (no formula for the maximum difference, no reference to the trajectory settings), and 'do not enlarge the interval certificates' is vague.

*Correction proposée :* Second row: the maximum over the saved times $t_k$ of $\|\nu^k-\tilde\nu^k\|_{1,M}$, where $\nu^k$ is the entropic trajectory computed with $p_{\rm round}$ and $\tilde\nu^k$ the same trajectory computed with binary64 frequencies (data \eqref{eq:flowdata}, exponent 16, with the $M$, $\varepsilon$ and time grid of the table that uses this trajectory; give them or cite it). These floating-point differences are not included in the interval certificates, which concern $p_{\rm round}$.

#### 464. PDF l. 1899-1900 — tex l. 5787–5790 — mineur — H.3 Source records
*Règle :* §1 (delete editorial history)

*Passage :*
```latex
The remaining records below document the earlier runs; their arrays and timings were not overwritten.
```
*Problème :* 'Revision package', 'revised numerical tables', 'earlier runs' and 'were not overwritten' describe the history of the manuscript, not the experiments.

*Correction proposée :* The directory \nolinkurl{paper/dr-ipm-evidence/revision-20261026/} contains the proximal routines and all candidates used in \cref{tab:checked-prox,tab:spectralchecks,tab:common-entropic}; its script \nolinkurl{make_revision_tables.py} generates these tables. The records below give the arrays of the other experiments.

#### 465. PDF l. 1901-1905 — tex l. 5792–5797 — mineur — H.3 Source records
*Règle :* §1 (every sentence supports nearby content; delete announcements); §5 (announce the role of each paragraph; no detours)

*Passage :*
```latex
The following records identify the source arrays and validation scripts for the reported experiments.
```
*Problème :* Two consecutive lead-in sentences announce the same list, and the remark on companion notes, which is unrelated to the list, sits between them.

*Correction proposée :* Delete the sentence at line 5792, move Remark H.1 (companion notes) after the list or to the end of the appendix, and keep one lead-in: 'The saved arrays of the other experiments are:'.

#### 466. PDF l. 1906-1931 — tex l. 5799–5831 — mineur — H.3 Source records
*Règle :* §1 (name the precise quantity; avoid ambiguous references)

*Passage :*
```latex
saved proximal outputs for the zero counts and geodesic figure.
```
*Problème :* Several items of the record list describe their file by a generic label ('geodesic figure', 'saved baseline flow curves', 'timing records', 'time-refinement records', 'records for the rescaled minimum-density study', 'the shared dual reference values', 'the density profiles', 'Its IPM points') instead of the table or figure it supplies.

*Correction proposée :* For each such item, replace the generic label by a \cref to the table or figure it supplies (for example 'timings of \cref{tab:timing,fig:flowcost}' for jko_timing.json, 'curves of \cref{fig:flowprofiles}' for jko_flows_M128.npz, 'The IPM points of \cref{fig:geocompare}'); check each mapping against the scripts before writing it.

#### 467. PDF l. 1926-1927 — tex l. 5826–5828 — mineur — H.3 Source records
*Règle :* §7 (precise test descriptions); §1 (name the precise reference)

*Passage :*
```latex
The flow cost comparison selects five repeats per method from \nolinkurl{jko_timing.json}.
```
*Problème :* Line 5826-5827 does not say which five repeats are used, does not cite the table and figure they feed, and 'no separate validation' does not say what is omitted.

*Correction proposée :* The timings of \cref{tab:timing,fig:flowcost} are the five alternating runs per method recorded in \nolinkurl{jko_timing.json}. They use one thread and the baseline data \eqref{eq:flowdata}, and the timed runs exclude the separate validation computations.

#### 468. PDF l. 1932-1934 — tex l. 5835–5837 — mineur — H.3 Source records
*Règle :* §1 (name the precise quantity); §6 (say why a step is taken)

*Passage :*
```latex
At $\beta=10^6$, convert the stored array by $m=-\texttt{x\_m}/1000$ before use in \eqref{eq:kappa}.
```
*Problème :* 'The opposite sign convention for L' and 'the selected files also store scaled momentum' do not state the relation between the stored array and m. The conversion is given only for β=10^6, and 'the selected files' is ambiguous.

*Correction proposée :* The saved DR arrays listed above store $\texttt{x\_m}=-\sqrt\beta\,m$: the DR code uses the opposite sign of $L$ and stores the scaled momentum $\sqrt\beta\,m$. Convert by $m=-\texttt{x\_m}/\sqrt\beta$ (that is, $m=-\texttt{x\_m}/1000$ at $\beta=10^6$) before use in \eqref{eq:kappa}.

#### 469. PDF l. 1938-1947 — tex l. 5844–5850 — mineur — H.3 Source records
*Règle :* §3 (no unexplained jargon); §4 (define every object); §7 (precise test descriptions)

*Passage :*
```latex
Each plotted parameter value corresponds to one independent run from the linear interpolation.
```
*Problème :* Lines 5844-5850 use undefined shorthand: 'normalization changes', 'raw constraint defects', 'transition values', and 'one independent run from the linear interpolation'.

*Correction proposée :* Write 'the largest change of a density entry under the mass normalization of the action-evaluation path (\cref{tab:...} caption)', 'the residuals of the constraints recomputed from the raw density and momentum arrays', 'the values of the diffusivity at the transition nodes of \cref{fig:diffusivityobservation}', and 'one run started from the linear interpolation of the endpoint densities'. Keep the warm-up sentence.

#### 470. PDF l. 1949 (glossary table, pdf.txt line 5251) — tex l. 5862–5862 — mineur — H.4 Technical terms
*Règle :* AGENTS.md style: avoid unnecessary elementary definitions; §1 name the precise equation

*Passage :*
```latex
Feasible pair or path & Variables that satisfy the stated constraints.
```
*Problème :* The glossary entry 'Feasible pair or path' defines an elementary notion in general words and refers to 'the stated constraints' and 'the action domain' without equation references.

*Correction proposée :* Delete the entry, or write: 'Feasible path: a pair $(\nu,m)$ that satisfies the constraints of \eqref{eq:geodesic}; the action is finite only on the action domain defined there.'

#### 471. PDF l. not found (Technical terms, after line 1948) — tex l. 5865–5865 — mineur — H.4 Technical terms
*Règle :* AGENTS.md style: use one stable term for each object (aussi : §4 (one stable term per object; no two names for one object))

*Passage :*
```latex
Metric projection & $P_{\mathcal S_\beta}$ in \eqref{eq:prox-projection}; its weighted form is given in \cref{app:drglobal}.
```
*Problème :* The text calls $P_{\mathcal S_\beta}$ 'affine projection' (ll. 470-2599, App. B, Algorithm I.4); the terms table calls it 'metric projection', App. C is titled 'The weighted projection in Fourier coordinates', and l. 4883 says 'constraint projection'.

*Correction proposée :* Use 'affine projection' in the Technical-terms row (ll. 5865), the title of App. C and at l. 4883.

#### 472. PDF l. 1949 (glossary table, pdf.txt line 5257) — tex l. 5867–5867 — mineur — H.4 Technical terms
*Règle :* §4 (one stable term per object; define every object); §1 (name the precise quantity)

*Passage :*
```latex
Residual & The difference between the two DR outputs, or the explicitly specified residual of a linear solve.
```
*Problème :* The entry gives no formula and omits the other residuals of this range. These are the normalized DR residual r_ℓ of sec:geodata (a norm of Y^ℓ-X^ℓ, not a difference), the unnormalized r_ℓ of Algorithm I.5, and the scalar proximal residual |g_0(q)| of Algorithm I.3.

*Correction proposée :* Replace by three entries: 'DR residual: $r_\ell$ in \cref{sec:geodata}'; 'Proximal residual: $|g_\omega(q)|$ in \cref{app:prox-error} ($g_0$ in the geodesic case)'; 'Linear-solve residual: $\|Ax-b\|$ for the linear system specified where it is used'.

### I Interactive notebooks and implementation algorithms

#### 473. PDF l. 2017-2018, 2031, Algorithms I.1 and I.3 — tex l. 5946–6032 — MAJEUR — I.3 Movies
*Règle :* §1 notation collision; §4 (one symbol for one object; different objects, different symbols) (aussi : §1 (long sentences that hide the reasoning; name the precise quantity))

*Passage :*
```latex
where $\varepsilon=10^{-12}$ is the weight of the mixture $\bar\nu^j=(1-\varepsilon)\rho^j+\varepsilon\one$ of \cref{sec:geocompare}
```
*Problème :* In consecutive subsections, ε=10^{-12} (the mixture weight, 5946) and ε=10^{-3} (the parameter of eq:flowdata, defaults table 5964) use the same symbol for two objects. Algorithm I.1 writes the same mixture weight as ϵ (\epsilon), a second symbol for one object. Algorithm I.3 uses ϵ_i for residual tolerances, and Algorithm I.5 uses ε_DR for the DR tolerance.

*Correction proposée :* Use $\epsilon_{\rm mix}=10^{-12}$ for the mixture weight in \cref{sec:geocompare}, Appendix I.3 and Algorithm I.1; keep $\varepsilon$ for \eqref{eq:flowdata}; write the residual tolerances of the proximal algorithms as $\epsilon_i^{\rm res}$.

#### 474. PDF l. 2042 and Algorithm I.5 (p. 93-94) — tex l. 6026–6122 — MAJEUR — I.5 Geodesic DR
*Règle :* §4 (different objects, different symbols); AGENTS.md style: state which solver quantity is being used

*Passage :*
```latex
Write $v=\sqrt\beta m$ and store $Z=(z_\nu,z_v,z_q)$.
```
*Problème :* In (eq:dr) and at line 530, lowercase x^ℓ, y^ℓ, z^ℓ are the scaled iterates, and uppercase X^ℓ=Q_β^{-1}x^ℓ, Y^ℓ=Q_β^{-1}y^ℓ are the physical outputs (line 5511 also uses X^ℓ for physical arrays). Algorithm I.5 uses uppercase X, Y, Z for the scaled iterates ('the norm includes all three scaled blocks'). Z also denotes the normalizing constant in Appendix G (5727). y_ν in step 7 is not defined in the algorithm.

*Correction proposée :* In Appendix I.5 and Algorithm I.5, write the scaled iterates as $x=(x_\nu,x_v,x_q)$, $y$, $z$ as in \eqref{eq:dr}: 'Compute $x_\nu=\max(z_\nu,0)$, $(x_q,x_v)=$ Algorithm I.3$(z_q,z_v)$, $y=$ Algorithm I.4$(2x-z)$; set $\Delta_{\rm DR}=y-x$ and $z\leftarrow z+\Delta_{\rm DR}$.' Define $y_\nu$ as the density block of $y$ (equivalently of $Y^\ell$, line 1033). Keep $X^\ell,Y^\ell$ for the physical outputs $Q_\beta^{-1}x^\ell$, $Q_\beta^{-1}y^\ell$ only; in step 6 write that the display arrays are $X=Q_\beta^{-1}x$.

#### 475. PDF l. Algorithm I.5, steps 3-4 (p. 93) — tex l. 6111–6116 — MAJEUR — I.5 Geodesic DR
*Règle :* §4 (one symbol for one object); AGENTS.md style: state which solver quantity is being used

*Passage :*
```latex
Set $\Delta=Y-X$, $r_\ell=\|\Delta\|_2$, and $Z\leftarrow Z+\Delta$.
```
*Problème :* In sec:geodata (line 985), r_ℓ is the normalized residual ‖Y^ℓ-X^ℓ‖_β/‖Y^0-X^0‖_β, with ℓ starting at 0. Here r_ℓ is the unnormalized norm, ℓ starts at 1, and the stopping test uses r_ℓ/r_ref, which equals r_{ℓ-1} of sec:geodata. The tolerance ε_DR and the 'Relative residual' of tab:geofineruns can be read against either definition.

*Correction proposée :* Write $\sigma_\ell=\|y-x\|_2$ for the unnormalized scaled norm, and state: 'The normalized residual of \cref{sec:geodata} at iterate $\ell-1$ is $r_{\ell-1}=\sigma_\ell/\max(\sigma_1,10^{-300})$; stop when $r_{\ell-1}\le\varepsilon_{\rm DR}$.' Make step 4 record this quantity.

#### 476. PDF l. not numbered: Algorithm I.9, step 6 (after line 2075, before line 2076; text at merged-pdf.txt l. 5906) — tex l. 6341–6343 — MAJEUR — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §1 Name the precise quantity; §6 Say why a step is taken; §4 Define every object

*Passage :*
```latex
Keep the sign with the larger dual value and record any sign reversal.
Return $g=V-D_\tau(\chi)$ with its sign, together with the conic residuals, raw mass defect, raw minimum, and scaling parameters.}
```
*Problème :* Step 6 does not say that chi is replaced by -chi when D_tau(-chi) > D_tau(chi), so g = V - D_tau(chi) can be read with the original multiplier; it does not say why both signs are evaluated; 'raw mass defect' and 'raw minimum' are not defined anywhere.

*Correction proposée :* If $D_\tau(-\chi)>D_\tau(\chi)$, replace $\chi$ by $-\chi$ and record the reversal; by \eqref{eq:gap}, $D_\tau(\chi)\le H_\tau^*$ for every $\chi$, so either sign gives a valid lower bound. Return the signed gap $g=V-D_\tau(\chi)$ computed with the retained $\chi$, the conic residuals, the scaling parameters $\sigma$ and $d$, and two raw-array quantities that must be defined here: the deviation of $\avg{\nu_{\rm raw}}$ from $\avg{\nu^{\rm old}}$ and $\min_i\nu_{{\rm raw},i}$ (define them exactly as stored by the code).

#### 477. PDF l. not numbered: Algorithm I.15, step 1 (merged.tex l. 6432) — tex l. 6432–6432 — MAJEUR — I.10 Nonnegative-diffusivity experiment
*Règle :* §1 Name the precise quantity; §4 Define every object

*Passage :*
```latex
\algstep{For DR, construct the paper's negative inverse symbol directly and store $v=\sqrt\beta m$ without the historical sign reversal.
```
*Problème :* 'The paper's negative inverse symbol' can be read either as the symbol 1/p(k) = -1/(4 pi^2 k^2) of C (negative) or as the negative of an inverse symbol; the step does not name the symbol or the sign convention.

*Correction proposée :* For DR, use the symbol $1/p(k)=-1/(4\pi^2k^2)$ of $\C$ for $k\ne0$ (zero at $k=0$) and store $v=\sqrt\beta\,m$; the sign change of the historical kernel (\cref{app:records}) is not applied.

#### 478. PDF l. 1963-1964, 1991, 2013, 2031, 2037 — tex l. 5889–6021 — mineur — I.1 Notebook interfaces and stored outputs
*Règle :* §4 (one stable term per object; define every term) (aussi : §4 (one stable term per object); §3 (exact terms))

*Passage :*
```latex
The JKO interface uses the same Fourier symbol for DR and IPM.
```
*Problème :* Appendix I uses four names for the entropic computation: 'entropic chain' (never defined), 'JKO interface', 'entropic notebook' and 'JKO IPM backend'; the main text says 'entropic step' and 'entropic trajectory'.

*Correction proposée :* Use 'entropic trajectory' for the computation and 'entropic notebook' for the software, e.g. 'The entropic notebook uses the same Fourier symbol for DR and IPM' and 'the IPM backend of the entropic notebook'. Identify the notebook file once at its first mention.

#### 479. PDF l. 1973-1974 — tex l. 5899–5899 — mineur — I.1 Notebook interfaces and stored outputs
*Règle :* §1 (delete asides); AGENTS.md research rules: do not reintroduce Newton–Krylov into this version

*Passage :*
```latex
The solver list of the panel also contains a Newton--Krylov solver, which is not used in this paper.
```
*Problème :* The sentence describes a solver that has no role in the paper.

*Correction proposée :* Delete the sentence.

#### 480. PDF l. 1986 — tex l. 5912–5912 — mineur — I.2 Common conventions and reported quantities
*Règle :* §3 (no vague wording); AGENTS.md style: remove sentences that restate

*Passage :*
```latex
All arrays of densities contain values, with probability mass $\nu_i/M$ at node $i$.
```
*Problème :* 'Contain values' is vague: it means density values, not node masses. The convention also restates line 301.

*Correction proposée :* Stored density arrays contain the density values $\nu_i$ of \cref{sec:grid-notation}; the probability mass at node $i$ is $\nu_i/M$.

#### 481. PDF l. 1987-1988, 1932, 2027-2028 — tex l. 5913–5915 — mineur — I.2 Common conventions and reported quantities
*Règle :* AGENTS.md style: remove sentences that merely restate; §1 concise; §3 formulas instead of verbal mathematics

*Passage :*
```latex
The historical DR kernel instead uses the inverse of $-\partial_{xx}$.
```
*Problème :* The range states the sign convention of the DR code three times, in three wordings: 'opposite sign convention for L' (5835), 'inverse of -∂_xx … requires a sign change' (5914-5915) and 'store the opposite momentum' (5954). None of them is written as a formula.

*Correction proposée :* State once in Appendix I.2: 'The historical DR code stores $m_{\rm code}=-m$ (scaled: $-\sqrt\beta\,m$), because it uses the inverse of $-\partial_{xx}$.' Refer to this sentence at lines 5835 and 5954.

#### 482. PDF l. 1993, 1995-1996 — tex l. 5920–5923 — mineur — I.2 Common conventions and reported quantities
*Règle :* §1 (avoid ambiguous references); §3 (no unexplained jargon)

*Passage :*
```latex
IPM receives the symbol obtained from this same inverse operator.
```
*Problème :* The sentence 'IPM receives the symbol obtained from this same inverse operator' refers to an inverse operator not mentioned before, and 'promotion' (conversion to binary64) is unexplained.

*Correction proposée :* IPM receives the same symbol as DR. The geodesic interface constructs its symbol in \texttt{run\_newton\_benchmark\_suite.py}, where the frequencies $k$ are converted to binary64 before the multiplication by $2\pi$.

#### 483. PDF l. 1996-1997 — tex l. 5924–5924 — mineur — I.2 Common conventions and reported quantities
*Règle :* §3 (no hedge without a number); §1 (write the relation behind a comparison)

*Passage :*
```latex
These conventions are recorded because a change of symbol can matter at very small error tolerances.
```
*Problème :* 'a change of symbol can matter at very small error tolerances' gives neither the size of the change nor the tolerance.

*Correction proposée :* These conventions are recorded because the float32 construction changes the symbol by a relative error up to \RoundedSymbolError{} (\cref{tab:operator-rounding}), which exceeds the DR and IPM tolerances $10^{-13}$ and $10^{-12}$ of the entropic defaults.

#### 484. PDF l. 2002-2003 — tex l. 5931–5931 — mineur — I.2 Common conventions and reported quantities
*Règle :* §3 (no vague wording); §1 (name the precise quantity)

*Passage :*
```latex
Iteration counts also retain their method-specific meaning.
```
*Problème :* The sentence does not say what one iteration is for each method, or the consequence (the counts are not comparable across methods).

*Correction proposée :* A DR iteration is one update \eqref{eq:dr}; an IPM iteration is one interior-point step of Clarabel. The counts of the two methods are therefore not comparable.

#### 485. PDF l. 2004-2007 — tex l. 5933–5935 — mineur — I.2 Common conventions and reported quantities
*Règle :* AGENTS.md style: remove sentences that merely restate; §1 concise

*Passage :*
```latex
The reformulation reduces cancellation and avoids large reciprocal weights while preserving the least-action momentum in exact arithmetic.
```
*Problème :* These three sentences repeat Algorithm I.2, step 2 ('The two formulas are algebraically identical … No positive cutoff replaces q') and the sentence after the algorithm (line 6020).

*Correction proposée :* Delete lines 5933-5935; line 6020 already states that the final objective and diffusivity use the stabilized calculation.

#### 486. PDF l. 2011-2013 — tex l. 5940–5947 — mineur — I.3 Movies
*Règle :* §8 (consistency); §4 (one stable term); §1 (ambiguous reference)

*Passage :*
```latex
All frames share their axes.
```
*Problème :* Line 5940 'All frames share their axes' contradicts the option of a separate axis for each frame (line 5947), and 'time slab' names the time cell of line 347 differently.

*Correction proposée :* Write 'By default, all frames share their axes' and 'On a geodesic, frame $j$ is the time cell $j$, at $t=(j+1/2)/N$'.

#### 487. PDF l. 2023-2025 — tex l. 5950–6062 — mineur — I.4 Shared routines and solver defaults
*Règle :* §1 (delete editorial history)

*Passage :*
```latex
The procedures below specify the current checked DR kernels and the IPM computations, including all changes to solver outputs before objective evaluation.
```
*Problème :* Lines 5950-5951 use 'current checked' and 'earlier' (revision history) to identify the routines.

*Correction proposée :* The procedures below specify the residual-checked DR proximal routines and the IPM computations, including all changes to solver outputs before objective evaluation. The remarks name the proximal routines used for the archived experiments. Only \cref{tab:checked-prox,tab:spectralchecks,tab:common-entropic} use the residual-checked routines.

#### 488. PDF l. 2031 (table, pdf.txt lines 5362-5380) — tex l. 5958–5974 — mineur — I.4 Shared routines and solver defaults
*Règle :* §4 (tables are self-explanatory); §7 (captions)

*Passage :*
```latex
Initial data & Peaked, endpoint offset $10^{-2}$ & \eqref{eq:flowdata}, $p=16$, $\varepsilon=10^{-3}$\\
```
*Problème :* The defaults table has no number and no caption, and 'endpoint offset', 'DR outer tolerance / cap', 'IPM three tolerances' and 'wrapper' are not defined in it.

*Correction proposée :* Make it a numbered table with the caption: 'Notebook defaults. Endpoint offset: the constant $10^{-2}$ added to $f$ in \cref{sec:geodata}. DR outer tolerance and cap: $\varepsilon_{\rm DR}$ and $K$ in \cref{alg:geo-dr}. IPM tolerances: the feasibility, absolute-gap and relative-gap tolerances of Clarabel. IPM time limit: the limit passed to Clarabel for one call.'

#### 489. PDF l. 2033-2034 — tex l. 5977–5977 — mineur — I.4 Shared routines and solver defaults
*Règle :* AGENTS.md style: explain where each assumption comes from; §1 (delete asides)

*Passage :*
```latex
The geodesic choice of $\beta$ keeps $\sqrt\beta h$ fixed; it is not a uniform convergence guarantee.
```
*Problème :* The sentence states that the choice of beta keeps sqrt(beta) h fixed but gives no reason for this choice, and 'it is not a uniform convergence guarantee' says what is not guaranteed without saying what is.

*Correction proposée :* The geodesic default $\beta=10^6(N/64)^2$ gives $\sqrt\beta\,h=10^3/64$ for every $N$, so that the scale $s=\sqrt\beta\,h\kappa$ takes the same value at fixed slope $\kappa=m/(hq)$. Delete 'it is not a uniform convergence guarantee', or replace it by the range of $N$ for which the iteration counts were measured. If the author has a further reason for fixing $\sqrt\beta h$, state it in this sentence.

#### 490. PDF l. 2035-2036 (Algorithm I.2, p. 91) — tex l. 5981–5989 — mineur — I.4 Shared routines and solver defaults
*Règle :* §3 (no verbs giving intentions to objects); §6 (say why a step is taken); §4 (no invented names)

*Passage :*
```latex
The code protects the active count by replacing it with $\max(k_*,1)$.
```
*Problème :* 'Protects' personifies the code. Since k=1 always satisfies p_(1)-(p_(1)-1)/1=1>0, k_*≥1 in exact arithmetic, so the guard addresses rounding only, which the text does not say. Step 1 computes the Euclidean projection onto the probability simplex (ρ^j of line 1035) but does not name it. 'Interior affine density rows a^j' is an invented name for the density block y_ν^j of the projected output, to which Algorithm I.5 applies this procedure.

*Correction proposée :* Input: 'the interior density rows $y_\nu^j$ of the projected output, fixed unit-mass endpoints, and $\epsilon=10^{-12}$'. Step 1: 'Compute the Euclidean projection of $u=\dx\,y_\nu^j$ onto the probability simplex: sort its entries as $u_{(1)}\ge\cdots\ge u_{(M)}$ and compute $k_*,\theta$ as above. The index $k=1$ satisfies the inequality, so $k_*\ge1$ in exact arithmetic; the code also replaces $k_*$ by $\max(k_*,1)$ to guard against rounding.'

#### 491. PDF l. 2036-2038 (Algorithm I.2, p. 91) — tex l. 5998–6002 — mineur — I.4 Shared routines and solver defaults
*Règle :* §4 (no invented names; one symbol for one object)

*Passage :*
```latex
\alginput{a geodesic path or an entropic pair $(\nu^{\rm old},\nu)$, the specified operator, and a choice of reciprocal-weight arithmetic.}
```
*Problème :* The input 'a choice of reciprocal-weight arithmetic' is an invented phrase for the choice between the direct and the stabilized formula of step 2. The vector C d is called v_0 in Section 3 (line 846, 953) but v here, while v denotes sqrt(beta) m in Appendix I.5.

*Correction proposée :* Input: '..., the specified operator, and the choice between the direct and the stabilized formula of step 2.' Step 1: 'Compute $v_0=\C d$ by ...'. Use $v_0$ in the following steps.

#### 492. PDF l. 2038-2039 — tex l. 6021–6023 — mineur — I.4 Shared routines and solver defaults
*Règle :* §4 (define before use; one stable term); §3 (vague wording)

*Passage :*
```latex
The geodesic IPM candidate search and the JKO IPM backend use the direct calculation.
```
*Problème :* 'Geodesic IPM candidate search' is used before the procedure that defines it (Algorithm alg:geo-candidates, titled 'candidate selection') and without a reference. 'The special finite-action calculation at vacuum' does not state the calculation (a(0,0)=0 at entries with q=m=0).

*Correction proposée :* The candidate selection of \cref{alg:geo-candidates} and the IPM backend of the entropic notebook use the direct calculation. \Cref{alg:geo-candidates} assigns action $+\infty$ to a path with a nonpositive midpoint weight; it does not use the value $a(0,0)=0$ at entries with $q_i^j=m_i^j=0$.

#### 493. PDF l. 2047 and Algorithm I.3 (p. 92) — tex l. 6040–6060 — mineur — I.5 Geodesic DR
*Règle :* §5 (pseudocode with explicit ordered steps); §1 (ambiguous references); §3 (jargon)

*Passage :*
```latex
Propose $q-g_0(q)/g_0'(q)$; use the updated bracket midpoint if the proposal is outside the open bracket or is nonfinite.
```
*Problème :* The step never assigns the proposal to q, so the update of q is implicit. In 'the largest residual, its Euclidean norm', 'its' refers to a scalar. The residual |g_0(q_i)| is used but not defined in the procedure. In Remark I.2, 'branch test' is undefined; it means the test 2b\widehat q_i+\widehat v_i²≤0 of step 1.

*Correction proposée :* Step 3: 'Set $q$ to $q-g_0(q)/g_0'(q)$, or to the midpoint of the updated bracket if this value is outside the open bracket or is nonfinite.' Step 6: 'Record $\max_i|g_0(q_i)|$, the Euclidean norm $\|(g_0(q_i))_i\|_2$ and the iteration count for every call.' Remark I.2: 'without the zero test $2b\widehat q_i+\widehat v_i^2\le0$ of step 1 and without an inner convergence flag'.

#### 494. PDF l. 5536 of the text file, Algorithm I.4 continued (p. 93), step 3 — tex l. 6068–6085 — mineur — I.5 Geodesic DR
*Règle :* §6 (say why a step is taken); §4 (define acronyms)

*Passage :*
```latex
Apply the orthonormal sine transform in time, divide each coefficient by $\lambda_{nk}$, and apply the sine transform again.
```
*Problème :* Step 3 applies the sine transform twice without saying that the orthonormal type-I discrete sine transform is its own inverse, which is why the second application solves the diagonalized system; 'FFT' is not defined.

*Correction proposée :* 'Apply the orthonormal type-I discrete sine transform in time, divide each coefficient by $\lambda_{nk}$, and apply the same transform again; the second application inverts the first because this transform is its own inverse. This gives the interior Fourier density $\widehat y_\nu$. The implementation evaluates the transform by the odd extension of length $2N$ and a fast Fourier transform.'

#### 495. PDF l. Algorithm I.5, step 3 (p. 93) — tex l. 6108–6108 — mineur — I.5 Geodesic DR
*Règle :* §5 (pseudocode with explicit inputs)

*Passage :*
```latex
(x_q,x_v)=\text{Algorithm~\ref{alg:geo-prox}}(z_q,z_v)
```
*Problème :* Algorithm I.3 requires b and the residual tolerances ϵ_i, but the call passes only (z_q,z_v). Neither Algorithm I.3 nor Algorithm I.5 references the tolerances actually used, 2·10^{-14}(1+max{|\widehat q_i|,|\widehat v_i|}) from app:prox-error (line 4142).

*Correction proposée :* Write $(x_q,x_v)=$ Algorithm I.3$(z_q,z_v;\,b,\epsilon)$ with $\epsilon_i=2\cdot10^{-14}\bigl(1+\max\{|z_{q,i}|,|z_{v,i}|\}\bigr)$, the tolerance of \cref{app:prox-error}.

#### 496. PDF l. Algorithm I.5, step 8 (p. 94) — tex l. 6124–6130 — mineur — I.5 Geodesic DR
*Règle :* §6 (say why a step is taken); §3 (jargon); §1 (name the precise quantity)

*Passage :*
```latex
Form the dual seed using the \emph{updated} $z_v$ and the retained $x_v$:
```
*Problème :* Step 8 gives the multiplier estimate chi^j without saying which optimality condition of the proximal step it approximates, nor that D_G(chi) is a lower bound for every chi (app:geodual, 'arbitrary cell multipliers'), so the choice only affects the tightness of the bound; 'dual seed' is jargon and 'the exact minimum of each finite array' does not name min_i Theta_i^j.

*Correction proposée :* 'Since $D_G(\chi)$ is a lower bound for every $\chi$ (\cref{app:geodual}), the choice of $\chi$ affects only the tightness of the bound. Use the multiplier estimate $\chi^j=\C\bigl((x_v^j-z_v^j)/(b\sqrt\beta h)\bigr)$, where $z_v$ is the updated variable and $x_v$ the retained proximal output.' Replace the last sentences by: 'Evaluate \eqref{eq:geodual} with $\min_i\Theta_i^j$ computed over all $M$ entries, without smoothing and without maximizing over $\chi$.' If the author wishes to state the origin of the formula, add the proximal optimality condition from which it follows.

#### 497. PDF l. 2050-2052 — tex l. 6132–6134 — mineur — I.5 Geodesic DR
*Règle :* §4 (no invented names); §1 (name the precise reference)

*Passage :*
```latex
The fixed-budget benchmark uses the same DR maps but runs to the prescribed cap.
```
*Problème :* 'The fixed-budget benchmark' is not tied by a reference to the DR runs of \cref{sec:geocompare} (3000 iterations, \cref{fig:geocompare}).

*Correction proposée :* The DR runs of \cref{sec:geocompare} use the same maps for 3000 iterations without a stopping test. They evaluate the action at iteration 1 and every 100 iterations, and \cref{fig:geocompare} plots the smallest action evaluated so far. This running minimum differs from the last-iterate output of the notebook.

#### 498. PDF l. 2054-2055 — tex l. 6137–6139 — mineur — I.6 Geodesic IPM
*Règle :* §4 Different objects, different symbols; AGENTS.md style: one stable term for each object

*Passage :*
```latex
The following formulation uses the code momentum rate $\xi=-m/h$ and epigraph variable $\theta$.
The scalar $c^j$ is free in each time cell.
Let $\mathcal Q_3=\{(a,b,c):a\ge\sqrt{b^2+c^2}\}$.
```
*Problème :* This paragraph and step 1 of Algorithm I.6 restate the conic program \eqref{eq:geocone} (Section geocone, lines 922-945) with new symbols. The cone Q (line 786) becomes Q_3. The epigraph zeta becomes theta, and theta is also the simplex threshold of Algorithm I.1. The variable v^j = m^j/h is replaced by xi = -m/h. The free scalar c^j keeps its name but changes sign: line 935 gives v^j = h^{-1}C(nu^{j+1}-nu^j) + c^j 1, while step 1 gives v^j = -xi^j = h^{-1}C(nu^{j+1}-nu^j) - c^j 1. 'Code momentum rate' is implementation jargon; the Technical terms table uses 'time-rate value'.

*Correction proposée :* Algorithm~\ref{alg:geo-ipm} solves \eqref{eq:geocone} of \cref{sec:geocone}, with the cone $\mathcal Q$ and the free scalars $c^j$ defined there. The implementation stores $\xi^j=-v^j=-m^j/h$ instead of $v^j$. In step 1, write the epigraph as $\zeta_i^j$, the cone as $\mathcal Q$, and the constraint as $\xi^j+h^{-1}\C(\nu^{j+1}-\nu^j)+c^j\one=0$, so that $c^j$ has the sign it has in \eqref{eq:geocone}'s constraint; delete the definition of $\mathcal Q_3$.

#### 499. PDF l. not numbered: Algorithm I.6, input and step 2 (merged-pdf.txt l. 5624) — tex l. 6142–6159 — mineur — I.6 Geodesic IPM
*Règle :* §1 Name the precise quantity

*Passage :*
```latex
\alginput{endpoints, odd $M$, $N\ge2$, and the IPM settings above.}
```
*Problème :* 'The IPM settings above' (input) and 'the specified tolerances and caps' (step 2) do not point to the table of \cref{app:algorithm-common} that lists them (three tolerances 1e-10, at most 400 iterations, 550 s per call for the geodesic notebook).

*Correction proposée :* \alginput{endpoints, odd $M$, $N\ge2$, and the geodesic IPM settings of the table in \cref{app:algorithm-common}.} Step 2: 'Call Clarabel with QDLDL, one thread, the three tolerances $10^{-10}$, at most 400 iterations, a time limit of 550 seconds, and equilibration disabled.'

#### 500. PDF l. 2055 area: Algorithm I.6 output (merged-pdf.txt l. 5625) — tex l. 6143–6162 — mineur — I.6 Geodesic IPM
*Règle :* AGENTS.md style: one stable term for each object

*Passage :*
```latex
\algoutput{raw conic arrays, a selected evaluation path, a dual value, and solver diagnostics.}
```
*Problème :* One object has several names: 'selected evaluation path' (6143), 'positive evaluation path' (6162), 'final evaluation path' (6440), 'candidate' (Algorithm I.7). Lines 1553, 5516, 5982 and 6099 call it the 'action-evaluation path'.

*Correction proposée :* Use 'action-evaluation path' at l.6143, 6162 and 6440, e.g. 'raw conic arrays, the selected action-evaluation path, a dual value, and solver diagnostics'.

#### 501. PDF l. not numbered: Algorithm I.6, step 1 (merged-pdf.txt after l. 5632; before line 2056) — tex l. 6156–6156 — mineur — I.6 Geodesic IPM
*Règle :* §1 Do not restate a formula in words; §6 Say why a step is taken

*Passage :*
```latex
Thus the physical action is $h\dx$ times the conic objective.}
```
*Problème :* The sentence repeats line 943. 'Thus' skips the justification: the cone constraint is equivalent to 2 q theta >= xi^2, so at the optimum theta = xi^2/(2q), and with m = -h xi, h dx sum theta equals the action dx sum m^2/(2 h q).

*Correction proposée :* Replace by: 'The cone constraint is equivalent to $q_i^j,\zeta_i^j\ge0$ and $2q_i^j\zeta_i^j\ge(\xi_i^j)^2$; with $m^j=-h\xi^j$, the minimum of $h\dx\sum_{j,i}\zeta_i^j$ is the action $\dx\sum_{j,i}(m_i^j)^2/(2hq_i^j)$.' Or delete it and refer to \cref{sec:geocone}.

#### 502. PDF l. not numbered: Algorithm I.6, step 2 (merged.tex l. 6157-6158) — tex l. 6157–6158 — mineur — I.6 Geodesic IPM
*Règle :* §4 Define every object before using it; §3 No unexplained jargon

*Passage :*
```latex
in the form $Ax+s=b$, $s\in\mathcal K$.
Use zero quadratic objective and compressed-column sparse matrices.
```
*Problème :* A, x, s, b and K are not defined. Several of these letters already have other meanings: b is the DR proximal scale, s the log-density of Algorithm I.9, and K the iteration cap of Algorithm I.10. 'Zero quadratic objective' assumes Clarabel's objective form, which the text never states.

*Correction proposée :* Write the constraints in Clarabel's standard form $A_{\rm c}x+s_{\rm c}=b_{\rm c}$, $s_{\rm c}\in\mathcal K_{\rm c}$, where $x$ stacks the variables of step 1, $s_{\rm c}$ is the slack vector, and $\mathcal K_{\rm c}$ is the product of the zero cone (equalities), the nonnegative orthant ($\nu^j\ge0$) and $NM$ copies of $\mathcal Q$, in this order. Clarabel minimizes $\tfrac12x^{\mathsf T}Px+q_{\rm c}^{\mathsf T}x$; take $P=0$ and $q_{\rm c}$ equal to the coefficients of $\sum_{j,i}\zeta_i^j$. Store $A_{\rm c}$ in compressed-column format.

#### 503. PDF l. not numbered: Algorithm I.6, step 4 (before line 2056) — tex l. 6163–6165 — mineur — I.6 Geodesic IPM
*Règle :* §4 Define every object; §6 Say why a step is taken

*Passage :*
```latex
\algstep{Let $\psi^j$ be the raw multiplier of the first $NM$ equality rows.
Subtract its spatial mean and set $\chi^j=-\C\psi^j$.
Evaluate $D_G(\chi)$ from \eqref{eq:geodual}; no further objective scaling is applied to this seed.}
```
*Problème :* psi^j is called the 'raw multiplier of the first NM equality rows' without stating how the rows are split into the cells j (M rows per cell); the step does not say why no objective scaling is applied (unlike step 6 of the entropic IPM attempt, which divides by sigma dx).

*Correction proposée :* Let $\psi^j\in\R^M$ be the raw multipliers of the $M$ conservation rows of cell $j$ (the first $NM$ equality rows, ordered by cell). Subtract its spatial mean and set $\chi^j=-\C\psi^j$. Evaluate $D_G(\chi)$ from \eqref{eq:geodual}. State in one sentence why no factor $h\dx$ is applied (the conic objective is the action divided by $h\dx$), after checking the scaling in the code.

#### 504. PDF l. not numbered: Algorithm I.6, step 5 (merged-pdf.txt l. 5662); also table line near 2281 of merged-pdf.txt — tex l. 6168–6169 — mineur — I.6 Geodesic IPM
*Règle :* §4 Define every object; §3 No unexplained jargon

*Passage :*
```latex
Keep \texttt{Solved}, \texttt{AlmostSolved}, and other stopping statuses distinct.
```
*Problème :* AlmostSolved is a Clarabel status that the paper never defines (it also appears in a table at line 2700). The reader cannot tell how it differs from Solved.

*Correction proposée :* Keep Clarabel's termination statuses distinct: \texttt{Solved} (the three tolerances are met), \texttt{AlmostSolved} (only Clarabel's reduced tolerances are met), and the other statuses (iteration or time limit, infeasibility, numerical failure).

#### 505. PDF l. not numbered: Algorithm I.7, output and step 5 (merged-pdf.txt l. 5668-5690) — tex l. 6174–6187 — mineur — I.6 Geodesic IPM
*Règle :* §3 Exact terms (no verbs giving intentions to objects); §5 Failure handling in pseudocode

*Passage :*
```latex
If all actions are nonfinite, the backend retains its first candidate and has no usable upper bound.}
```
*Problème :* The output line says the procedure returns the candidate with the smallest finite action, but step 5 returns another object when all actions are nonfinite, and 'the backend', 'its first candidate' and 'no usable upper bound' do not name the returned path or say what the caller does; 'modification record' and 'maximum change' do not specify the stored quantity.

*Correction proposée :* Output: 'the candidate with the smallest finite action, or the clipped path $\nu_{\rm clip}$ if every action is nonfinite; the tested weights and actions, the name of the selected candidate, and $\max_{j,i}|\nu_{{\rm sel},i}^j-\nu_{{\rm raw},i}^j|$.' Step 5: 'If every action is nonfinite, return $\nu_{\rm clip}$ and report no upper bound on $V$; the gap of \cref{alg:geo-ipm} is then not defined.' (Confirm in geodesic_clarabel.py that the first candidate is $\nu_{\rm clip}$ and what the caller stores.)

#### 506. PDF l. not numbered: Algorithm I.7, steps 1-3 (merged-pdf.txt l. 5673) — tex l. 6175–6183 — mineur — I.6 Geodesic IPM
*Règle :* §4 Standard names only; define every object

*Passage :*
```latex
\algstep{Construct two bases: unit density at every interior time, and the linear interpolation of the endpoints.
```
*Problème :* Step 1 does not name the clipped path, yet step 3 uses nu_clip; the reference paths are not named by a symbol either (B appears only in step 3).

*Correction proposée :* Step 1: '... Denote this clipped path by $\nu_{\rm clip}$; it is a candidate; the endpoints stay fixed.' Step 2: 'Construct two reference paths $B$: ...'. Step 3: 'For each reference path $B$ and each $\epsilon=10^{-k/2}$, $k=32,\ldots,8$, form $\nu_\epsilon^j=(1-\epsilon)\nu_{\rm clip}^j+\epsilon B^j$, normalize each interior row again, and evaluate its action ...'.

#### 507. PDF l. not numbered: Algorithm I.7, step 4 (merged-pdf.txt after l. 5673) — tex l. 6184–6184 — mineur — I.6 Geodesic IPM
*Règle :* §6 Say why a step is taken; §1 After shortening, pronouns remain explicit

*Passage :*
```latex
\algstep{If every interior nonnegative-density slack is strictly positive, append the fixed endpoints, normalize its interior rows, and add this slack path as a candidate.}
```
*Problème :* The step does not say why the slack array is a candidate. It equals nu at an exact solution, and the interior-point iteration keeps it positive, so it is a positive path that needs no clipping. 'Its interior rows' has no explicit antecedent.

*Correction proposée :* Let $s_\nu^j$ be the slack of the constraint $\nu^j\ge0$; it equals $\nu^j$ at an exact solution. If every interior entry of $s_\nu$ is positive, normalize each interior row of $s_\nu$, append the fixed endpoints, and add this path as a candidate; it is positive without clipping.

#### 508. PDF l. 2056-2057 — tex l. 6189–6189 — mineur — I.6 Geodesic IPM
*Règle :* §5 Algorithms in pseudocode: include failure handling; §1 Connected argument

*Passage :*
```latex
The clip-and-normalize operation has no special recovery if clipping makes an entire row zero.
```
*Problème :* The failure case of a zero row after clipping is stated outside the procedure and without its consequence for the returned candidates.

*Correction proposée :* Move the sentence into step 1 of Algorithm I.7 and state the outcome after checking the code, e.g. 'If clipping makes an interior row zero, the division by its mean is undefined and the clipped path has a nonfinite action.'

#### 509. PDF l. 2058-2061 — tex l. 6190–6194 — mineur — I.6 Geodesic IPM
*Règle :* §1 Delete asides and editorial history; §5 Remove what has no use; §4 Define every object

*Passage :*
```latex
The backend also records a comparison with an older evaluator that replaces midpoint weights below $10^{-14}$ by $10^{-14}$.
```
*Problème :* Remark I.3 describes a comparison with an 'older evaluator' that, by its own statement, affects no selected candidate and no reported action. It also mentions two disabled options, 'dense long-double cross-check' and 'geodesic dual polishing', that the paper never defines.

*Correction proposée :* Delete Remark I.3. If the disabled options must be mentioned, define them first, e.g. 'The notebook does not run the optional dense recomputation of the action in long-double precision, and does not run the optional maximization of $D_G$.'

#### 510. PDF l. 2062-2063 — tex l. 6195–6196 — mineur — I.6 Geodesic IPM
*Règle :* §1 Short sentences must form a connected argument; name the precise quantity

*Passage :*
```latex
The reported geodesic gap is a floating-point calculation.
The interval validation of the saved geodesic arrays is specified in \cref{app:geointerval}.
```
*Problème :* These are two isolated statements with no stated link. 'The reported geodesic gap' does not name the quantity, which is V - D_G(chi) from step 5 of Algorithm I.6, and the text does not say why floating-point evaluation matters: it means the gap is not an error bound.

*Correction proposée :* The gap $V-D_G(\chi)$ returned in step 5 of \cref{alg:geo-ipm} is evaluated in binary64 arithmetic and is therefore not an error bound; \cref{app:geointerval} encloses $V$ and $D_G(\chi)$ for the saved arrays in interval arithmetic.

#### 511. PDF l. not numbered: Algorithm I.8, input and step 4 (merged-pdf.txt l. 5725-5727) — tex l. 6200–6213 — mineur — I.7 Entropic outer time loop
*Règle :* §4 Define every object; one name per object; §3 No unexplained jargon

*Passage :*
```latex
If the interval option is selected, apply \cref{alg:jko-interval} to the selected IPM candidate and additionally require its upper gap bound to be at most the requested threshold.
```
*Problème :* The input calls the switch 'validation option' and step 4 calls it 'interval option'; 'the requested threshold' is not an input and has no symbol; 'exposes' is interface jargon.

*Correction proposée :* Input: '... solver choice, and an optional interval check.' Step 4: 'If the interval check is selected, apply \cref{alg:jko-interval} to the selected IPM candidate and require its upper gap bound to be at most $\eta_{\rm acc}$.' (Use $\eta_{\rm acc}$ only if the code uses the acceptance threshold; otherwise add the threshold to the input under a new symbol.) 'The notebook provides this check for IPM only.'

#### 512. PDF l. not numbered: Algorithm I.8, step 1 (merged-pdf.txt after l. 5700, before line 2064) — tex l. 6203–6204 — mineur — I.7 Entropic outer time loop
*Règle :* §7 Precise test descriptions

*Passage :*
```latex
$t_0=0$, with 48 geometric positive times from $10^{-6}$ to $10^{-2}$.
```
*Problème :* '48 geometric positive times' does not give the spacing formula. The reader has to infer that 10^{-6} and 10^{-2} are both included and that the grid has 48 steps.

*Correction proposée :* use \eqref{eq:flowdata}, $t_0=0$, and $t_k=10^{-6}\cdot10^{4(k-1)/47}$ for $k=1,\ldots,48$, so that $t_1=10^{-6}$ and $t_{48}=10^{-2}$.

#### 513. PDF l. not numbered: Algorithm I.8, step 5 (merged-pdf.txt after l. 5727) — tex l. 6214–6216 — mineur — I.7 Entropic outer time loop
*Règle :* §4 Define every object; §5 Failure handling in pseudocode

*Passage :*
```latex
\algstep[1]{Reject nonfinite or nonpositive density entries with an error.
For a finite positive candidate, use the stabilized \cref{alg:momentum-value} to compute $m$, the original entropic objective $V$, and $\kappa=m/(\tau\nu)$.
```
*Problème :* Step 5 says to reject nonfinite or nonpositive entries 'with an error' without saying whether the trajectory stops with a partial result (step 7) or aborts; 'V-D' uses an undefined D (D_tau(chi) of \cref{alg:jko-dual} for DR, step 6 of \cref{alg:jko-attempt} for IPM); 'original entropic objective' does not say what it is original to.

*Correction proposée :* If an entry of $\nu$ is nonfinite or nonpositive, raise an error and stop the trajectory (state whether the saved steps are returned). Otherwise compute with the stabilized \cref{alg:momentum-value} the momentum $m$, the entropic objective $V$ of that procedure (step 4, entropic case), and $\kappa=m/(\tau\nu)$. Store $V-D_\tau(\chi)$, with $D_\tau(\chi)$ from \cref{alg:jko-dual} (DR) or step 6 of \cref{alg:jko-attempt} (IPM), without replacing negative values by zero.

#### 514. PDF l. not numbered: Algorithm I.9, steps 1-3 (merged-pdf.txt after l. 5760) — tex l. 6226–6242 — mineur — I.8 Entropic DR step and dual check
*Règle :* §5 A procedure is defined by its unknowns, constraints, objective and output; §6 Say why a step is taken

*Passage :*
```latex
Update the brackets for the remaining entries according to the sign of $g$.
```
*Problème :* Algorithm I.9 does not state in its own text which equation it solves (g(e^s)=0 of \cref{app:localprox}), and the bracket update is only implied by 'according to the sign of g'.

*Correction proposée :* Before step 1: 'This procedure computes $\prox_\phi$ of \eqref{eq:entropic-prox} entrywise by solving $g(e^s)=0$ for $s=\log q$, with $g$ from \cref{app:localprox}.' Replace the quoted sentence by: 'For each remaining entry, replace $s_{\rm lo}$ by $s$ if $g<0$ and $s_{\rm hi}$ by $s$ otherwise; $g$ is increasing in $s$.'

#### 515. PDF l. 2066-2069 — tex l. 6249–6253 — mineur — I.8 Entropic DR step and dual check
*Règle :* §1 Delete editorial history; AGENTS.md: attach numerical claims to the relevant stored run

*Passage :*
```latex
The checked routine is used for \cref{tab:common-entropic} and is now the notebook default.
```
*Problème :* The word 'now' makes the sentence editorial history; the statement does not say which reported results use the historical kernel.

*Correction proposée :* The checked routine \cref{alg:jko-prox} is the kernel of the entropic notebook and is used for \cref{tab:common-entropic}. The other archived trajectories use the historical kernel. (List the tables that use it, after checking the stored runs.)

#### 516. PDF l. not numbered: Algorithm I.10, input and steps 1-3 (merged-pdf.txt l. 5794-5800) — tex l. 6256–6264 — mineur — I.8 Entropic DR step and dual check
*Règle :* §4 Define every object before using it

*Passage :*
```latex
\algstep[1]{Compute $(x_\nu,x_v)$ by \cref{alg:jko-prox}.
Set $(a_\nu,a_v)=2X-Z$ and transform in space.
```
*Problème :* X and Z are not defined in this procedure; they are Z = (z_nu, z_v) and X = (x_nu, x_v). The arguments passed to Algorithm I.9 are not given: (q_hat, v_hat) = (z_nu, z_v), b, omega, s. v is not related to m (v = sqrt(beta) m, line 737). The input 'outer tolerance' is later used as epsilon_DR without being defined. 'The common operator' does not name C, L or p.

*Correction proposée :* Input: '$\nu^{\rm old}>0$, $\tau$, the Fourier symbol $p$ of \cref{app:records}, tolerance $\varepsilon_{\rm DR}$, cap $K$.' Add to step 1: 'Write $v=\sqrt\beta\,m$, $Z=(z_\nu,z_v)$, $X=(x_\nu,x_v)$.' Step 3: 'Compute $X$ by \cref{alg:jko-prox} with input $(\widehat q,\widehat v)=(z_\nu,z_v)$, scales $b,\omega$ and the stored $s$.'

#### 517. PDF l. not numbered: Algorithm I.11, steps 1-3 (merged-pdf.txt before l. 5851, line 2070) — tex l. 6287–6293 — mineur — I.8 Entropic DR step and dual check
*Règle :* §4 Define every object; different objects, different symbols; §6 Say why a step is taken

*Passage :*
```latex
\algstep{For the seed only, set $w_i=1/\max(\nu_i,10^{-14})$,
$v=\C(\nu-\nu^{\rm old})$, and $m_i=v_i-\sum_kw_kv_k/\sum_kw_k$.
Initialize $a_i=m_iw_i/\tau$.}
```
*Problème :* In Algorithm I.11 'seed' is not defined (it is the starting point of the L-BFGS search), v denotes C(nu-nu_old) whereas it denotes sqrt(beta) m in Algorithms I.9-I.10, and the choice a_i = m_i w_i/tau is not justified; step 3 does not name the optimization variable.

*Correction proposée :* Step 1: 'Compute the starting point $a$ of the dual search: set $w_i=1/\max(\nu_i,10^{-14})$, $u=\C(\nu-\nu^{\rm old})$, $m_i=u_i-\sum_kw_ku_k/\sum_kw_k$ and $a_i=m_iw_i/\tau$' (add the optimality relation from \eqref{eq:dual} that $a$ approximates, after checking it). Step 3: 'Maximize $D_\tau(-\C(a-\avg a\one))$ over $a$ by L-BFGS ...'.

#### 518. PDF l. 2070-2073 — tex l. 6295–6297 — mineur — I.8 Entropic DR step and dual check
*Règle :* §4 Define every object; AGENTS.md style: one stable term for each object

*Passage :*
```latex
The reciprocal cutoff modifies only this seed and the backend's auxiliary diagnostic objective.
```
*Problème :* 'The backend's auxiliary diagnostic objective' appears nowhere else in the paper, so the reader cannot identify it. 'Dual search' (line 6297) and 'dual check' (heading and Algorithm I.11) name the same procedure.

*Correction proposée :* The cutoff $\max(\nu_i,10^{-14})$ enters only the starting point of \cref{alg:jko-dual}; it does not enter the proximal objective of \cref{alg:jko-prox} or the objective $V$ of \cref{alg:flow}. The dual check is an accuracy check, not a stopping test for DR, and does not change the accepted density. Delete the clause on the auxiliary diagnostic objective, or define that objective.

#### 519. PDF l. 2075-2076 — tex l. 6300–6302 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* AGENTS.md style: one stable term for each object; §4 Define every object

*Passage :*
```latex
Let $\sigma>0$ scale the objective and $d_i>0$ scale the variables.
Use $d_i=1$ unless a variant specifies $d_i=\sqrt{\nu_i^{\rm old}}$.
```
*Problème :* The variable scale sqrt(nu_old) is called s_i at lines 826-830 and 5745, d_i here, and 'node scale' in the header of Table 41. 'Entropy encoding', 'relative form' and 'absolute form' (line 6302) are not tied to the entropy identity at line 805.

*Correction proposée :* Use one symbol (for example $d_i$, renaming $s_i$ at l.826-830 and 5745) and write 'variable scale $d$' in the header of Table 41. Add: 'The relative form writes the entropy as $\nu\log(\nu/\nu^{\rm old})+(\log\nu^{\rm old}-1)\nu$ with $z_i=\nu_i^{\rm old}$; the absolute form writes it as $\nu\log\nu-\nu$ with $z_i=1$.'

#### 520. PDF l. 2077 — tex l. 6303–6318 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* AGENTS.md style: one stable term for each object; §4 Different objects, different symbols

*Passage :*
```latex
The exponential cone is $\mathcal K_{\exp}=\operatorname{cl}\{(a,b,c):b>0,\ b\exp(a/b)\le c\}$.
```
*Problème :* The cones defined at lines 786-787 as Q and K_exp are redefined here and at 6139 as Q_3 and \mathcal K_exp. The conic program \eqref{eq:conic} is also restated with new variable names: the action epigraph t_i becomes theta_i, and the scaled momentum v_i becomes mu_i (equal to v_i when d_i = 1).

*Correction proposée :* Delete the sentence defining $\mathcal K_{\exp}$. Use $\mathcal Q$ and $K_{\exp}$ as defined before \eqref{eq:conic}, write the action epigraph as $t_i$ as in \eqref{eq:conic}, and introduce $\mu_i=v_i/d_i$ with $v=m/\sqrt\tau$.

#### 521. PDF l. not numbered: Algorithm I.12, step 4 (p. 99) — tex l. 6332–6337 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* AGENTS.md style: one stable term for each object; §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
For equality multipliers $\lambda$, recover
```
*Problème :* The conservation-row multiplier is called y_i in app:records (line 5745) and lambda here. lambda also denotes the eigenvalues lambda_{nk} of Algorithm I.4 and a probability measure in Lemma J.3 (line 6648).

*Correction proposée :* Denote the equality multipliers by $y$, as in \cref{app:records}: '$\chi=y/(\sigma\dx)$ ($L$ form), $\chi=\C y_{1:M}/(\sigma\dx)$ ($\C$ form)'.

#### 522. PDF l. 2078-2080 — tex l. 6345–6347 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §1 Name the precise quantity; §3 Do not hedge without a number

*Passage :*
```latex
The normalization in step 5 uses the intended unit mass in floating-point arithmetic.
The interval routine below instead uses the exact mass of the supplied binary64 input.
That distinction matters when the requested gap is comparable to rounding error.
```
*Problème :* 'The supplied binary64 input' could mean nu_hat or nu_old; Algorithm I.14 uses a = <nu_old, 1>_M. 'Matters' and 'comparable to rounding error' are hedges without a number. The relevant comparison, stated in app:mass, is between eta and the mass defect |a-1|.

*Correction proposée :* Step 5 normalizes $\widehat\nu$ to unit mass in floating-point arithmetic, whereas \cref{alg:jko-interval} normalizes it to the exact mass $a=\avg{\nu^{\rm old}}$ of the stored $\nu^{\rm old}$. The two normalized densities differ by $|a-1|$ in $\normone{\cdot}$; \cref{app:mass} keeps this term in the error bound, which is necessary when $\eta$ is of the order of $|a-1|$.

#### 523. PDF l. not numbered: Table 41 (p. 99, between lines 2080 and 2081) — tex l. 6349–6366 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §4 Tables are self-explanatory; define every object before using it (aussi : §4 different objects, different symbols)

*Passage :*
```latex
Order & Constraint & Entropy & $\sigma$ & Linear solver / node scale & Cap\\
```
*Problème :* The caption does not define the column labels: sigma (objective scale), 'Constraint' (the L form or C form of step 2 of Algorithm I.12), 'node scale' (the variable scale d), 'none' (d = 1), and 'Cap' (iteration limit). faer appears here first but is defined only at line 6464.

*Correction proposée :* Add to the caption: 'Constraint: $L$ or $\C$ form of \cref{alg:jko-attempt}; $\sigma$: objective scale; node scale: variable scale $d$ (none: $d=1$); Cap: iteration limit.' Introduce faer at its first use as 'faer, a direct sparse linear-system solver selectable in Clarabel'.

#### 524. PDF l. not numbered: Algorithm I.13, input (p. 99) — tex l. 6369–6369 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §4 Standard names only (scan for invented names)

*Passage :*
```latex
interval-screening window $\eta_{\rm win}=10^{-12}$.}
```
*Problème :* 'Interval-screening window' is an invented name. eta_win is the upper end of the gap range (eta_acc, eta_win] in which step 4 replaces the floating-point gap by the interval bound.

*Correction proposée :* and the bound $\eta_{\rm win}=10^{-12}$; gaps in $(\eta_{\rm acc},\eta_{\rm win}]$ are re-evaluated by \cref{alg:jko-interval}.

#### 525. PDF l. not numbered: Algorithm I.13, steps 3-4 (p. 99-100) — tex l. 6374–6376 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols

*Passage :*
```latex
\algstep[1]{Call \cref{alg:jko-attempt} and denote its returned record by $r$.
```
*Problème :* In \cref{alg:jko-robust}, $r$ denotes the returned record of \cref{alg:jko-attempt}, in which $r$ is the scaled density $r_i=\nu_i/d_i$ (l.6309); one symbol for two objects in adjacent procedures.

*Correction proposée :* Denote the attempt record by $\mathsf{rec}$, consistent with $\mathsf{best}$ and $\mathsf{first}$, throughout \cref{alg:jko-robust} and in the text after it.

#### 526. PDF l. 2082-2083 — tex l. 6398–6399 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §3 No unexplained jargon; §3 Exact terms (call an object a certificate only if it is one)

*Passage :*
```latex
The backend field named \texttt{certified} stores the acceptance flag, which is not necessarily interval-certified.
```
*Problème :* 'Backend' is an undefined software term; it also appears at lines 6187, 6191 and 6295. 'Not necessarily interval-certified' does not say when the flag rests on an interval bound.

*Correction proposée :* The acceptance flag, stored in the field \texttt{certified} of the saved records, is true when $\eta(r)\le\eta_{\rm acc}$. The decision value $\eta(r)$ is an interval upper bound only when it was computed by \cref{alg:jko-interval}; otherwise it is the floating-point gap. Elsewhere in this appendix, replace 'backend' by 'the implementation' or by the module name.

#### 527. PDF l. 2083-2084 — tex l. 6400–6400 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §3 Exact terms; no vague wording

*Passage :*
```latex
The optional mandatory interval check in \cref{alg:flow} is applied after this selection.
```
*Problème :* 'Optional mandatory' contradicts itself. The check is optional; once selected, it is a required acceptance condition.

*Correction proposée :* When the interval option of \cref{alg:flow} is selected, its check is applied to the attempt selected here.

#### 528. PDF l. not numbered: Algorithm I.14, step 1 (p. 100) — tex l. 6407–6407 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §5 Remove what has no use; §1 Every sentence supports the nearby argument

*Passage :*
```latex
Cache these matrices by grid, precision, and the exact bytes of $p$.}
```
*Problème :* Caching is an implementation detail with no effect on the computed bounds or on any reported result.

*Correction proposée :* Delete the sentence.

#### 529. PDF l. not numbered: Algorithm I.14, step 4 (p. 101) — tex l. 6414–6419 — mineur — I.9 Entropic IPM: assembly, fallback and validation
*Règle :* §1 Name the precise quantity; §5 Include failure handling

*Passage :*
```latex
as an interval upper bound for the error of the originally supplied density $\widehat\nu$.
The second term accounts for its mass correction.}
```
*Problème :* The step does not state the norm or the reference of 'the error': it is the norm ||nu_hat - nu*||_{1,M}, where nu* is the minimizer of the step with mass a. The formula sqrt(2a eta) + |a/b_nu - 1| b_nu is the bound of app:mass written in another form (|a/b_nu - 1| b_nu = |b_nu - a|), and the appendix is not cited. The case eta < 0 has no stated outcome.

*Correction proposée :* Set $\eta=\sup(V-D_{\tau,a})$ and, if $\eta\ge0$, form $\sqrt{2a\eta}+|b_\nu-a|$, an interval upper bound for $\normone{\widehat\nu-\nu^*}$, where $\nu^*$ is the minimizer of the step with mass $a$ (\cref{app:mass}); the second term is $\normone{\widehat\nu-\nu}$. State the value returned when $\eta<0$.

#### 530. PDF l. 2086-2088 — tex l. 6426–6427 — mineur — I.10 Nonnegative-diffusivity experiment
*Règle :* §1 Name the precise quantity; avoid ambiguous references

*Passage :*
```latex
Its changes are specified here because they affect the sign convention, proximal implementation, candidate search, and IPM settings.
```
*Problème :* 'Its changes' does not say what they are changes relative to; the reference is the notebook procedures I.3 to I.7.

*Correction proposée :* \cref{alg:positive-experiment} lists how this driver differs from the notebook procedures \cref{alg:geo-prox,alg:geo-dr,alg:geo-ipm,alg:geo-candidates} in the sign convention, the proximal map, the candidate search, and the IPM settings.

#### 531. PDF l. not numbered: Algorithm I.15, step 3 (p. 101) — tex l. 6438–6438 — mineur — I.10 Nonnegative-diffusivity experiment
*Règle :* AGENTS.md style: one stable term for each object

*Passage :*
```latex
\algstep{Measure the relative DR update at iteration 1 and every 100 iterations; test stopping only at those checks.
```
*Problème :* 'Relative DR update' is a second name for the relative DR residual $r_\ell$ (l.985), called 'DR residual' in the tables.

*Correction proposée :* Compute the DR residual $r_\ell$ of \cref{alg:geo-dr} (relative to the initial residual) at iteration 1 and every 100 iterations, and test stopping only at these iterations.

#### 532. PDF l. not numbered: Algorithm I.15, step 4 (p. 101) — tex l. 6444–6446 — mineur — I.10 Nonnegative-diffusivity experiment
*Règle :* §4 Define every object; §3 No vague wording

*Passage :*
```latex
The signed coarse run uses the baseline settings; the nonnegative runs and signed fine run use these robust settings.}
```
*Problème :* 'Robust runs', 'signed coarse run' and 'signed fine run' are not defined: 'robust' is an evaluative label and the grids (M,N) of the coarse and fine runs are not stated.

*Correction proposée :* Call the second set 'modified settings', listing it as the baseline settings plus equilibration enabled, static regularization $10^{-7}$ and both iterative-refinement tolerances $10^{-14}$ with cap 50. Replace 'signed coarse run' and 'signed fine run' by the grid sizes $M,N$ of each run, taken from the tables of \cref{sec:nonnegative-diffusivity}, and state which runs use which settings.

#### 533. PDF l. 2089-2091 — tex l. 6458–6459 — mineur — I.10 Nonnegative-diffusivity experiment
*Règle :* §3 Do not hedge without a number; §1 Name the precise quantity

*Passage :*
```latex
Neither a small gap nor agreement of these two solvers supplies an error bound for the diffusivity at a nearly vanishing density.
```
*Problème :* 'The retained DR parameters and stopping criteria' does not say which table or runs, and the second sentence does not state why the gap and the DR--IPM agreement do not bound the diffusivity error: kappa=m/(hq) divides the momentum error by q.

*Correction proposée :* The DR parameters and stopping thresholds of the reported runs are in \cref{tab:positive-agreement}; the driver also saves the runs that reached their iteration caps. Neither the primal--dual gap nor the DR--IPM density difference bounds the error of $\kappa=m/(hq)$: an error $\delta$ in $m$ changes $\kappa$ by $\delta/(hq)$, which has no bound as $q\to0$.

#### 534. PDF l. 2093-2096 — tex l. 6462–6465 — mineur — I.11 Conic solver settings and implementation records
*Règle :* §1 Every sentence supports the nearby argument; §4 Define every object before using it

*Passage :*
```latex
The procedures above specify conic assembly, solver settings, and output processing.
QDLDL and faer are the direct linear-system backends selected by the code.
```
*Problème :* The first sentence summarizes the preceding procedures and adds no information. faer is defined here, after its first use in Table 41 (line 6358).

*Correction proposée :* Delete 'The procedures above specify conic assembly, solver settings, and output processing.' Introduce faer at its first use (the table of fallback variants) as a direct sparse linear-system solver of Clarabel, and keep here only 'The following Clarabel settings are active unless a procedure overrides them.'

#### 535. PDF l. 2107-2110 — tex l. 6491–6492 — mineur — I.11 Conic solver settings and implementation records
*Règle :* §1 Every sentence supports the argument; §3 Concise; §4 Define every object

*Passage :*
```latex
Each saved run must retain its actual parameters, selected representation, modifications, all IPM attempts, and stopping status.
```
*Problème :* 'Each saved run must retain ...' states a requirement instead of the content of the saved runs, 'selected representation' is undefined, and the next sentence repeats l.5929-5930.

*Correction proposée :* Each saved run records its parameters, the selected candidate and the modifications applied to it, all IPM attempts, and the stopping status. Replace the next sentence by a reference to the notebook section that already states the timing convention.

### J Proof of geodesic time convergence

#### 536. PDF l. 2203-2205 — tex l. 6744–6746 — MAJEUR — J.2 Regularization and endpoint connectors
*Règle :* §4 Definitions (define every object before use); §6 Detailed derivations; §1 name the precise hypothesis

*Passage :*
```latex
If \(\liminf_N\mathcal J_{\mathrm g,N}(\mu_N)<\infty\), pass to a subsequence realizing this liminf and choose momenta whose costs are within \(N^{-1}\) of \(\mathcal J_{\mathrm g,N}(\mu_N)\).
```
*Problème :* Step 1 proves compactness (only a bound on liminf J_{g,N}(\mu_N), no convergence of \mu_N) and the liminf inequality (which assumes \mu_N\to\mu in X, used at line 6783), but the text does not separate the two hypotheses; the same interpolated curve is written \mu_N (6744) and \mu_h(t) (6761, 6773).

*Correction proposée :* Begin Step 1 with: "Let \(\mu_N\in\mathcal X\) satisfy \(\liminf_N\mathcal J_{\mathrm g,N}(\mu_N)<\infty\). The compactness argument uses no convergence of \(\mu_N\). For the \(\Gamma\)-liminf inequality, assume in addition \(\mu_N\to\mu\) in \(\mathcal X\)." Write \(\mu_N(t)\) instead of \(\mu_h(t)\) in \eqref{geo:eq:holder-estimate}.

#### 537. PDF l. 2304 — tex l. 7062–7063 — MAJEUR — J.4 The periodic heat operator
*Règle :* §1 Name the precise result; §5 Headings name their subject (aussi : writing-rules.md §5 Headings; AGENTS.md style: name the precise result)

*Passage :*
```latex
\subsection{The periodic heat operator} \begin{proof}
```
*Problème :* The subsection opens a proof without saying which statement it proves: neither heading nor first sentence cites geo:prop:heat-semigroup-hypotheses, and the proof also establishes the finiteness of G for arbitrary endpoints, which is not identified. (minor)

*Correction proposée :* Title the subsection "Proof of \cref{geo:prop:heat-semigroup-hypotheses}" and open the proof with: "We verify \ref{geo:hyp:regularizing-semigroup} with \(C_*=1\), \(\alpha_*=1/2\) (so \(\Theta_*=2\)), then \ref{geo:hyp:real}--\ref{geo:hyp:order}, and finally \(\mathsf G_{\partial_{xx}}(\mu^0,\mu^1)<\infty\) for all \(\mu^0,\mu^1\in\Pp(\T)\), the remaining hypothesis of \cref{geo:thm:time-discrete-convergence}."

#### 538. PDF l. 2112-2115 — tex l. 6498–6500 — mineur
*Règle :* §5 Announce the role of each paragraph; §1 Name the precise result

*Passage :*
```latex
The liminf argument uses weak compactness and lower semicontinuity of the perspective action.
```
*Problème :* The opening paragraph names neither the theorem proved (geo:thm:time-discrete-convergence) nor the lemmas that supply each part. 'The liminf argument' and 'the recovery sequence' refer to the Gamma-convergence of that theorem without saying so.

*Correction proposée :* This appendix proves \cref{geo:thm:time-discrete-convergence}. The liminf inequality of the $\Gamma$-convergence uses weak compactness and the lower semicontinuity of $\mathfrak A$ (\cref{geo:lem:space-time-action}). The recovery sequence regularizes a finite-action path (\cref{geo:lem:inner-regularization}) and joins it to the prescribed endpoints by heat-semigroup paths (\cref{geo:lem:semigroup-connectors}); these paths keep the endpoints fixed even when they are singular measures.

#### 539. PDF l. 2117-2118 — tex l. 6503–6512 — mineur — J.1 Measure action and lower semicontinuity
*Règle :* §4 Define every object before using it

*Passage :*
```latex
\begin{lemma}[Perspective action]\label{geo:lem:space-time-action}
On every compact space \(Q\),
```
*Problème :* \mathfrak A is defined only for measures on [0,1] x T (lines 3164-3176). The lemma states the formula on an arbitrary compact space Q without extending the definition. Section J.2 then applies the lemma with Q = T to A_c without saying that \mathfrak A = A_c in that case.

*Correction proposée :* Let $Q$ be a compact space, $R$ a finite positive Borel measure and $\mathsf W$ a finite signed Borel measure on $Q$, and define $\mathfrak A(R,\mathsf W)$ on $Q$ by \eqref{geo:eq:space-time-action}. Then ... After the lemma add: 'For $Q=\T$, $\mathfrak A$ is the action $\Ac$ of \eqref{geo:eq:action-density}.'

#### 540. PDF l. 2123-2125 — tex l. 6524–6528 — mineur — J.1 Measure action and lower semicontinuity
*Règle :* §6 Detailed derivations, no skipped steps; §1 Long sentences must not hide the reasoning

*Passage :*
```latex
If \(\mathsf W\not\ll R\), continuous functions
concentrated near a set on which \(R\) vanishes and \(\mathsf W\) does not show
that the supremum is infinite.
```
*Problème :* The proof gives the three cases (W = vR with v in L^2, v not in L^2, W not << R) in one line each. The quoted sentence reads ambiguously ('W does not show ...') and does not construct the test functions.

*Correction proposée :* If $\mathsf W=vR$ with $v\in\Lc^2(R)$, then $\int b\,\dd\mathsf W-\frac12\int b^2\dd R=\frac12\int v^2\dd R-\frac12\int(b-v)^2\dd R$, and density of $C(Q)$ in $\Lc^2(R)$ gives the supremum $\frac12\int v^2\dd R$. If $v\notin\Lc^2(R)$, apply this to $v_n=\max(-n,\min(v,n))$, whose values $\frac12\int v_n^2\dd R$ tend to $+\infty$. If $\mathsf W\not\ll R$, choose a compact $E$ with $R(E)=0$ and $\mathsf W(E)\ne0$, and continuous $0\le\varphi_k\le1$ equal to $1$ on $E$ and decreasing pointwise to $1_E$; then $b=n\,\mathrm{sign}(\mathsf W(E))\varphi_k$ gives values tending to $n|\mathsf W(E)|$ as $k\to\infty$, for every $n$.

#### 541. PDF l. 2124; 2165 — tex l. 6526–6630 — mineur — J.1 Measure action and lower semicontinuity
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols

*Passage :*
```latex
\(\dd \mathsf W/\dd R\) in \(\Lc^2(R)\) ... \(\sup_t|\partial^k_t\widehat\mu_t|(\T)\le\|\varrho^{(k)}\|_{\Lc^1}\)
```
*Problème :* The macro \Lc is \mathcal L, the spatial operator of (G1)-(G3) ($\Lc=\partial_{xx}$ in Table 1), and it appears in the same proofs (l. 6607, 6635). Here it also denotes the Lebesgue spaces $\mathcal L^2(R)$ and $\mathcal L^1$, so the reader can take $\mathcal L^2(R)$ for the square of the operator. Everywhere else the paper writes Lebesgue spaces in roman type ($L^1$, $L^2$, l. 5623, 7404).

*Correction proposée :* Replace \(\Lc^2(R)\) with \(L^2(R)\) and \(\|\varrho^{(k)}\|_{\Lc^1}\) with \(\|\varrho^{(k)}\|_{L^1(\R)}\).

#### 542. PDF l. 2130-2134 — tex l. 6536–6553 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §6 Detailed derivations, no skipped steps; §4 Define every object

*Passage :*
```latex
We first record three elementary consequences of
\eqref{geo:eq:space-time-duality}.  Whenever the displayed integrals are
defined and \(c>0\),
```
*Problème :* The three properties are stated without derivation. The parameter measure theta and the index omega in (78) are undefined. The link Q = T, \mathfrak A = A_c, which makes (75) applicable, is not stated. 'Whenever the displayed integrals are defined' does not state the measurability assumption.

*Correction proposée :* Let $(\Omega,\vartheta)$ be a finite positive measure space and $\omega\mapsto(\mu_\omega,m_\omega)$ weakly measurable. Apply \eqref{geo:eq:space-time-duality} with $Q=\T$: the substitutions $b\mapsto b/c$ and $b\mapsto cb$ give \eqref{geo:eq:action-homogeneity}; $\int b^2\dd\mu_1\le\int b^2\dd\mu_2$ gives \eqref{geo:eq:action-monotonicity}; and the supremum of an integral is at most the integral of the suprema, which gives \eqref{geo:eq:action-mixture}.

#### 543. PDF l. 2135-2136 — tex l. 6554–6557 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §6 Detailed derivations, no skipped steps; §3 Formulas instead of verbal mathematics

*Passage :*
```latex
In particular, averaging translations gives
```
*Problème :* 'Averaging translations' leaves out two facts: A_c is invariant under translations, and P_s is a translation average with weight pi_s, so (78) applies with d theta = pi_s(y) dy.

*Correction proposée :* Since $\Ac$ is invariant under the translations $S_y$ of $\T$, and $P_s\mu=\int_\T(S_y\mu)\,\pi_s(y)\,\dd y$, $P_sm=\int_\T(S_ym)\,\pi_s(y)\,\dd y$, \eqref{geo:eq:action-mixture} with $\dd\vartheta=\pi_s(y)\,\dd y$ gives

#### 544. PDF l. 2140-2145 — tex l. 6571–6582 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Connected argument (correct logical links); §4 Define every object; avoid ambiguous references

*Passage :*
```latex
The two components are smooth in time in the weak sense and stationary
near \(t=0,1\); in particular \(\widehat\mu_t\in\Pp(\T)\) for every \(t\)
```
*Problème :* 'In particular' is the wrong connective: mu_hat_t in P(T) does not follow from smoothness or stationarity, but from averaging probability measures. 'Smooth in time in the weak sense' is not defined. 'Its density' (line 6581) is ambiguous because the pair has two components.

*Correction proposée :* The two components are stationary near $t=0$ and $t=1$, and $t\mapsto\int\varphi\,\dd\widehat\mu_t$ and $t\mapsto\int\varphi\,\dd\widehat m_t$ are $C^\infty$ for every $\varphi\in C(\T)$. Moreover $\widehat\mu_t\in\Pp(\T)$ for every $t$, and, for every $k\ge1$, \eqref{geo:eq:inner-time-derivatives} holds. For each $a>0$, the pair has smooth densities on $[0,1]\times\T$, the density of $P_a\widehat\mu_t$ is bounded below by $\min_\T\pi_a>0$, and ...

#### 545. PDF l. 2156-2159 — tex l. 6612–6620 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
\(\{\sigma'=0\}\), which contains the two plateaux, and on \(\{\sigma'>0\}\)
the change of variables \(u=\sigma(t)\) gives
```
*Problème :* The bound skips two steps: the homogeneity A_c(mu, sigma' m) = sigma'^2 A_c(mu, m) and the inequality sigma'^2 <= ||sigma'||_inf sigma'. The proof never states the conclusion integral A_c(mu_hat, m_hat) <= (1+eps) integral A_c(mu, m), which is the second inequality of (80).

*Correction proposée :* By \eqref{geo:eq:action-homogeneity}, $\int_0^1\Ac(\mu^\sigma_t,m^\sigma_t)\dd t=\int_0^1\sigma'(t)^2\Ac(\mu_{\sigma(t)},m_{\sigma(t)})\dd t\le\|\sigma'\|_\infty\int_0^1\sigma'(t)\Ac(\mu_{\sigma(t)},m_{\sigma(t)})\dd t=\|\sigma'\|_\infty\int_0^1\Ac(\mu_u,m_u)\dd u$. After the convolution step add: 'Hence $\int_0^1\Ac(\widehat\mu_t,\widehat m_t)\dd t\le(1+\varepsilon)\int_0^1\Ac(\mu_t,m_t)\dd t$, the second inequality in \eqref{geo:eq:inner-regularization-estimate}.'

#### 546. PDF l. 2165-2168 — tex l. 6631–6638 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §6 Detailed derivations, no skipped steps; §1 Avoid ambiguous references

*Passage :*
```latex
By choosing
the time-mollification scale after \(\sigma\), uniform weak continuity of
\(\mu\) gives the first inequality in
```
*Problème :* The mollification acts on mu^sigma, so the estimate needs the uniform continuity of mu^sigma and the triangle inequality with d_X(mu^sigma, mu) <= eps/2; neither is stated. 'The first convolution' (line 6637) is ambiguous: the proof uses a time convolution with rho and a space convolution with pi_a.

*Correction proposée :* Choose the mollification radius after $\sigma$ so that $d_{\mathcal X}(\widehat\mu,\mu^\sigma)\le\varepsilon/2$, which is possible because $\mu^\sigma$ is uniformly weakly continuous; the triangle inequality and $d_{\mathcal X}(\mu^\sigma,\mu)\le\varepsilon/2$ give the first inequality in \eqref{geo:eq:inner-regularization-estimate}. Replace 'the first convolution' by 'the time convolution with $\varrho$'.

#### 547. PDF l. 2174-2177 — tex l. 6655–6660 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §3 Exact terms; §1 Connected argument

*Passage :*
```latex
Equivalently, on the unit interval the pair
```
*Problème :* 'Equivalently' presents as equivalent two pairs with different actions (a/2 on [0,a] and a^2/2 on [0,1]); the second is the time rescaling of the first and the text does not say how the action changes.

*Correction proposée :* After the time change $t\mapsto at$, the pair on $[0,1]$ $\mu_t=P_{at}\lambda$, $m_t=aP_{at}\lambda$ joins $\lambda$ to $P_a\lambda$, satisfies $\partial_t\mu_t=\Lc m_t$, and has action $a^2/2$, that is $a$ times the previous action.

#### 548. PDF l. 2189-2197 — tex l. 6692–6727 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
Indeed, with \(u=j/(j+1)\), one has \(u^{1-\alpha_*}\ge u\), and hence
```
*Problème :* The proof uses hypothesis (kernel-comparison), valid only for t<=1, at t=(j+1)h without stating that (j+1)h<=Kh<=1; the final conclusion 'the j-th cost is at most Theta_* h' omits the chain of inequalities; u is introduced but the display does not use it.

*Correction proposée :* Before the first display write: 'Since $(j+1)h\le Kh\le1$, \eqref{geo:eq:kernel-comparison} with $t=(j+1)h$, convolved with $\lambda$, gives for $0<s\le(j+1)h$'. Replace the 'Indeed' sentence by: 'Indeed, with $u=j/(j+1)$ one has $u^{1-\alpha_*}\ge u$, hence $(j+1)(1-u^{1-\alpha_*})\le(j+1)(1-u)=1$.' End the proof by: 'By \eqref{geo:eq:action-monotonicity}, \eqref{geo:eq:action-homogeneity} and \eqref{geo:eq:connector-average-action}, the $j$-th cost satisfies $\frac1h\Ac\big(\frac{\mu_h^j+\mu_h^{j+1}}2,m^j\big)\le\frac1h\Ac\big(\frac{\widetilde\mu_h^j}{2\Theta_*},m^j\big)=\frac{2\Theta_*}h\Ac(\widetilde\mu_h^j,m^j)=\Theta_*h$.'

#### 549. PDF l. 2199 — tex l. 6733–6740 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §4 Definitions, notation and names (define every object before use); AGENTS.md style: number hypotheses and cite their numbers

*Passage :*
```latex
The growth assumption on \(p\) gives \begin{equation}\label{geo:eq:Lstar-bound}   \|\Lc^*\varphi\|_\infty   \le C_\Lc\|\varphi\|_{C^{r+2}}.
```
*Problème :* The symbol p is undefined: the symbol of \Lc is \mathfrak p. The hypothesis is called 'the growth assumption' instead of being cited as (G2). The constant C_\Lc is never defined, here or anywhere else in the paper; the 'Indeed' sentence shows that the series converges but does not give the constant.

*Correction proposée :* Hypothesis \ref{geo:hyp:order} gives \begin{equation}\label{geo:eq:Lstar-bound} \|\Lc^*\varphi\|_\infty\le C_\Lc\|\varphi\|_{C^{r+2}}, \qquad C_\Lc:=C\sum_{k\ne0}(1+|k|)^r(2\pi|k|)^{-(r+2)}<\infty.\end{equation} Indeed, \(\mathfrak p(0)=0\) by \ref{geo:hyp:real}, \(|\mathfrak p(-k)|=|\mathfrak p(k)|\), and \(|\widehat\varphi(k)|\le\|\varphi\|_{C^{r+2}}(2\pi|k|)^{-(r+2)}\) for \(k\ne0\).

#### 550. PDF l. 2203 — tex l. 6740–6743 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §3 Register and wording (exact terms)

*Passage :*
```latex
so that identity extends from \(C^\infty(\T)\) to the competitors in \(d_{-(r+2)}\).
```
*Problème :* 'Competitors in d_{-(r+2)}' is an informal stand-in for the test functions in the supremum that defines d_{-(r+2)}. In this proof, 'competitor' otherwise means a candidate path or momentum (lines 7050, 7234).

*Correction proposée :* so this identity extends from \(C^\infty(\T)\) to every \(\varphi\in C^{r+2}(\T)\), in particular to the test functions with \(\|\varphi\|_{C^{r+2}}\le1\) in the definition of \(d_{-(r+2)}\).

#### 551. PDF l. 2209 — tex l. 6758–6763 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
Summing the discrete equation, using \eqref{geo:eq:Lstar-bound}, and applying Cauchy--Schwarz gives, for the affine interpolation,
```
*Problème :* The Hölder estimate \eqref{geo:eq:holder-estimate} is stated without its derivation. The reader has to reconstruct three things: the count of cells that meet [s,t], the bound per cell, and where the term 2h comes from.

*Correction proposée :* For \(s<t\), the interval \([s,t]\) meets at most \(n\le(t-s)/h+2\) cells. For each such cell \(j\) and each \(\varphi\) with \(\|\varphi\|_{C^{r+2}}\le1\), \(|\int\varphi\,\dd(\mu_h^{j+1}-\mu_h^j)|=|\int\Lc^*\varphi\,\dd m^j|\le C_\Lc|m^j|(\T)\le C_\Lc\sqrt{2he_j}\) by \eqref{geo:eq:Lstar-bound} and \eqref{geo:eq:action-cs}. By Cauchy--Schwarz, \(\sum_j\sqrt{2he_j}\le\sqrt{2hn}\sqrt{\sum_je_j}\le\sqrt{2K}\sqrt{|t-s|+2h}\). Summing the cells gives

#### 552. PDF l. 2212 — tex l. 6764–6771 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §3 Register and wording (no familiar or vague wording; formulas instead of verbal mathematics)

*Passage :*
```latex
the interpolants with \(N\ge N_0\) share the modulus \(\varepsilon\) at scale \(\delta\), so, because \(\Pp(\T)\) is compact, Arzel\`a--Ascoli applies to that tail.  The finitely many indices below \(N_0\) cause no difficulty
```
*Problème :* 'share the modulus ε at scale δ', 'that tail' and 'cause no difficulty' are informal. The equicontinuity property should be written as an inequality.

*Correction proposée :* by \eqref{geo:eq:holder-estimate}, \(d_{-(r+2)}(\mu_N(t),\mu_N(s))\le\varepsilon\) whenever \(|t-s|\le\delta\) and \(N\ge N_0\). Since \(\Pp(\T)\) is compact, the Arzel\`a--Ascoli theorem applies to \(\{\mu_N:N\ge N_0\}\). For each \(N<N_0\), the affine interpolants of \(N+1\) nodes form the continuous image of the compact set \(\Pp(\T)^{N+1}\), hence a compact subset of \(\mathcal X\). Hence the full family is equicoercive.

#### 553. PDF l. 2218 — tex l. 6779–6780 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Name the precise quantity; §3 Exact terms

*Passage :*
```latex
Thus the associated signed space--time measures are weakly compact, and after extraction \(\dd t\otimes\widetilde m_N(t)\rightharpoonup \mathsf W\).
```
*Problème :* 'the associated signed space–time measures' does not name the measures. 'Weakly compact' is inexact: the family is bounded in total variation, hence relatively compact for weak-* convergence of measures on [0,1]\times\T.

*Correction proposée :* Thus the measures \(\dd t\otimes\widetilde m_N(t)\) on \([0,1]\times\T\) have total variation at most \(\sqrt{2K}\), and are relatively compact for weak-* convergence. After extraction, \(\dd t\otimes\widetilde m_N(t)\rightharpoonup\mathsf W\) for a signed measure \(\mathsf W\).

#### 554. PDF l. 2223 — tex l. 6789–6796 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Name the precise equation; avoid ambiguous references

*Passage :*
```latex
On each time cell, homogeneity gives
```
*Problème :* The phrase announces a per-cell identity, but the display \eqref{geo:eq:discrete-space-time-action} is the sum over all cells. 'Homogeneity' is not linked to \eqref{geo:eq:action-homogeneity}.

*Correction proposée :* On the \(j\)-th cell, \eqref{geo:eq:action-homogeneity} gives \(\int_{t_j}^{t_{j+1}}\Ac(\bar\mu_h^j,m^j/h)\,\dd t=h^{-1}\Ac(\bar\mu_h^j,m^j)\). Summing over \(j\) gives

#### 555. PDF l. 2225 — tex l. 6797–6799 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Avoid ambiguous references; §6 Say why a step is taken

*Passage :*
```latex
exactly, so passing to the limit there shows that the limit measures satisfy the equation.
```
*Problème :* The passage to the limit in \eqref{geo:eq:continuity-weak} is asserted without saying which convergences are used (uniform convergence of \mu_N, weak-* convergence of dt\otimes\widetilde m_N) and why \Lc^*\varphi is an admissible test function (continuity from \eqref{geo:eq:Lstar-bound}, proved only later at line 7057).

*Correction proposée :* exactly. For \(\varphi\in C_c^\infty((0,1)\times\T)\), \eqref{geo:eq:Lstar-bound} gives \(\Lc^*\varphi\in C([0,1]\times\T)\). Uniform convergence of \(\mu_N\) and weak-* convergence of \(\dd t\otimes\widetilde m_N\) therefore pass both terms of \eqref{geo:eq:continuity-weak} to the limit, so \((\mu,\mathsf W)\) satisfies \eqref{geo:eq:continuity-weak}.

#### 556. PDF l. 2232 — tex l. 6814–6817 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Remove a notation collision by changing a symbol; §6 Say why a step is taken

*Passage :*
```latex
\(\eta_\ell\downarrow0\) and \(a_\ell\downarrow0\), with \(a_\ell<1/4\).  For every \(\ell\), choose an admissible momentum \(m^\ell\) such that
```
*Problème :* In Step 2 the superscript of m means both the approximation index \ell (m^\ell, \widehat m^\ell) and the time-cell index (m^{K+i}, m^j).

*Correction proposée :* Write the continuum momenta \(m^{(\ell)}\) and \(\widehat m^{(\ell)}\) (and \(\widehat\mu^{(\ell)}\)), and keep plain superscripts for cell indices.

#### 557. PDF l. 2238 — tex l. 6835–6835 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §3 Register and wording (no vague wording); §6 State feasibility explicitly

*Passage :*
```latex
Fix \(\ell\) temporarily.  For \(N\) large, let
```
*Problème :* 'temporarily' is informal. 'N large' hides the needed condition 2\lceil a_\ell N\rceil<N (so that J\ge1), which appears only at line 7014.

*Correction proposée :* Fix \(\ell\). For every \(N\) with \(2\lceil a_\ell N\rceil<N\), so that \(J\ge1\), let

#### 558. PDF l. 2238 (Step 1: 2205, 2212) — tex l. 6835–6844 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols

*Passage :*
```latex
K=\lceil a_\ell N\rceil,   \qquad   \delta=Kh,
```
*Problème :* Within the same proof, K is a bound on the total discrete action in Step 1 (6746, 6751) and an integer number of connector cells in Step 2. Likewise, δ is the equicontinuity scale in Step 1 (6764) and the connector duration Kh in Step 2.

*Correction proposée :* In Step 1, rename the action bound \(\bar A\) (in \(\sum_je_j\le\bar A\), \(C_\Lc\sqrt{2\bar A}\), \(\sqrt{2h\bar A}\), \(\sqrt{2\bar A}\)) and the equicontinuity scale \(\theta\). Keep \(K\) and \(\delta\) for Step 2.

#### 559. PDF l. 2244 — tex l. 6863–6874 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §3 Register and wording (formulas instead of verbal mathematics; no vague wording)

*Passage :*
```latex
the densities \(P_\delta\widehat\mu^\ell_s\) have a common positive floor and uniform time derivatives when \(N\) is large, because
```
*Problème :* 'uniform time derivatives' does not say which derivatives are bounded or uniformly in which variables. 'When N is large' is unnecessary, since \delta=\lceil a_\ell N\rceil/N\ge a_\ell for every N. 'For example' introduces the one bound that is actually used later, the trapezoidal error.

*Correction proposée :* Since \(\delta\ge a_\ell\) for every \(N\), the factorization \(P_\delta=P_{a_\ell}P_{\delta-a_\ell}\) gives, for all \(N\) and \(s\in[0,1]\), \(P_\delta\widehat\mu^\ell_s\ge\min_\T\pi_{a_\ell}\) and, for \(k=1,2\), \(\|\partial_s^kP_\delta\widehat\mu^\ell_s\|_\infty\le\|\pi_{a_\ell}\|_\infty\sup_s|\partial_s^k\widehat\mu^\ell_s|(\T)<\infty\) by \eqref{geo:eq:inner-time-derivatives}. Replace "For example," by "For \(k=2\),".

#### 560. PDF l. 2251 — tex l. 6886–6886 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Base style (delete announcements)

*Passage :*
```latex
We give the cell calculation explicitly.
```
*Problème :* Announcement sentence with no mathematical content.

*Correction proposée :* Delete the sentence; begin with "Put \(\rho_s=\dots\)".

#### 561. PDF l. 2259 — tex l. 6922–6929 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §6 Detailed derivations, no skipped steps

*Passage :*
```latex
and the positive floor therefore gives a constant \(C_\ell\), independent of \(N\), such that
```
*Problème :* C_\ell is not given explicitly, and the reader must reconstruct how the lower bound converts the additive trapezoidal error into a multiplicative factor.

*Correction proposée :* Since \(\tfrac12(\mu_h^{K+i}+\mu_h^{K+i+1})\ge\min_\T\pi_{a_\ell}\), the additive error is at most a multiple of this density, and the bound holds with \(C_\ell:=S_\ell/(12\min_\T\pi_{a_\ell})\), where \(S_\ell:=\|\pi_{a_\ell}\|_\infty\sup_s|\partial_{ss}\widehat\mu^\ell_s|(\T)\); \(C_\ell\) is independent of \(N\).

#### 562. PDF l. 2261-2263 — tex l. 6930–6941 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Name the precise equation; §6 Say why a step is taken

*Passage :*
```latex
Here we also used the contraction \eqref{geo:eq:action-contraction}.
```
*Problème :* The step from \widetilde\mu_h^i to the midpoint density uses monotonicity \eqref{geo:eq:action-monotonicity} and homogeneity \eqref{geo:eq:action-homogeneity}, neither of which is cited. The contraction is added as an afterthought after the conclusion.

*Correction proposée :* Replace "Combining this inequality with \eqref{geo:eq:middle-cell-jensen}, and then summing over \(i\), yields" and "Here we also used the contraction \eqref{geo:eq:action-contraction}." by: "By \eqref{geo:eq:action-monotonicity} and \eqref{geo:eq:action-homogeneity}, the last inequality gives \(\Ac(\tfrac12(\mu_h^{K+i}+\mu_h^{K+i+1}),m^{K+i})\le(1+C_\ell J^{-2})\Ac(\widetilde\mu_h^i,m^{K+i})\). Combining this with \eqref{geo:eq:middle-cell-jensen}, summing over \(i\), and using \(\int_0^1\Ac(\rho_s,w_s)\,\dd s\le I_\ell\) from \eqref{geo:eq:action-contraction} yields" (keep the display \eqref{geo:eq:middle-discrete-bound}).

#### 563. PDF l. 2263-2265 — tex l. 6941–6951 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §4 Define every object before using it

*Passage :*
```latex
where \(\mu_{\ell,N}\) is the affine interpolation of the constructed nodes.
```
*Problème :* 'Adding the connector estimates' does not cite \eqref{geo:eq:discrete-semigroup-cost} nor \eqref{geo:eq:middle-discrete-bound}, and the bound on each connector (\Theta_*\delta) is not stated.

*Correction proposée :* Adding \eqref{geo:eq:discrete-semigroup-cost} for the initial connector and for the reversed final connector, each of cost at most \(\Theta_*\delta\), to \eqref{geo:eq:middle-discrete-bound} gives \eqref{geo:eq:full-recovery-bound}, where \(\mu_{\ell,N}\) is the affine interpolation of the constructed nodes.

#### 564. PDF l. 2265-2269 — tex l. 6952–6963 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Base style (delete announcements); §3 Register and wording (no vague wording); §6 Say why a step is taken

*Passage :*
```latex
Two facts will be used repeatedly: convolution with a probability measure does not increase \(\|\cdot\|_{C^q}\), so that \(d_{-q}(P_s\alpha,P_s\eta)\le d_{-q}(\alpha,\eta)\), and the semigroup approximation is uniform over the varying probability measures,
```
*Problème :* 'Two facts will be used repeatedly' is an announcement; the 'uniform over the varying probability measures' wording is vague; the limit in \eqref{geo:eq:uniform-semigroup-approximation} does not name its variable (a\downarrow0); the d_{-q} contraction has no label, so 'the contraction' at 6983 and 6986 is ambiguous with \eqref{geo:eq:action-contraction}.

*Correction proposée :* Label \(d_{-q}(P_s\alpha,P_s\beta)\le d_{-q}(\alpha,\beta)\) (e.g. geo:eq:dq-contraction), which holds because convolution with a probability measure does not increase \(\|\cdot\|_{C^q}\). Then write: "For every \(a>0\), \eqref{geo:eq:uniform-semigroup-approximation} holds because every \(\varphi\) with \(\|\varphi\|_{C^q}\le1\) is 1-Lipschitz for \(d_\T\); its right side tends to 0 as \(a\downarrow0\) because \(\pi_a\rightharpoonup\delta_0\) by \ref{geo:hyp:regularizing-semigroup}." Replace 'will be used repeatedly' by 'We use'.

#### 565. PDF l. 2270-2275 — tex l. 6964–6989 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Avoid ambiguous references; §6 Detailed derivations, no skipped steps

*Passage :*
```latex
both are uniform in \(\delta\) and control the affine interpolation error at scale \(h\).
```
*Problème :* 'these interpolants' (6964) refers to \mu_{\ell,N}, which was defined in a sentence placed before the 'Two facts' paragraph. 'the contraction' (6983, 6986) means the d_{-q} contraction, but at 6941 it meant \eqref{geo:eq:action-contraction}. 'control the affine interpolation error at scale h' leaves out the comparison between the node time (K+i)h, where \widehat\mu^\ell is evaluated at i/J, and the reparametrized time ((K+i)h-a_\ell)/(1-2a_\ell) used in \zeta^\ell.

*Correction proposée :* Write "For fixed \(\ell\), \(\mu_{\ell,N}\to\zeta^\ell\) in \(\mathcal X\) as \(N\to\infty\)", cite the labelled d_{-q} contraction by number, and replace the last clause by: "Since \(|i/J-((K+i)h-a_\ell)/(1-2a_\ell)|\le Ch\), and the two bounds above are uniform in \(\delta\), \(\sup_t d_{-q}(\mu_{\ell,N}(t),\zeta^\ell_t)\to0\)."

#### 566. PDF l. 2275 — tex l. 6990–7004 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Base style (connected argument; name the precise bound)

*Passage :*
```latex
\eqref{geo:eq:regularized-inner-bound} imply \[   d_{\mathcal X}(\zeta^\ell,\mu)\longrightarrow0. \] Indeed,
```
*Problème :* The limit does not name its variable (\ell\to\infty). The justification follows the pattern 'X imply Y. Indeed, A, so, together with B and C, these estimates prove …', in which 'these estimates' is ambiguous and the triangle inequality behind it is not written.

*Correction proposée :* As \(\ell\to\infty\), \(d_{\mathcal X}(\zeta^\ell,\mu)\to0\). On the middle interval, with \(s=(t-a_\ell)/(1-2a_\ell)\), \(d_{-q}(\zeta^\ell_t,\mu_t)\le\sup_\lambda d_{-q}(P_{a_\ell}\lambda,\lambda)+d_{\mathcal X}(\widehat\mu^\ell,\mu)+d_{-q}(\mu_s,\mu_t)\). The three terms tend to 0 by \eqref{geo:eq:uniform-semigroup-approximation}, by \eqref{geo:eq:regularized-inner-bound}, and by uniform continuity of \(\mu\) with \(|s-t|\le a_\ell/(1-2a_\ell)\).

#### 567. PDF l. 2281 — tex l. 7004–7010 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
put \(s=t\), \(i=0\) at the initial end and \(s=1-t\), \(i=1\) at the final end, and use
```
*Problème :* i is the middle-cell index (6850-6858, s_i=i/J), and s is the time variable of \widehat\mu^\ell_s. Both are reused here, with new meanings, as the endpoint label i\in\{0,1\} and the semigroup time.

*Correction proposée :* On \([0,a_\ell]\), \(d_{-q}(P_t\mu^0,\mu_t)\le d_{-q}(P_t\mu^0,\mu^0)+d_{-q}(\mu^0,\mu_t)\); on \([1-a_\ell,1]\), the same bound holds with \(P_{1-t}\mu^1\) and \(\mu^1\). Both terms tend to 0 uniformly in \(t\) as \(\ell\to\infty\), by \eqref{geo:eq:uniform-semigroup-approximation} and the uniform continuity of \(\mu\).

#### 568. PDF l. 2284-2287 — tex l. 7012–7022 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §3 Concise; §1 Base style

*Passage :*
```latex
After increasing them once more, assume \(N_{\ell+1}>N_\ell\), and put
```
*Problème :* Redundant: the N_\ell were already chosen increasing at line 7012.

*Correction proposée :* Delete "After increasing them once more, assume \(N_{\ell+1}>N_\ell\), and"; write "Put".

#### 569. PDF l. 2293 — tex l. 7039–7040 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Base style (delete asides); §8 Claims

*Passage :*
```latex
For completeness, the continuum infimum is attained by the direct method.
```
*Problème :* 'For completeness' presents as optional a statement that is part of Theorem B1.2 ('The continuum infimum … are attained').

*Correction proposée :* The continuum infimum is attained, by the direct method.

#### 570. PDF l. 2294-2295 — tex l. 7040–7047 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §4 One stable term for each object; §1 Remove a notation collision

*Passage :*
```latex
every bounded-action admissible family satisfies
```
*Problème :* Definition geo:def:admissible-pair defines an 'admissible pair', not a 'family'. In the display, q is the integration variable (\mu_q, m_q, \dd q), but q=r+2 was defined at line 6952 in the same proof.

*Correction proposée :* every admissible pair \((\mu,m)\) with finite action satisfies \(d_{-(r+2)}(\mu_t,\mu_s)\le C_\Lc\sqrt{2|t-s|\int_s^t\Ac(\mu_u,m_u)\,\dd u}\).

#### 571. PDF l. 2297-2299 — tex l. 7050–7058 — mineur — J.2 Regularization and endpoint connectors
*Règle :* §1 Organise as derivation then conclusion; §1 Remove a notation collision

*Passage :*
```latex
Sequential weak compactness and lower semicontinuity give a discrete minimizer.  The affine constraints are closed under this convergence:
```
*Problème :* The conclusion (a discrete minimizer exists) comes before one of its premises (the constraints pass to the limit). The minimizing-sequence index n is written as a subscript on m (m_n), the slot used for the time variable in m_t. The discrete momenta are m^j, so the cell index is lost.

*Correction proposée :* Fix such \(N\) and a minimizing sequence \((\mu_{h,(n)}^j,m_{(n)}^j)_n\). The nodes lie in the compact set \(\Pp(\T)^{N-1}\), and \eqref{geo:eq:action-cs} bounds \(|m_{(n)}^j|(\T)\) uniformly in \(n\). After extraction, both converge weakly. For smooth \(\varphi\), \(\Lc^*\varphi\in C(\T)\) by \ref{geo:hyp:order}, so the constraints \(\Lc m^j=\mu_h^{j+1}-\mu_h^j\) pass to the limit. Lower semicontinuity of \(\Ac\) then shows that the limit is a discrete minimizer.

#### 572. PDF l. 2310 — tex l. 7081–7082 — mineur — J.4 The periodic heat operator
*Règle :* §6 Detailed derivations; §1 Name the precise hypothesis

*Passage :*
```latex
The symbol \(\mathfrak p(k)=-4\pi^2k^2\) also satisfies \ref{geo:hyp:real}--\ref{geo:hyp:order}.
```
*Problème :* The constants for which (G2) holds are not given.

*Correction proposée :* The symbol \(\mathfrak p(k)=-4\pi^2k^2\) is real and even with \(\mathfrak p(0)=0\), so \ref{geo:hyp:real} holds, and \ref{geo:hyp:order} holds with \(r=2\) and \(C=4\pi^2\), since \(|\mathfrak p(k)|\le4\pi^2(1+|k|)^2\).

#### 573. PDF l. 2310-2311 — tex l. 7083–7083 — mineur — J.4 The periodic heat operator
*Règle :* §1 Name the precise quantity

*Passage :*
```latex
It remains only to note that the continuum value is finite.
```
*Problème :* 'the continuum value' does not name the quantity or the endpoints. 'only to note' understates a step that requires a construction.

*Correction proposée :* It remains to prove \(\mathsf G_{\partial_{xx}}(\mu^0,\mu^1)<\infty\) for arbitrary \(\mu^0,\mu^1\in\Pp(\T)\).

#### 574. PDF l. 2317-2318 — tex l. 7103–7106 — mineur — J.4 The periodic heat operator
*Règle :* §3 Exact terms

*Passage :*
```latex
if \(w\) is its smooth periodic mean-zero inverse, then
```
*Problème :* w is not an 'inverse' of the function \rho_1-\rho_0. It is the solution of \partial_{xx}w=\rho_1-\rho_0, that is, the image of \rho_1-\rho_0 under the inverse of \partial_{xx} on mean-zero functions.

*Correction proposée :* let \(w\) be the smooth periodic mean-zero solution of \(\partial_{xx}w=\rho_1-\rho_0\); then

### K Proof of the modified JKO limit

#### 575. PDF l. 2422 — tex l. 7384–7394 — MAJEUR — K.3 A priori estimates and time compactness
*Règle :* §8 No claim stronger than the evidence; §4 Define every object

*Passage :*
```latex
Then, on $(0,+\infty)\times\Torus$,
```
*Problème :* Proposition K.4 gives the Euler system only for steps where the floor (P) holds. (P) holds for k\tau\le T and for τ small depending on T, so for a fixed τ, \eqref{jko:eq:discrete-continuity}–\eqref{jko:eq:interpolated-HJ} are not proved on all of (0,+\infty). In addition, \lambda_\tau(t) is never defined; only \lambda_{k+1}^\tau is.

*Correction proposée :* Add \(\lambda_\tau(t):=\lambda_{k+1}^\tau\) for \(t\in(k\tau,(k+1)\tau]\) to \eqref{jko:eq:all-interpolants}, and write: "Then, for every \(T>0\) and every \(\tau\in(0,1]\) for which \eqref{jko:eq:floor} holds at horizon \(T+1\), on \((0,T)\times\Torus\),".

#### 576. PDF l. 2483-2484 — tex l. 7559–7561 — MAJEUR — K.4 Strong compactness of the densities
*Règle :* §3 Exact terms (say exactly what a step uses); §6 Verify the mathematics

*Passage :*
```latex
If $a,b\in[c_T,R]$, strict monotonicity of $f'$ gives
```
*Problème :* Strict monotonicity of f' does not give the Lipschitz bound |a-b|\le m_{T,R}^{-1}|f'(a)-f'(b)|. The bound follows from the mean value theorem and the lower bound f''\ge m_{T,R} on [c_T,R], which is why m_{T,R} is defined just above. The stated reason misleads a reader who checks the step.

*Correction proposée :* If \(a,b\in[c_T,R]\), the mean value theorem and \(f''\ge m_{T,R}\) on \([c_T,R]\) give

#### 577. PDF l. 2491-2495 — tex l. 7580–7589 — MAJEUR — K.4 Strong compactness of the densities
*Règle :* §8 Claims and consistency; §4 Define every object

*Passage :*
```latex
for every $T>0$.  After a diagonal extraction, the same subsequence works for all finite $T$ and converges uniformly in time for the weak topology of probability measures.
```
*Problème :* The first sentence already claims one subsequence valid 'for every T>0'. The second says that a diagonal extraction is needed for 'all finite T'. The order of quantifiers is therefore unclear. The limit ρ is not introduced ('a density ρ'), and the limit of the uniform weak convergence is not named. 'works' is informal.

*Correction proposée :* Every sequence \(\tau_n\downarrow0\) has a subsequence and a density \(\rho\) such that, for every \(T>0\), \(\bar\rho_{\tau_n}\to\rho\) strongly in \(L^1((0,T)\times\Torus)\) and \(\bar\rho_{\tau_n}(t)\to\rho(t)\) weakly in \(\Pcal(\Torus)\), uniformly in \(t\in[0,T]\).

#### 578. PDF l. 2531-2532 — tex l. 7677–7679 — MAJEUR — K.5 Identification of the potential and the flux
*Règle :* §1 Name the precise quantity; §6 Clear presentations of delicate notions; AGENTS.md style: never rely on the reader to infer a change in the meaning of a symbol

*Passage :*
```latex
Here and below, $\nabla^2\xi$ is initially the distributional Hessian
identified by \eqref{jko:eq:hessian-identification}; the weighted $L^2$
representative follows from the flux argument.
```
*Problème :* 'Initially', 'the weighted $L^2$ representative' and 'the flux argument' name nothing precise. The sentence also suggests that $\nabla^2\xi$ changes meaning later. By \eqref{jko:eq:phi-weak}, $\nabla^2\varphi\in L^2((0,T)\times\Torus)$, so \eqref{jko:eq:hessian-identification} already shows that $\nabla^2\xi$ is a function in unweighted $L^2$. A distribution has at most one $L^2$ representative, so there is no second, 'weighted' representative. What the later argument proves is the weighted bound \eqref{jko:eq:limit-regularity} on $\sqrt\rho\,\nabla^2\xi$. That bound does not follow from $\nabla^2\xi\in L^2$, because $\rho$ has no uniform upper bound.

*Correction proposée :* By \eqref{jko:eq:phi-weak}, $\nabla^2\varphi\in L^2((0,T)\times\Torus;\R^{d\times d})$. Hence \eqref{jko:eq:hessian-identification} shows that $\nabla^2\xi$ is a function in $L^2((0,T)\times\Torus;\R^{d\times d})$. Since $\rho$ has no uniform upper bound, this does not give the weighted bound \eqref{jko:eq:limit-regularity}; that bound is proved by \eqref{jko:eq:B-identification} below.

#### 579. PDF l. 2545-2546 — tex l. 7710–7718 — MAJEUR — K.5 Identification of the potential and the flux
*Règle :* §6 Detailed derivations, no skipped steps; §1 Name the precise quantity, equation, bound or hypothesis

*Passage :*
```latex
A second weak--strong pairing gives
\begin{equation}\label{jko:eq:flux-identification}
  Q_{\tau_n}
  =\sqrt{\bar\rho_{\tau_n}}B_{\tau_n}
  \longrightarrow
  \rho\nabla^2\varphi
  =-\rho\nabla^2\xi
  \qquad\text{in distributions}.
```
*Problème :* Equation (130) states convergence only in distributions on (0,T)×T^d, i.e. against test functions compactly supported in the open time interval. In K.6 (lines 7750-7756) it is applied with \nabla^2\zeta for \zeta\in C_c^\infty([0,+\infty)\times\Torus), which need not vanish at t=0. Convergence in distributions does not justify this step. The argument actually gives a stronger mode, weak convergence in L^1, but the text neither states nor proves it. A reader who checks the passage to the limit in K.6 finds a gap. In addition, "a second weak--strong pairing" refers to a first pairing that was never named.

*Correction proposée :* For every $\Psi\in L^\infty((0,T)\times\Torus;\R^{d\times d})$, $\int(Q_{\tau_n}-\sqrt\rho\,B):\Psi=\int(\sqrt{\bar\rho_{\tau_n}}-\sqrt\rho)B_{\tau_n}:\Psi+\int\sqrt\rho\,(B_{\tau_n}-B):\Psi$. The first term is at most $\|\sqrt{\bar\rho_{\tau_n}}-\sqrt\rho\|_{L^2}\|B_{\tau_n}\|_{L^2}\|\Psi\|_{L^\infty}$, which tends to zero by \eqref{jko:eq:sqrt-strong}. The second term tends to zero because $\sqrt\rho\,\Psi\in L^2$ and $B_{\tau_n}\weakto B$. With \eqref{jko:eq:B-identification}, this gives $Q_{\tau_n}\weakto\rho\nabla^2\varphi=-\rho\nabla^2\xi$ weakly in $L^1((0,T)\times\Torus;\R^{d\times d})$. In K.6, cite this convergence with $\Psi=\nabla^2\zeta$.

#### 580. PDF l. 2555-2557 — tex l. 7738–7749 — MAJEUR — K.6 Passage to the limit and initial trace
*Règle :* §6 Detailed derivations, no skipped steps; §3 Formulas instead of verbal mathematics; §1 Name the precise quantity (aussi : §3 Formulas instead of verbal mathematics; §6 Detailed derivations; §1 Name the precise quantity)

*Passage :*
```latex
Let $\zeta\in C_c^\infty([0,+\infty)\times\Torus)$.  Extend the discrete
density to negative times by $\rho_0$.  Testing
\eqref{jko:eq:discrete-continuity} and translating the time difference onto
$\zeta$ shows that
```
*Problème :* The sentence 'Testing (107) and translating the time difference onto zeta shows that' hides a change of variables that produces the initial-datum term; it does not say which interpolant is extended (bar rho_{tau_n}) nor that the extension gives underline rho_{tau_n}(t)=bar rho_{tau_n}(t-tau_n). Limit (131) is a statement about the left-hand side only, so 'testing (107)' is misleading. Severity minor.

*Correction proposée :* Let $\zeta\in C_c^\infty([0,+\infty)\times\Torus)$. Set $\bar\rho_{\tau_n}(t):=\rho_0$ for $t\leq0$, so that $\underline\rho_{\tau_n}(t)=\bar\rho_{\tau_n}(t-\tau_n)$ for every $t>0$. The change of variables $t\mapsto t+\tau_n$ in the term that contains $\underline\rho_{\tau_n}$ gives
\[\int_0^\infty\!\!\int\frac{\bar\rho_{\tau_n}-\underline\rho_{\tau_n}}{\tau_n}\zeta\dd x\dd t=-\int_0^\infty\!\!\int\bar\rho_{\tau_n}(t)\,\frac{\zeta(t+\tau_n)-\zeta(t)}{\tau_n}\dd x\dd t-\frac1{\tau_n}\int_0^{\tau_n}\!\!\int_\Torus\rho_0\,\zeta(t,\cdot)\dd x\dd t.\]
The difference quotient converges to $\partial_t\zeta$ uniformly. Together with \eqref{jko:eq:L1-compactness} on the support of $\zeta$, this gives the limit of the first term, and the last term tends to $\int_\Torus\rho_0\zeta(0,\cdot)\dd x$. Hence (then display (131)).

#### 581. PDF l. 2564-2566 — tex l. 7767–7770 — MAJEUR — K.6 Passage to the limit and initial trace
*Règle :* §8 Claims and consistency (precise hypotheses); §3 No unexplained jargon; §1 Name the precise hypothesis

*Passage :*
```latex
This completes the proof of
\cref{jko:thm:main}.  If the weak solution is unique, every convergent
subsequence has the same limit, and the standard subsequence principle gives
convergence of the entire family.
```
*Problème :* The proof's closing sentence 'If the weak solution is unique' does not name the class stated in the theorem (solutions with the regularity (52) and weak formulation (54)); 'This completes the proof' is placed before the last claim of the theorem (convergence of the whole family) is proved; the convergence of the whole family is not stated in the senses (50)-(51).

*Correction proposée :* Suppose that \eqref{jko:eq:limit-pde} has at most one solution in the class of \cref{jko:thm:main}, namely satisfying \eqref{jko:eq:limit-regularity} and \eqref{jko:eq:weak-formulation} for every $T>0$. Every sequence $\tau_n\downarrow0$ has a subsequence along which \eqref{jko:eq:strong-main} and \eqref{jko:eq:weak-uniform-main} hold, and the limit is this unique $\rho$. A sequence in a metric space whose every subsequence has a further subsequence converging to the same limit converges to that limit. Hence \eqref{jko:eq:strong-main} and \eqref{jko:eq:weak-uniform-main} hold for the whole family as $\tau\to0$. This completes the proof of \cref{jko:thm:main}.

#### 582. PDF l. 2327-2330 — tex l. 7126–7134 — mineur — K.1 The frozen cost and its first variation
*Règle :* §1 Base style (delete announcements); §5 Connect facts to the larger argument

*Passage :*
```latex
The perspective action admits the standard dual representation
```
*Problème :* The dual representation is called "standard" without reference or proof (Lemma J.1, geo:lem:space-time-action, gives the scalar analogue), and "We next record the potential representation of the frozen cost." is an announcement of a later topic.

*Correction proposée :* Replace "admits the standard dual representation" with "admits the dual representation, obtained as in \cref{geo:lem:space-time-action} by completing the square (matrix-valued version)" and delete "We next record the potential representation of the frozen cost."

#### 583. PDF l. 2334-2335 — tex l. 7143–7144 — mineur — K.1 The frozen cost and its first variation
*Règle :* §3 Formulas instead of verbal mathematics; §4 Define every object before using it

*Passage :*
```latex
Because $\rho\geq c$ and the domain is periodic, this norm controls the usual $H^2$ norm after fixing the spatial mean of $\varphi$.
```
*Problème :* 'controls' is verbal mathematics. The second-order Poincaré inequality is used here and at 7256, 7436 and 7458 but is never stated.

*Correction proposée :* State once: "For mean-zero \(\varphi\) on \(\Torus\), \(\|\varphi\|_{H^2}\le C_P\|\nabla^2\varphi\|_{L^2}\) (second-order Poincar\'e inequality); hence, since \(\rho\ge c\), \(\|\varphi\|_{H^2}\le C_Pc^{-1/2}\|\varphi\|_{\dot H^2_\rho}\)." Refer to this inequality at the later uses.

#### 584. PDF l. 2335-2339 — tex l. 7145–7151 — mineur — K.1 The frozen cost and its first variation
*Règle :* §4 Define every object; one stable term for each object; §3 No vague wording

*Passage :*
```latex
A finite-action feasible flux supplies such an extension; any two choices agree on smooth functions and hence, by density, on the completion.  This convention avoids a dimension-dependent pointwise pairing between an arbitrary measure and an $H^2$ function.
```
*Problème :* 'feasible' is never defined (it means \DivDiv\mathsf m=\sigma-\mu). The same object \mathsf m is called 'matrix-valued measure' (3337), 'flux' (7148, 7234) and 'matrix measure' (7183, 7212). In the main text, 'flux' also names \rho\nabla^2\xi (3483). The last sentence is vague: 'dimension-dependent pointwise pairing'.

*Correction proposée :* Define: "A matrix-valued measure \(\mathsf m\) is feasible for \((\mu,\sigma)\) if \(\DivDiv\mathsf m=\sigma-\mu\)." Use "feasible matrix measure" throughout the appendix. Replace the last sentence with: "For \(d\ge4\), elements of \(H^2(\Torus)\) need not be continuous, so \(\langle\sigma-\mu,\eta\rangle\) cannot be defined by integrating \(\eta\) against \(\mu\)."

#### 585. PDF l. 2336-2337 — tex l. 7146–7149 — mineur — K.1 The frozen cost and its first variation
*Règle :* AGENTS.md style: use one stable term for each object

*Passage :*
```latex
finite-action feasible flux supplies such an extension; any two choices agree
```
*Problème :* The matrix-valued measure 𝗆 is the momentum in Sec. B2 (ll. 3330-3353) but a 'flux' here and at l. 7234; 'flux' also denotes ρ∇²ξ (ll. 3483, 3875, 7681) and Q_τ (l. 7378).

*Correction proposée :* Write 'A finite-action feasible momentum supplies such an extension' (l. 7148) and 'to any finite-action momentum for $(\mu,\sigma)$' (l. 7234).

#### 586. PDF l. 2358 — tex l. 7203–7213 — mineur — K.1 The frozen cost and its first variation
*Règle :* §6 Detailed derivations, no skipped steps; §4 Define terms

*Passage :*
```latex
The primal and dual values therefore coincide.
```
*Problème :* 'primal' and 'dual values' are not defined, and the chain of inequalities that proves equality and identifies the maximizer is skipped.

*Correction proposée :* Hence the supremum in \eqref{jko:eq:frozen-duality}, evaluated at \(\eta=\Phi\), equals \(\frac12\int\rho|\nabla^2\Phi|^2\dd x=\Ac(\sigma,\mathsf m_\Phi)\ge\frac12\mathsf D_{\fr}^2(\mu,\sigma)\). With the opposite inequality above, \eqref{jko:eq:frozen-duality} holds, \(\Phi\) is a maximizer, and \(\mathsf m_\Phi\) is optimal in \eqref{jko:eq:frozen-cost}.

#### 587. PDF l. 2364 — tex l. 7230–7236 — mineur — K.1 The frozen cost and its first variation
*Règle :* §3 Formulas instead of verbal mathematics

*Passage :*
```latex
the weights $\rho+sh$ and $\rho$ are uniformly comparable for small $|s|$.
```
*Problème :* 'uniformly comparable for small |s|' is verbal. The threshold s_0, which appears only at line 7243 ('for some s_0>0'), can be defined here.

*Correction proposée :* for \(|s|\le s_0:=c/(2\|h\|_\infty)\), \(\frac12\rho\le\rho+sh\le\frac32\rho\). (Then "for some \(s_0>0\)" at the later display is replaced by "with this \(s_0\)".)

#### 588. PDF l. 2369-2370 — tex l. 7238–7243 — mineur — K.1 The frozen cost and its first variation
*Règle :* §1 Name the precise quantity; avoid ambiguous references

*Passage :*
```latex
Let $\Phi_s$ be the corresponding mean-zero maximizer in \eqref{jko:eq:frozen-duality}.  Its weighted norm is the perturbed cost, hence the preceding competitor gives
```
*Problème :* 'the corresponding' and 'Its weighted norm is the perturbed cost' are imprecise. The identity is \eqref{jko:eq:cost-potential-identity} with weight \rho+sh, while the bound is stated in the \rho-weighted norm.

*Correction proposée :* Let \(\Phi_s\) be the mean-zero potential of \cref{jko:lem:duality} for \((\mu,\sigma_s)\). By \eqref{jko:eq:cost-potential-identity}, \(\int(\rho+sh)|\nabla^2\Phi_s|^2\dd x=\mathsf D_{\fr}^2(\mu,\sigma_s)\). The competitor above bounds the right side uniformly for \(|s|\le s_0\), and \(\rho\le2(\rho+sh)\) gives

#### 589. PDF l. 2372-2378 — tex l. 7244–7258 — mineur — K.1 The frozen cost and its first variation
*Règle :* §1 Base style (delete asides; connected argument)

*Passage :*
```latex
For completeness, the subtracted equation is
```
*Problème :* The convergence \eqref{jko:eq:potential-stability} is first asserted without proof, then proved again 'for completeness' with a stronger rate C|s|. The paragraph states the claim twice. The sentence after the display also begins after a semicolon with a capital letter.

*Correction proposée :* Replace the two passages by: "Subtracting \eqref{jko:eq:weighted-equation} for \(\Phi\) from the corresponding equation for \(\Phi_s\), which has weight \(\rho+sh\), gives \(\int\rho\nabla^2(\Phi_s-\Phi):\nabla^2\eta\dd x=s\int h\eta\dd x-s\int h\nabla^2\Phi_s:\nabla^2\eta\dd x\). Testing with \(\eta=\Phi_s-\Phi\), and using the uniform bound on \(\Phi_s\) and the second-order Poincar\'e inequality, gives \(\|\Phi_s-\Phi\|_{\dot H^2_\rho}\le C|s|\), hence \eqref{jko:eq:potential-stability}."

#### 590. PDF l. 2379-2383 — tex l. 7260–7272 — mineur — K.1 The frozen cost and its first variation
*Règle :* §6 Detailed derivations; §1 Name the precise quantity

*Passage :*
```latex
when $s>0$, with the inequalities reversed after division by $s<0$.
```
*Problème :* The displayed upper bound holds for every small s, not only for s>0; the sign of s matters only after dividing by s, which is not displayed. 'the dual problem at s' is not defined.

*Correction proposée :* Write: "Here 'the dual problem at s' is the supremum \eqref{jko:eq:frozen-duality} with \(\sigma\) replaced by \(\sigma_s\). Both inequalities hold for \(|s|\le s_0\). For \(s>0\), dividing by \(s\) gives \(\int h(\Phi-\frac12|\nabla^2\Phi|^2)\le(G(s)-G(0))/s\le\int h(\Phi_s-\frac12|\nabla^2\Phi_s|^2)\); for \(s<0\), both inequalities are reversed."

#### 591. PDF l. 2388-2389 — tex l. 7285–7286 — mineur — K.2 Existence and discrete Euler equations
*Règle :* §4 Define every object; §5 a procedure is defined by its unknowns, constraints, objective

*Passage :*
```latex
Let $(\rho_n,\mathsf m_n)$ be a minimizing sequence in the formulation that keeps $\mathsf m_n$ explicit.
```
*Problème :* 'the formulation that keeps \mathsf m_n explicit' is never written. The joint problem in (\rho,\mathsf m) has to be stated.

*Correction proposée :* By \eqref{jko:eq:frozen-cost}, \eqref{jko:eq:scheme} has the same infimum as the joint problem: minimize \(\frac1\tau\Ac(\rho\,\dd x,\mathsf m)+\Ec(\rho)\) over pairs \((\rho,\mathsf m)\) with \(\rho\in\Pcal(\Torus)\) and \(\DivDiv\mathsf m=\rho-\mu\). Let \((\rho_n,\mathsf m_n)\) be a minimizing sequence of this joint problem.

#### 592. PDF l. 2390 — tex l. 7288–7289 — mineur — K.2 Existence and discrete Euler equations
*Règle :* §4 Standard names only

*Passage :*
```latex
The perspective Cauchy--Schwarz inequality gives
```
*Problème :* 'perspective Cauchy–Schwarz inequality' is an invented name. It is the Cauchy–Schwarz inequality applied to the density of \mathsf m_n.

*Correction proposée :* Since the action is finite, \(\mathsf m_n=v_n\rho_n\,\dd x\), and the Cauchy--Schwarz inequality gives

#### 593. PDF l. 2395-2398 — tex l. 7294–7308 — mineur — K.2 Existence and discrete Euler equations
*Règle :* §1 Base style (delete asides); §1 Remove a notation collision; §4 Define every object

*Passage :*
```latex
For clarity, the weak-star lower semicontinuous relaxation of the internal energy at $\sigma=\rho\dd x+\sigma^\perp$ is
```
*Problème :* "For clarity" introduces a step the proof needs (lower semicontinuity of the internal energy); the limit measure is called rho and then the density of sigma (sigma was the arrival measure in K.1), sigma^perp is undefined, and "the direct method concludes" is informal.

*Correction proposée :* Let \(\nu\) be the weak limit of \(\rho_n\,\dd x\) and \(\nu=\rho^{\rm ac}\dd x+\nu^\perp\) its Lebesgue decomposition, with \(\nu^\perp\) singular. Since \(f\) is convex and superlinear (E2), the weak-star lower semicontinuous envelope of \(\int f(\rho)\dd x\) is \(\mathcal U(\nu)=\int f(\rho^{\rm ac})\dd x+f^\infty\nu^\perp(\Torus)\), with \(f^\infty=\lim_{r\to\infty}f(r)/r=+\infty\) (add a reference for lower semicontinuity of convex functionals of measures). Since \(\Ec\) of the limit is finite, \(\nu^\perp=0\), so \(\nu=\rho^{\rm ac}\dd x\) and the limit pair is a minimizer.

#### 594. PDF l. 2399 — tex l. 7311–7311 — mineur — K.2 Existence and discrete Euler equations
*Règle :* §8 Keep proved, conditional and empirical statements distinct; §1 Name the precise hypothesis

*Passage :*
```latex
For the rest of the proof, select minimizers satisfying the floor \eqref{jko:eq:floor}.
```
*Problème :* Hypothesis (P) in Section B2 is an assumption on the recursively chosen minimizers \rho_k^\tau. 'select minimizers satisfying the floor' reads as if such a selection were always possible. 'the rest of the proof' does not say which proof, since this is an appendix of several lemmas.

*Correction proposée :* From now on, \((\rho_k^\tau)_k\) is the sequence chosen in \eqref{jko:eq:scheme}, which satisfies \eqref{jko:eq:floor} by assumption.

#### 595. PDF l. 2402-2403 — tex l. 7320–7321 — mineur — K.2 Existence and discrete Euler equations
*Règle :* §3 Register and wording (no vague wording); §1 Name the precise hypothesis

*Passage :*
```latex
For every step covered by the positivity floor, there is a constant
```
*Problème :* 'step covered by the positivity floor' is vague. It should say for which T, τ and k the bound \rho_{k+1}^\tau\ge c_T holds.

*Correction proposée :* Let \(T>0\) and let \(\tau\) be small enough for \eqref{jko:eq:floor} to hold at horizon \(T\). For every \(k\) with \((k+1)\tau\le T\), there is a constant

#### 596. PDF l. 2406-2407 — tex l. 7340–7341 — mineur — K.2 Existence and discrete Euler equations
*Règle :* §4 Define every object; §3 Formulas instead of verbal mathematics

*Passage :*
```latex
every smooth bounded zero-mean perturbation $h$ is admissible with both signs for small amplitude.
```
*Problème :* 'admissible' and 'small amplitude' are not defined.

*Correction proposée :* for every smooth zero-mean \(h\), \(\rho_{k+1}^\tau+sh\) is a probability density bounded below by \(c_T/2\) whenever \(|s|\le c_T/(2\|h\|_\infty)\).

#### 597. PDF l. 2411-2412 — tex l. 7350–7353 — mineur — K.2 Existence and discrete Euler equations
*Règle :* §6 Detailed derivations; §3 Formulas instead of verbal mathematics

*Passage :*
```latex
These estimates provide a dominated difference quotient.
```
*Problème :* The dominating function is not written, so the reader must reconstruct how dominated convergence applies.

*Correction proposée :* By the mean value theorem, for \(|s|\,\|h\|_\infty\le c_T/2\), \(|f(\rho_{k+1}^\tau+sh)-f(\rho_{k+1}^\tau)|/|s|\le C_T\|h\|_\infty(1+f(\rho_{k+1}^\tau))^{1/q}\). The right side is integrable because \(f(\rho_{k+1}^\tau)\in L^1\) and \(1/q<1\), so dominated convergence applies.

#### 598. PDF l. 2426-2427 — tex l. 7396–7398 — mineur — K.3 A priori estimates and time compactness
*Règle :* §3 Register and wording (no vague wording)

*Passage :*
```latex
For every $T>0$, there is $C_T<+\infty$, independent of small $\tau$, such that
```
*Problème :* 'independent of small τ' does not state the range of τ.

*Correction proposée :* For every \(T>0\), there are \(\tau_T>0\) and \(C_T<+\infty\) such that, for every \(\tau\in(0,\tau_T]\),

#### 599. PDF l. 2438-2439 — tex l. 7433–7435 — mineur — K.3 A priori estimates and time compactness
*Règle :* §1 Remove a notation collision by changing a symbol; §6 Say why a step is taken

*Passage :*
```latex
In all estimates on $(0,T)$ we use the floor supplied by \eqref{jko:eq:floor} at horizon $T+1$ and absorb it into the notation $c_T$ and $C_T$.
```
*Problème :* The reason for using the floor at horizon T+1 is not given, and c_T (defined by (P) for horizon T) is silently reused for the constant at horizon T+1.

*Correction proposée :* The last cell meeting \((0,T)\) ends before \(T+\tau\le T+1\). In all estimates on \((0,T)\) we therefore use the floor \eqref{jko:eq:floor} at horizon \(T+1\), and from here on \(c_T\) and \(C_T\) denote the constants obtained in this way.

#### 600. PDF l. 2440-2441 — tex l. 7437–7439 — mineur — K.3 A priori estimates and time compactness
*Règle :* §1 Avoid ambiguous references (name the precise bound)

*Passage :*
```latex
Multiplying the unweighted Hessian estimate by $\tau/2$ proves
```
*Problème :* 'The unweighted Hessian estimate' is not identified by an equation number.

*Correction proposée :* The floor and \eqref{jko:eq:phi-H2-bound} give \(\int_0^T\!\int_{\Torus}|\nabla^2\varphi_\tau|^2\dd x\dd t\le C_T\). Multiplying this bound by \(\tau/2\) proves

#### 601. PDF l. 2444-2450 — tex l. 7445–7461 — mineur — K.3 A priori estimates and time compactness
*Règle :* §1 Remove a notation collision; §3 Exact terms

*Passage :*
```latex
To state the time estimate, use on signed zero-mass measures the norm
```
*Problème :* \sigma now denotes a signed zero-mass measure, but it denoted the arrival probability measure in K.1 and K.2. 'the tests' is informal for test functions.

*Correction proposée :* Use \(\nu\) for the signed zero-mass measure in \eqref{jko:eq:negative-norm} and write "test functions \(\zeta\)" (instead of "tests") in the justification.

#### 602. PDF l. 2462-2463 — tex l. 7495–7496 — mineur — K.4 Strong compactness of the densities
*Règle :* §3 Register and wording (no metaphors); §1 Name the precise equation

*Passage :*
```latex
The estimate on $\varphi_\tau$ is not, by itself, spatial compactness of $\bar\rho_\tau$.  The missing link is the second Euler equation.
```
*Problème :* 'The missing link' is metaphorical, and the estimate and the Euler equation are not cited by number.

*Correction proposée :* The bound \eqref{jko:eq:phi-H2-bound} on \(\varphi_\tau\) does not by itself give compactness of \(\bar\rho_\tau\) in \(L^1\). Equation \eqref{jko:eq:interpolated-HJ} transfers the spatial regularity of \(\varphi_\tau\) to \(f'(\bar\rho_\tau)\) (\cref{jko:lem:fprime-translations}), and the strict convexity of \(f\) transfers it to \(\bar\rho_\tau\) (\cref{jko:lem:rho-space-translations}).

#### 603. PDF l. 2463-2465 — tex l. 7497–7503 — mineur — K.4 Strong compactness of the densities
*Règle :* §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
For $y\in\Torus$, write $(T_yu)(x)=u(x+y)$.
```
*Problème :* T_y (translation operator) and T (time horizon) appear together in the same formulas, e.g. \|T_yf'(\bar\rho_\tau)-f'(\bar\rho_\tau)\|_{L^1((0,T)\times\Torus)}.

*Correction proposée :* Rename the translation operator, e.g. \((\mathsf S_yu)(x)=u(x+y)\), in \cref{jko:lem:fprime-translations,jko:lem:rho-space-translations} and in the proof of \cref{jko:prop:strong-compactness}.

#### 604. PDF l. 2464 — tex l. 7499–7500 — mineur — K.4 Strong compactness of the densities
*Règle :* §3 Exact terms; §4 One stable term for each object

*Passage :*
```latex
\begin{lemma}[Spatial translations of the first variation]
```
*Problème :* The title says 'first variation' but the lemma concerns f'(\bar\rho_\tau) only, which is the first variation of the internal energy alone.

*Correction proposée :* \begin{lemma}[Spatial translations of \(f'(\bar\rho_\tau)\)]

#### 605. PDF l. 2466 — tex l. 7509–7509 — mineur — K.4 Strong compactness of the densities
*Règle :* §3 Exact terms

*Passage :*
```latex
Translate \eqref{jko:eq:interpolated-HJ} in space and subtract it from itself.
```
*Problème :* 'subtract it from itself' would give 0. What is meant is subtracting the untranslated equation from the translated one.

*Correction proposée :* Subtract \eqref{jko:eq:interpolated-HJ} at \((t,x)\) from the same equation at \((t,x+y)\).

#### 606. PDF l. 2473 — tex l. 7529–7529 — mineur — K.4 Strong compactness of the densities
*Règle :* §1 Avoid ambiguous references ("the result")

*Passage :*
```latex
Combining these estimates proves the claim.
```
*Problème :* 'the claim' instead of the equation number.

*Correction proposée :* Combining these three bounds proves \eqref{jko:eq:fprime-translation-bound}.

#### 607. PDF l. 2485-2487 — tex l. 7563–7567 — mineur — K.4 Strong compactness of the densities
*Règle :* §3 Exact terms (no vague qualifiers)

*Passage :*
```latex
On the complementary set one has the sharper pointwise bound
```
*Problème :* 'sharper' is wrong: the bound a1_{a>R}+b1_{b>R} is not comparable with the previous bound; it is a different bound, used on a different set.

*Correction proposée :* On the set where \(\max(a,b)>R\), use instead the pointwise bound

#### 608. PDF l. 2496-2497 — tex l. 7592–7593 — mineur — K.4 Strong compactness of the densities
*Règle :* §1 Base style (delete announcements); §3 No metaphorical or vague wording; §4 Standard names only (aussi : §1 Remove a notation collision by changing a symbol)

*Passage :*
```latex
We give the standard mollification argument that upgrades the negative time modulus to an $L^1$ modulus.
```
*Problème :* Announcement. 'upgrades' is informal, and 'negative time modulus' is an invented name for \eqref{jko:eq:time-modulus} in the norm \eqref{jko:eq:negative-norm}.

*Correction proposée :* Spatial mollification converts the estimate \eqref{jko:eq:time-modulus}, stated in the norm \eqref{jko:eq:negative-norm}, into an \(L^1\) time-translation estimate.

#### 609. PDF l. 2500 — tex l. 7602–7603 — mineur — K.4 Strong compactness of the densities
*Règle :* §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
For a time shift $h>0$, convolution and \cref{jko:lem:time-compactness} give,
```
*Problème :* In this appendix, h is the zero-mean density perturbation (7218-7271, 7340-7363). It is reused here for a time shift.

*Correction proposée :* Write the time shift as \(\vartheta>0\) (or rename the perturbation in K.1-K.2).

#### 610. PDF l. 2506-2507 — tex l. 7620–7622 — mineur — K.4 Strong compactness of the densities
*Règle :* §3 Formulas instead of verbal mathematics

*Passage :*
```latex
this gives a time-translation modulus in $L^1$, in the order $n\to\infty$, then $h\to0$, then $\varepsilon\to0$.
```
*Problème :* The conclusion is given in words. The reader has to reconstruct the iterated limit that the Fréchet–Kolmogorov criterion needs.

*Correction proposée :* this gives \(\lim_{\varepsilon\downarrow0}\lim_{h\downarrow0}\limsup_{n\to\infty}\int_0^{T-h}\|\bar\rho_{\tau_n}(t+h)-\bar\rho_{\tau_n}(t)\|_{L^1(\Torus)}\dd t=0\), where the left side does not depend on \(\varepsilon\).

#### 611. PDF l. 2508-2509 — tex l. 7624–7626 — mineur — K.4 Strong compactness of the densities
*Règle :* §1 Name the precise equation; §6 No skipped steps

*Passage :*
```latex
The spatial translation estimate, time translation estimate, and uniform integrability yield relative compactness in $L^1$ by the Fr\'echet--Kolmogorov criterion.
```
*Problème :* The estimates are not cited by number. Both moduli are stated with \limsup_n, while the Fréchet–Kolmogorov criterion needs them uniformly in n. The reduction (each fixed \bar\rho_{\tau_n} is in L^1, so finitely many n can be added) is skipped.

*Correction proposée :* Since each \(\bar\rho_{\tau_n}\in L^1\), the asymptotic bounds \eqref{jko:eq:rho-translation-limit} and the time-translation bound above give translation estimates uniform in \(n\). With the uniform integrability of \cref{jko:lem:rho-space-translations}, the Fr\'echet--Kolmogorov criterion gives relative compactness in \(L^1((0,T)\times\Torus)\).

#### 612. PDF l. 2510-2514 — tex l. 7627–7634 — mineur — K.4 Strong compactness of the densities
*Règle :* §4 Define every object; §6 No skipped steps

*Passage :*
```latex
For the uniform-in-time statement, linearly interpolate the grid values in the vector space of signed measures.  The interpolant remains in $\Pcal(\Torus)$,
```
*Problème :* The interpolant has no symbol. The proof never shows that the uniform weak limit given by Arzelà–Ascoli is the L^1 limit ρ, which Theorem B2.1 claims in \eqref{jko:eq:weak-uniform-main}. 'treats all finite time horizons' is vague.

*Correction proposée :* Name the interpolant \(\widetilde\rho_{\tau_n}\) (affine in \(t\) on each cell). After Arzel\`a--Ascoli, add: "Its uniform weak limit equals \(\rho(t)\) for almost every \(t\) by \eqref{jko:eq:L1-compactness}, and for every \(t\) by weak continuity." Replace the last sentence with: "A diagonal extraction over \(T\in\mathbb N\) gives one subsequence for all \(T>0\)."

#### 613. PDF l. 2515 — tex l. 7637–7720 — mineur — K.5 Identification of the potential and the flux
*Règle :* §1 Use few headings, each naming its subject; one topic per paragraph; delete announcements

*Passage :*
```latex
\subsection{Identification of the potential and the flux}
```
*Problème :* Subsection K.5 also proves the energy inequality \eqref{jko:eq:limit-energy-inequality} (lines 7720-7734). That proof is not an identification of the potential or of the flux, so the heading does not name the content. 'We also record the energy inequality' presents a proof step as an addendum and does not cite the equation that is proved.

*Correction proposée :* Move lines 7720-7734 to a separate subsection titled 'Energy inequality', or rename K.6 and K.5 so that each heading names its content. Open the paragraph with 'We prove \eqref{jko:eq:limit-energy-inequality}.'

#### 614. PDF l. 2516-2521 — tex l. 7639–7651 — mineur — K.5 Identification of the potential and the flux
*Règle :* §6 Detailed derivations, no skipped steps; §1 Connected argument; AGENTS.md style: one stable term for each object

*Passage :*
```latex
Fix the subsequence from \cref{jko:prop:strong-compactness}.  The lower floor
passes to the limit, so $\rho\geq c_T$ almost everywhere on $(0,T)\times
\Torus$.  After a further subsequence, $\bar\rho_{\tau_n}\to\rho$ almost
everywhere.  By \eqref{jko:eq:fprime-growth} and
\eqref{jko:eq:internal-energy-bound},
```
*Problème :* The floor is said to 'pass to the limit' before the a.e. convergence that justifies it is obtained. The bound \eqref{jko:eq:fprime-Lq} uses \eqref{jko:eq:fprime-growth}, valid only for r>=c, hence the floor and (E3) with c=c_T, which the text does not say. Vitali's hypotheses (a.e. convergence of f'(\bar\rho_{\tau_n}) by continuity of f' on [c_T,+infty) from (E2), and uniform integrability from a bound in L^q with q>1 on a set of finite measure) are not stated. The floor (P) is called 'lower floor' here and 'positivity floor' at line 7694.

*Correction proposée :* Fix the subsequence from \cref{jko:prop:strong-compactness} and extract a further subsequence such that $\bar\rho_{\tau_n}\to\rho$ almost everywhere on $(0,T)\times\Torus$. Since $\bar\rho_{\tau_n}\geq c_T$ almost everywhere by \eqref{jko:eq:floor}, also $\rho\geq c_T$ almost everywhere. Since $\bar\rho_{\tau_n}\geq c_T$, assumption (E3) with $c=c_T$ and \eqref{jko:eq:internal-energy-bound} give \eqref{jko:eq:fprime-Lq}. Because $q_{c_T}>1$ and $(0,T)\times\Torus$ has finite measure, \eqref{jko:eq:fprime-Lq} shows that $(f'(\bar\rho_{\tau_n}))_n$ is uniformly integrable. Because $f'$ is continuous on $[c_T,+\infty)$ by (E2), $f'(\bar\rho_{\tau_n})\to f'(\rho)$ almost everywhere. Vitali's theorem then gives \eqref{jko:eq:fprime-strong}. Write 'the floor \eqref{jko:eq:floor}' in place of 'lower floor' and 'positivity floor' (also line 7694).

#### 615. PDF l. 2522-2523 — tex l. 7652–7656 — mineur — K.5 Identification of the potential and the flux
*Règle :* §3 Exact terms; §1 Name the precise hypothesis

*Passage :*
```latex
Also, smoothness of $W$ and \eqref{jko:eq:L1-compactness} imply
```
*Problème :* Hypothesis (E1) gives only W in C^2(T^d), not smoothness, and the estimate behind \eqref{jko:eq:convolution-strong} is not written.

*Correction proposée :* By (E1), $W\in C^2(\Torus)$, hence $\|W*(\bar\rho_{\tau_n}(t)-\rho(t))\|_{C^2(\Torus)}\leq\|W\|_{C^2(\Torus)}\|\bar\rho_{\tau_n}(t)-\rho(t)\|_{L^1(\Torus)}$ for every $t$. Integration in $t$ and \eqref{jko:eq:L1-compactness} give

#### 616. PDF l. 2526-2528 — tex l. 7663–7670 — mineur — K.5 Identification of the potential and the flux
*Règle :* §1 Remove a notation collision by changing a symbol; §4 Different objects, different symbols

*Passage :*
```latex
Test \eqref{jko:eq:interpolated-HJ} against any smooth
$\eta(t,x)$ whose spatial mean is zero for each $t$.
```
*Problème :* In the same appendix, $\eta$ also denotes the spatial mollifier $\eta_\varepsilon$ (lines 7593-7610) and the test functions in $\dot H^2_\rho$ (lines 7146-7255). Here it denotes a third object, a space-time test function with zero spatial mean.

*Correction proposée :* Use a symbol not otherwise used in Appendix K for this space-time test function, for instance $\psi(t,x)$ (not used elsewhere in the paper), at lines 7664 and 7670.

#### 617. PDF l. 2526-2529 — tex l. 7663–7672 — mineur — K.5 Identification of the potential and the flux
*Règle :* §3 Formulas instead of verbal mathematics; §6 Detailed derivations

*Passage :*
```latex
The term
$\lambda_{\tau_n}(t)$ vanishes.
```
*Problème :* 'The term $\lambda_{\tau_n}(t)$ vanishes' states that a function vanishes, whereas only its pairing with the zero-mean test function is zero; the step from the integral identity to 'Hence $\varphi+\xi$ depends only on time' is not given.

*Correction proposée :* Since $\int_{\Torus}\eta(t,x)\dd x=0$ for every $t$, the term $\int_0^T\lambda_{\tau_n}(t)\int_{\Torus}\eta(t,x)\dd x\dd t$ is zero. (After the display:) The function $\varphi+\xi+(V-V)$ ... i.e. $g:=\varphi+\xi\in L^1((0,T)\times\Torus)$ satisfies $\int g\,\eta=0$ for every smooth $\eta$ with zero spatial mean for each $t$. Hence $g(t,x)$ equals its spatial mean $\int_{\Torus}g(t,y)\dd y$ for almost every $(t,x)$, so $\varphi+\xi$ depends only on $t$.

#### 618. PDF l. 2529-2530 — tex l. 7672–7676 — mineur — K.5 Identification of the potential and the flux
*Règle :* §4 Different objects, different symbols; §1 Remove a notation collision by changing a symbol

*Passage :*
```latex
\nabla^2\varphi=-\nabla^2\xi
```
*Problème :* $\xi$ is the chemical potential \eqref{jko:eq:chemical-potential} in Part B and this appendix. In Part A, $\xi$ is the code momentum rate $\xi=-m/h$ (lines 945, 6137 and the geodesic IPM algorithm). One symbol denotes two unrelated objects in the same paper.

*Correction proposée :* Rename the code momentum rate $\xi=-m/h$ of Part A (lines 945, 6137-6161, 6443) with a symbol not used elsewhere, so that $\xi$ denotes only the chemical potential \eqref{jko:eq:chemical-potential}.

#### 619. PDF l. 2533-2534 — tex l. 7681–7682 — mineur — K.5 Identification of the potential and the flux
*Règle :* §1 Name the precise quantity; AGENTS.md style: name the precise quantity

*Passage :*
```latex
It remains to identify the product in the flux without assuming a uniform
upper bound for the densities.
```
*Problème :* 'The product in the flux' does not name the object. The text should say that the limit of $Q_{\tau_n}=\bar\rho_{\tau_n}\nabla^2\varphi_{\tau_n}$ of \eqref{jko:eq:all-interpolants} is sought. It should also state why the identification is not immediate: $\bar\rho_{\tau_n}$ converges strongly only in $L^1$, and $\nabla^2\varphi_{\tau_n}$ converges only weakly in $L^2$.

*Correction proposée :* It remains to identify the limit of $Q_{\tau_n}=\bar\rho_{\tau_n}\nabla^2\varphi_{\tau_n}$ of \eqref{jko:eq:all-interpolants}. In this product, $\bar\rho_{\tau_n}$ converges strongly only in $L^1$, $\nabla^2\varphi_{\tau_n}$ converges only weakly in $L^2$, and $\bar\rho_{\tau_n}$ has no uniform upper bound. Define

#### 620. PDF l. 2536-2537 — tex l. 7687–7693 — mineur — K.5 Identification of the potential and the flux
*Règle :* §1 Name the precise bound or equation

*Passage :*
```latex
The action estimate bounds $B_{\tau_n}$ in $L^2$, so, along a subsequence,
$B_{\tau_n}\weakto B$ in $L^2$.
```
*Problème :* 'The action estimate' does not cite an equation. The bound is \eqref{jko:eq:action-bound}, and the identity behind it ($|B_{\tau_n}|^2=\bar\rho_{\tau_n}|\nabla^2\varphi_{\tau_n}|^2$) is not written. The space $L^2$ is given without domain or target here and in \eqref{jko:eq:sqrt-strong}.

*Correction proposée :* By \eqref{jko:eq:action-bound}, $\|B_{\tau_n}\|^2_{L^2((0,T)\times\Torus)}=\int_0^T\!\!\int_{\Torus}\bar\rho_{\tau_n}|\nabla^2\varphi_{\tau_n}|^2\dd x\dd t\leq2(\Ec(\rho_0)-\inf\Ec)$. Hence, along a subsequence, $B_{\tau_n}\weakto B$ weakly in $L^2((0,T)\times\Torus;\R^{d\times d})$. In \eqref{jko:eq:sqrt-strong}, write 'strongly in $L^2((0,T)\times\Torus)$'.

#### 621. PDF l. 2539-2540 — tex l. 7694–7696 — mineur — K.5 Identification of the potential and the flux
*Règle :* AGENTS.md style: use the notation or a precise equation reference instead of a loose verbal description; §1 Do not restate

*Passage :*
```latex
The positivity floor and
\eqref{jko:eq:action-bound} also imply that
$\nabla^2\varphi_{\tau_n}\weakto\nabla^2\varphi$ in unweighted $L^2$.
```
*Problème :* The convergence $\nabla^2\varphi_{\tau_n}\weakto\nabla^2\varphi$ weakly in $L^2$ is already contained in \eqref{jko:eq:phi-weak}. Deriving it again from the floor and \eqref{jko:eq:action-bound} repeats the proof of \eqref{jko:eq:phi-H2-bound} and hides that the limit is the $\varphi$ of \eqref{jko:eq:phi-weak}. 'Unweighted $L^2$' is informal.

*Correction proposée :* By \eqref{jko:eq:phi-weak}, $\nabla^2\varphi_{\tau_n}\weakto\nabla^2\varphi$ weakly in $L^2((0,T)\times\Torus;\R^{d\times d})$.

#### 622. PDF l. 2540-2545 — tex l. 7697–7710 — mineur — K.5 Identification of the potential and the flux
*Règle :* §6 Detailed derivations, say why a step is taken; §1 Name the precise equation

*Passage :*
```latex
For every smooth matrix field $\Psi$,
```
*Problème :* The convergence in the display is not justified where it is used. It pairs the weak convergence of $\nabla^2\varphi_{\tau_n}$ in $L^2$ with the strong convergence \eqref{jko:eq:sqrt-strong}, but \eqref{jko:eq:sqrt-strong} is labelled and never cited. The integrals have no domain or measure, and the domain of $\Psi$ is not given. 'Thus' and 'This proves \eqref{jko:eq:limit-regularity}' leave out two steps: the uniqueness of the weak limit of $B_{\tau_n}$, and $B\in L^2((0,T)\times\Torus)$.

*Correction proposée :* For every $\Psi\in C([0,T]\times\Torus;\R^{d\times d})$, $\int_0^T\!\!\int_{\Torus}B_{\tau_n}:\Psi\dd x\dd t=\int_0^T\!\!\int_{\Torus}\nabla^2\varphi_{\tau_n}:(\sqrt{\bar\rho_{\tau_n}}\Psi)\dd x\dd t\to\int_0^T\!\!\int_{\Torus}\nabla^2\varphi:(\sqrt\rho\Psi)\dd x\dd t$, because $\nabla^2\varphi_{\tau_n}\weakto\nabla^2\varphi$ weakly in $L^2$ by \eqref{jko:eq:phi-weak} and $\sqrt{\bar\rho_{\tau_n}}\Psi\to\sqrt\rho\Psi$ strongly in $L^2$ by \eqref{jko:eq:sqrt-strong}. Since $B_{\tau_n}\weakto B$, uniqueness of the weak limit gives \eqref{jko:eq:B-identification}. As $B\in L^2((0,T)\times\Torus;\R^{d\times d})$, this proves \eqref{jko:eq:limit-regularity}.

#### 623. PDF l. 2547-2549 — tex l. 7720–7728 — mineur — K.5 Identification of the potential and the flux
*Règle :* §3 No metaphors / verbs giving intentions to objects ("paid"); §4 Standard names only ("partial-cell action"); §1 Name the precise equation

*Passage :*
```latex
We also record the energy inequality.  The discrete estimate gives, for
every $t>0$,
```
*Problème :* 'The discrete estimate' does not identify the inequality (the one-step inequality in the proof of \cref{jko:lem:action-estimate}, summed over steps); 'partial-cell action' is an invented name; 'already paid by that step' is a metaphor; the target inequality \eqref{jko:eq:limit-energy-inequality} is not cited.

*Correction proposée :* We prove \eqref{jko:eq:limit-energy-inequality}. Let $t\in((m-1)\tau_n,m\tau_n]$, so that $\bar\rho_{\tau_n}(t)=\rho_m^{\tau_n}$ and $\int_0^t\!\!\int_{\Torus}|B_{\tau_n}|^2\dd x\dd s\leq\int_0^{m\tau_n}\!\!\int_{\Torus}|B_{\tau_n}|^2\dd x\dd s$. Summing for $k=0,\dots,m-1$ the one-step inequality in the proof of \cref{jko:lem:action-estimate}, with $\frac1{2\tau_n}\mathsf D_{\fr}^2(\rho_k^{\tau_n},\rho_{k+1}^{\tau_n})=\frac{\tau_n}2\int_{\Torus}\rho_{k+1}^{\tau_n}|\nabla^2\varphi_{k+1}^{\tau_n}|^2\dd x$, gives $\Ec(\rho_m^{\tau_n})+\frac12\int_0^{m\tau_n}\!\!\int_{\Torus}|B_{\tau_n}|^2\dd x\dd s\leq\Ec(\rho_0)$. Hence (display) $\Ec(\bar\rho_{\tau_n}(t))+\frac12\int_0^t\!\!\int_{\Torus}|B_{\tau_n}|^2\dd x\dd s\leq\Ec(\rho_0)$. Delete the clause after the semicolon.

#### 624. PDF l. 2550-2553 — tex l. 7729–7734 — mineur — K.5 Identification of the potential and the flux
*Règle :* §1 Base style (long sentences that hide the reasoning); §3 Exact terms; §4 Define every object (aussi : §1 Name the precise quantity, equation)

*Passage :*
```latex
Lower
semicontinuity of the convex internal energy, continuity of the smooth
potential and interaction terms, weak $L^2$ lower semicontinuity, and
\eqref{jko:eq:B-identification} yield \eqref{jko:eq:limit-energy-inequality}
```
*Problème :* One sentence lists four ingredients without stating which term of \eqref{jko:eq:limit-energy-inequality} each controls or along which convergence; 'smooth potential and interaction terms' is inexact since (E1) assumes V,W in C^2; the justification of the dissipation term follows the conclusion.

*Correction proposée :* Fix $t$ such that $\bar\rho_{\tau_n}(t)\to\rho(t)$ in $L^1(\Torus)$. (i) $\int_{\Torus}f(\rho(t))\dd x\leq\liminf_n\int_{\Torus}f(\bar\rho_{\tau_n}(t))\dd x$, since $f$ is convex and lower semicontinuous by (E2). (ii) $\int_{\Torus}V\bar\rho_{\tau_n}(t)\dd x+\frac12\int_{\Torus}(W*\bar\rho_{\tau_n}(t))\bar\rho_{\tau_n}(t)\dd x$ converges to the same expression at $\rho(t)$, since $V,W\in C^2(\Torus)$ by (E1) are bounded. (iii) $\int_0^t\!\!\int_{\Torus}|B|^2\leq\liminf_n\int_0^t\!\!\int_{\Torus}|B_{\tau_n}|^2$, since $B_{\tau_n}\weakto B$ weakly in $L^2((0,t)\times\Torus;\R^{d\times d})$, and $|B|^2=\rho|\nabla^2\xi|^2$ by \eqref{jko:eq:B-identification}. Passing to the limit in the display with (i)--(iii) gives \eqref{jko:eq:limit-energy-inequality} for almost every $t$.

#### 625. PDF l. 2553 — tex l. 7733–7734 — mineur — K.5 Identification of the potential and the flux
*Règle :* §4 Different objects, different symbols; define every object before using it

*Passage :*
```latex
$\one_{(0,t)}B_{\tau_n}\weakto\one_{(0,t)}B$ weakly in $L^2$.
```
*Problème :* The macro \one is defined as the vector $(1,\dots,1)\in\R^M$ (lines 62 and 284). Here $\one_{(0,t)}$ denotes an indicator function that is never defined; the same use occurs at line 7566.

*Correction proposée :* Write 'the restrictions of $B_{\tau_n}$ to $(0,t)\times\Torus$ converge weakly in $L^2((0,t)\times\Torus;\R^{d\times d})$ to the restriction of $B$'. Otherwise define the indicator of a set $A$ with a symbol distinct from $\one$ (also at line 7566).

#### 626. PDF l. 2555 — tex l. 7738–7738 — mineur — K.6 Passage to the limit and initial trace
*Règle :* §4 Different objects, different symbols

*Passage :*
```latex
Let $\zeta\in C_c^\infty([0,+\infty)\times\Torus)$.
```
*Problème :* Here, in \eqref{jko:eq:weak-formulation} and in \eqref{jko:eq:negative-norm}, $\zeta$ is a test function. In Part A, $\zeta_i^j$ is the epigraph variable of the conic geodesic formulation (lines 940-943), and $\zeta^\ell$ is used at line 7016. One symbol denotes several unrelated objects in the same paper.

*Correction proposée :* Rename the epigraph variable $\zeta_i^j$ of Part A (and the subgradient component at lines 1695 and 4151), or the test function of Part B, so that $\zeta$ has one meaning in the paper.

#### 627. PDF l. 2560 — tex l. 7757–7759 — mineur — K.6 Passage to the limit and initial trace
*Règle :* §1 Avoid ambiguous references ('the result', 'this'); §6 Detailed derivations

*Passage :*
```latex
Since the two expressions are equal by
\eqref{jko:eq:discrete-continuity}, this is exactly
\eqref{jko:eq:weak-formulation}.
```
*Problème :* 'The two expressions' and 'this' do not say what is equal and what is concluded. The equality requires testing \eqref{jko:eq:discrete-continuity} with $\zeta$ and integrating by parts twice in $x$. Using the convergences on $(0,T)$ for integrals over $(0,\infty)$ requires $\operatorname{supp}\zeta\subset[0,T)\times\Torus$. Neither step is stated.

*Correction proposée :* Choose $T$ with $\operatorname{supp}\zeta\subset[0,T)\times\Torus$. For every $n$, the left-hand side of \eqref{jko:eq:discrete-weak-time} and the left-hand side of the display above (the integral of $Q_{\tau_n}:\nabla^2\zeta$) are equal, by \eqref{jko:eq:discrete-continuity} tested with $\zeta$ and two integrations by parts in $x$ on $\Torus$. Equating their limits gives $\int_0^\infty\!\!\int_{\Torus}\rho\,\partial_t\zeta\dd x\dd t+\int_{\Torus}\rho_0\zeta(0,\cdot)\dd x=\int_0^\infty\!\!\int_{\Torus}\rho\nabla^2\xi:\nabla^2\zeta\dd x\dd t$, which is \eqref{jko:eq:weak-formulation}.

#### 628. PDF l. 2562-2563 — tex l. 7761–7767 — mineur — K.6 Passage to the limit and initial trace
*Règle :* §3 Formulas instead of verbal mathematics; §6 Detailed derivations

*Passage :*
```latex
Passing to the limit proves that the weakly continuous representative of
$\rho$ has initial value $\rho_0$.
```
*Problème :* The sentence 'Passing to the limit proves that the weakly continuous representative of rho has initial value rho_0' does not write the limit inequality, nor say that the convergence (51) is used or that the norm passes to the limit by weak lower semicontinuity; the curve t->rho(t) of (51) is not named.

*Correction proposée :* Letting $n\to\infty$ with \eqref{jko:eq:weak-uniform-main}, and using that $\|\cdot\|_{-2,\infty}$ is a supremum of weakly continuous linear functionals and hence weakly lower semicontinuous, gives $\|\rho(t)-\rho_0\|_{-2,\infty}\leq C_T\sqrt t$ for $t\in[0,T]$. Hence the curve $t\mapsto\rho(t)$ of \eqref{jko:eq:weak-uniform-main} satisfies $\rho(t)\to\rho_0$ weakly as $t\downarrow0$.

