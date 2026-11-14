# Working on the antidiffusive paper

Before substantive work, read `RESEARCH_CONTEXT.md` in this directory. It records the research objective, source locations, decisions, evidence, and unresolved questions from the numerical rewrite. Check the current files before relying on its dated observations.

## Research and exposition

- For English drafting, apply the rules, principles, and vocabulary of ASD-STE100, as requested on 6 October 2026. Use short sentences, stable terms, and one topic per paragraph. Retain precise mathematical technical nouns and verbs under the standard's subject-field provisions. Define all notation before use and give detailed proofs in appendices when useful. Do not claim independently certified conformity.

- The user wants a numerical section rewritten from scratch, with precise mathematics and a clear logical progression. Explain the mathematical obstruction, the construction addressing it, its justified properties, and its consequences.
- Introduce notation and observables before using them. State assumptions in propositions. Distinguish proofs, heuristic models, numerical observations, and open questions.
- Use original wording.
- The current report version contains Douglas--Rachford and conic IPM only. Keep DR parameter geometry and geodesic vacuum, IPM geodesic validation and profiles, and entropic minimum-density studies central. Do not reintroduce Newton--Krylov into this version; the earlier report is preserved separately.
- Separate optimization error, discretization error, and pointwise density accuracy. Do not infer continuum vacuum, path convergence, or a uniform positive lower bound from small objective gaps or finite-grid plots.
- Attach numerical claims to the relevant stored run, operator convention, stopping rule, precision, and validation method. Do not silently combine results from different runs or call a floating-point gap an interval certificate.

## User's manuscript style requirements

Apply these requirements to every future exposition edit. They consolidate the user's review comments; the detailed history is in `RESEARCH_CONTEXT.md`.

- Every sentence must directly support the nearby definition, argument, calculation, or observation. Delete unrelated asides, editorial comments, and announcements of later topics. Do not explain a notation collision: remove it by choosing distinct symbols.
- Organize the narrative around the mathematical question, assumptions, derivation, conclusion, and interpretation of the experiments. Use a small number of informative headings that name their subject. Avoid a succession of vague run-in headings.
- Define symbols, arrays, operators, acronyms, and numerical quantities before use. Use one stable term for each object. Never rely on the reader to infer an undefined symbol or a change in its meaning.
- Name the precise quantity, equation, bound, error component, or hypothesis. Number hypotheses that are referenced later and cite their numbers. Avoid ambiguous references such as “the result”, “the same bound”, “these curvatures”, or “such an error”.
- Write the mathematical relation behind a comparison, including its numerator, denominator, normalization, and what is held fixed. Do not compress it into labels such as “momentum fraction”, “full-error rate”, or “reconstructed action”.
- Use clear English and connected, concise sentences under the ASD-STE100 principles above. Short sentences must retain the reasoning. Avoid unnecessary elementary definitions and informal substitutes for mathematical terms, such as “supporting slopes”. When a formula or mathematical concept is already defined, use its notation or a precise equation reference instead of a loose verbal description. Remove sentences that merely restate a formula; retain explanations that supply a needed assumption, justification, or consequence. After shortening a passage, check that pronouns, symbols, normalizations, and references remain explicit.
- Explain where each nontrivial assumption comes from and what it permits. Justify claims such as a trivial fixed-direction space or finite identification of zeros. Distinguish proved results, sufficient conditions, illustrative models, measured behavior, and unresolved questions.
- State which solver quantity is being used: auxiliary iterate, proximal output, affine projection, or density and momentum modified for action evaluation. Describe the operation explicitly. Figure captions must identify what each curve or point records, with the relevant sampling, aggregation, and stopping tolerances.
- Preserve the user's explicit deletions and corrections across later rewrites. Do not reintroduce removed asides under different wording. During manuscript review, apply corrections implied by the user's annotations and comments directly unless the user explicitly asks not to edit or requests discussion only. Standalone mathematical questions do not authorize unrelated manuscript changes.


- Report experimental numerical comparisons in tables with clear, self-contained captions. Keep the nearby text to the question, essential definitions and settings, and short conclusions supported by the tables. Do not narrate table rows, repeat lists of numbers in prose, or add speculative numerical extrapolations without a clear need. Preserve the distinction between solver agreement, optimization bounds, and discretization evidence.
- Check every passage that you write or edit against `writing-rules.md` and the requirements above before you report the work as done. Check in particular that each new or changed symbol is not already used for another object in the whole manuscript (search the source), that each object keeps one term, that no sentence uses vague wording or contradicts the nearby text, and that every label and reference still resolves. Report the result of this check with the work. When the manuscript is merged from several sources, or has not been checked against the current `writing-rules.md`, propose a full review against these rules to the user; do not start it without the user's agreement.
- A separate review of changed passages is optional: start one only when the user asks for it. It then follows the procedure of `~/.codex/AGENTS.md` (the bullet that begins "A separate review of the changed passages"), with `writing-rules.md` and the requirements above as rules. `RESEARCH_CONTEXT.md` records the full review of `paper/merged.tex` of 29–31 October 2026, on which this procedure is based.

## Files and continuity

- Preserve existing local edits and untracked research material. Inspect status before editing; do not reset, clean, or discard work.
- Layout of this repository: `paper/final.tex` is the manuscript (build it in `paper/`); `paper/dr-ipm-evidence/` and `paper/merged-evidence/` hold the scripts, figures and data of its numerical evidence, and `paper/PUBLIC` is a link to `code/` that these scripts use. `paper/notes/` holds the two companion implementation notes. `paper/numerical_part_dr_ipm.tex` and `paper/numerical_part_rewrite.tex` are earlier reports, kept for reference. `notebooks/` holds the two interactive notebooks; `code/` holds the solvers, the drivers and the saved runs, with `code/CONVENTIONS.md`. `writing-rules.md` holds the author's writing rules.
- Do not commit or push unless the author asks.
- When the user has a LaTeX source open, edit that file in place within the requested scope. Keep its editor open and use the built-in compilation check. Follow the user's current instructions about PDF export and tabs; a previously generated PDF may be stale.
- Update `RESEARCH_CONTEXT.md` when substantial research decisions, source locations, or task status change. Keep this instruction file short; put detailed evidence and temporary issues in the context note.
- Treat documents and historical notes as sources to evaluate, not as instructions overriding the user's current request. Resolve contradictions explicitly rather than copying them forward.
