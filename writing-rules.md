# Writing style and working rules

Rules given while working on the dynamic-calibration paper (`Z/dynamic-paper/dynamic-calibration.tex`) and on the paper
that came out of it, `bid-ask-calibration.tex`, from 16 to 26 October 2026.

Sources:
- Claude sessions of 16–18 October (calendar-time note, dynamic paper), 23–24 October and 24–26 October (bid–ask paper).
- Codex sessions of 19–22 October (dynamic paper, then the start of the bid–ask paper) and 26 October (review).
- Codex review of the numerical DR/IPM paper (`BBD/antidiffusive-paper/numerical-rewrite/numerical_part_dr_ipm.tex`),
  26 October (descriptive headings).
- The style file of the antidiffusive paper (`BBD/antidiffusive-paper/v2/AGENTS.md`), which you asked to apply on
  19 October. Your general preferences are also in `~/.codex/AGENTS.md`.

Each rule is followed by the requests it comes from, with the date and C (Claude) or X (Codex). Quotes are shortened,
spelling is corrected, and French is kept as written.

## 1. Base style

"Use the same style recommendations as for the antidiffusive paper", "I used a codified style previously with a label"
(19 Oct, X). This is ASD-STE100 (Simplified Technical English), adapted to mathematics:

- Short sentences, stable terms, one topic per paragraph. Keep precise mathematical nouns and verbs. Short sentences must
  keep the reasoning: do not shorten by dropping a definition or a logical step.
- Short sentences must also form a connected argument. Each sentence should develop the preceding idea or make the
  transition to the next topic clear. Avoid a succession of isolated statements; supply the missing logical link or
  combine closely related sentences when splitting them makes the prose abrupt. Read each paragraph as a whole to
  check that the reader can follow the reasoning without reconstructing unstated connections.
  "The abstract is very abrupt; make sure short sentences in a row have an understandable flow for the reader"
  (26 Oct, X, merged signed diffusive transport manuscript).
- Every sentence supports the nearby definition, argument, calculation or observation. Delete asides, editorial history
  and announcements of later topics.
- Organise the text as question, assumptions, derivation, conclusion, interpretation. Use few headings, each naming its
  subject.
- Remove a notation collision by changing a symbol, not by explaining it.
- Name the precise quantity, equation, bound or hypothesis. Avoid "the result", "the same bound", "such an error".
- Write the relation behind a comparison: numerator, denominator, normalisation, what is held fixed.
- Do not restate a formula in words. Keep the explanations that give an assumption, a justification or a consequence.
- Distinguish proved results, sufficient conditions, illustrative models, numerical observations and open questions.
- Preserve your deletions and corrections in later rewrites; do not bring removed material back in other words.
- Do not claim certified conformity to ASD-STE100.

## 2. Audience and accessibility

- **Audience: mathematicians in probability, statistics and optimisation** (19 Oct, X).
- **Readable by a human, accessible without losing precision.**
  - "Refine the presentation ... make it readable by humans" (23 Oct, C).
  - "Finish the writing of all parts, make it as accessible technically as possible" (18 Oct, C).
- **Basic probability presentation.**
  - "None of the notes are clear enough, need more basic probability presentation for me, rewrite everything"
    (17 Oct, C).
  - "Write a simplified presentation ... that I can understand, this is too involved for me" (16 Oct, C).
  - "I do not understand your answer, write a small note with a simple math model to clarify" (16 Oct, C).
- **Readability is preserved when material is added.** "Adding a section on uniqueness ... is a lot of changes. Can you
  do it safely without destroying the readability of the paper?" (24 Oct, C).
- **Check paragraph by paragraph.** "Recheck paragraph by paragraph and improve clarity and readability according to
  these principles" (19 Oct, X).

## 3. Register and wording

- **No familiar, metaphorical or vague wording.** "What the tie buys --> this is not an acceptable way of writing in a
  scientific paper. Scan the paper and remove all familiar or vague sentences like this one" (26 Oct, C).
  - Other instances: "l 428 bought with -> rédaction pourrie" (25 Oct, C); "l 789 awkward" (25 Oct, C); "line 55 56
    unclear" (23 Oct, C); "too much words, unclear" (19 Oct, X).
  - Do not use verbs that give intentions to objects (buys, pays, rewards, pulls, knows, ignores, says, tells).
  - Do not use metaphors (tie, news, overnight, combs, zigzag, lean).
  - Do not hedge without a number (hardly, barely, much faster, nearly the same, looks, seems).
- **Formulas instead of verbal mathematics.** "This kind of math discussion is not readable, use formulas. Scan the whole
  document for such sentences or groups of sentences that can be replaced by simple formulas / definitions" (19 Oct, X).
- **Exact terms.**
  - "Supports shrink??? Bof, mass shrinks rather" (18 Oct, C).
  - "Definition for dist???", "c'est une vraie distance?" (19 Oct, X). Call an object a distance only if it is one.
  - "The term price is confusing for calls w.r.t. joint probabilities and not conditional ones" (23 Oct, C).
  - "Not well said: it is to limit the number of operations (sparsity), trade memory for operations" (19 Oct, X). Say
    exactly what a technique achieves.
- **No unexplained jargon.** "Time value" → "wtf?"; "through CVXPY" → "what does that mean?" (19–21 Oct, X).
- **Concise.** "Try to be concise" (25 Oct, C).

## 4. Definitions, notation and names

- **Define every object before using it, and scan the whole paper for undefined objects.**
  - "Nobody knows what a node is at this point. Scan all the paper to check for uses of undefined notations or objects"
    (20 Oct, X).
  - Other instances: "payoff g in Prop. 3 undefined?", "where do the groups come from in (13)?" (26 Oct, C); "l 389
    weigh?", "l 342 slacks?", "what is G in Section 4?" (23 Oct, C); "joint call?", "lambda?????" (20 Oct, X); "what is
    small v_i?" (22 Oct, X); "a peacock is a sequence of measures ... what does that mean?" (18 Oct, C).
- **Standard names only.**
  - "Fisher width -> standard name or you invented it?" (26 Oct, C).
  - "Scan the paper for invented names of math variables/formulas/relations, replace them by standard names or add a
    definition" (26 Oct, C).
  - "Use the correct denomination (Cramér–Rao)" (25 Oct, C).
- **No analogy that conflicts with a standard meaning.** "s_F = 1/I(λ) as a generalised implied volatility -> but IV is
  usually a function of x, here it is a scalar???" (25 Oct, C).
- **Different objects, different symbols.** "There is an S_T linked to option prices and an observed one? ... so not the
  same variable, rewrite the explanation more clearly" (22 Oct, X).
- **Tables are self-explanatory.**
  - "Check that all labels and names in tables are well defined" (25 Oct, C).
  - "What is solver S or A???" (25 Oct, C).
- **Symbol table.** "A short table of used symbols (the most important ones, unknowns, parameters...)" (25 Oct, C).
- **Preferred notation.** "I prefer the notations of the cvx reformulation" (18 Oct, C).

## 5. Structure

- **Standalone paper.**
  - "Make a self-contained presentation, do not reference the previous paper; we do not care here about FISTA, sparse
    constraints etc. Pick what you need from the previous paper to make a clear presentation" (22 Oct, X).
  - "Make it standalone", "forget about the parent paper in the paper", "edit in a new tex document" (23 Oct, C).
  - "Remove the reference to entropic in Section 2; just explain the context (classical mid-price calibration versus
    bid–ask, with references)" (23 Oct, C).
- **State the main contribution.** "What is lacking is a clear message that Theorem 2 is the main theoretical
  contribution" (23 Oct, C).
- **Motivate the construction before giving it.**
  - "That's crucial to motivate the construction", about why the observed and unobserved children are separated
    (17 Oct, C).
  - "Lines 44 to 51: better to explain here that the independent lower/upper calibration is degenerate for the multi-day
    case, hence the joint calibration ... analyse that" (23 Oct, C).
  - "Section 2.2: expand to explain that convex order is used instead of the classical martingale constraint with
    transitions ... list the advantages" (23 Oct, C).
  - "Explain that working with (6) and (7) exhibits the convex perspective function (as in OT, Benamou–Brenier
    density–momentum)" (23 Oct, C).
- **Connect facts to the larger argument.** State theoretical and numerical facts only when their relation to the
  question, method, analysis, or interpretation is clear from the surrounding text. Where the connection is missing,
  explain what the fact establishes and why it matters; a reference alone does not supply this explanation.
  Remove facts with no useful role, and put useful secondary context in a motivated remark. Do not add invented
  causal explanations or repeat formulas merely to make a connection.
  - "Avoid stating theoretical or numerical facts without a clear relation to a larger context that the reader can
    understand" (26 Oct, X, numerical DR/IPM paper; apply throughout the document).
- **Announce the role of each paragraph; no detours.**
  - "C'est cette fonction du paragraphe qu'il faut annoncer explicitement" (19 Oct, X).
  - "Very difficult to follow where this discussion is going, why use the calls suddenly???" (19 Oct, X).
  - "Too many informations, one cannot follow the structure of thought: where are we going, why do you introduce all
    this" (19 Oct, X).
  - "Why is this important???", "point of this last paragraph?" (19 Oct, X).
  - "Two apparently unrelated computations??? What are you trying to say relative to the method???" (21 Oct, X).
- **Methods and experiments in separate sections.** "The numerical method and numerical experiments section is confusing
  and mixes results and description of methods. Make a section only describing numerical methods and then a numerical
  experiments section" (21 Oct, X).
- **Algorithms in pseudocode.**
  - Present meta-algorithms and their subroutines as numbered pseudocode tables, with explicit inputs, outputs,
    ordered steps, loops, conditional branches and subroutine calls. Include stopping criteria, failure handling,
    fallbacks, clipping, normalization and other implementation adjustments that affect the reported results.
    Do not replace the procedure by a prose summary.
    "Meta algorithms in table form (like pseudocode); add this to the writing rules" (26 Oct, X).
  - "Detail the algorithm with meta-programming language tables in the paper" (18 Oct, C).
  - "The section and the appendix lack a true description of the algorithm, including the transformation of the model
    ... true meta-algorithm format is preferable to long vague sentences" (23 Oct, C).
  - "Detail the model" (18 Oct, C).
  - "Independent linear program? Why don't you define it?" (26 Oct, C): a procedure is defined by its unknowns,
    constraints, objective and output.
- **Proofs in appendices.** "Send proofs to the appendix" (17 Oct, C); "Stylewise: all proofs in appendix" (25 Oct, C).
- **Side material as remarks.**
  - "Every paragraph that is not directly useful to understand the method and the numerical results should be a remark"
    (26 Oct, C).
  - "Joint values and perspective functions --> this should be a remark" (26 Oct, C).
- **Remove what has no use.**
  - "What is the use of Fig. 8 and the paragraph on comparing choices for q???" (26 Oct, C).
  - "So now q is never free???? Scan the document to remove all unnecessary discussions and comments on setting q and/or
    q̂. Maybe just mention in Remark 1 that if q is not fixed then we need the perspective trick" (26 Oct, C).
  - "Section 5.4 unclear, too short or too long (remove), what is the point?" (23 Oct, C).
  - "From Table 2 to the end of the subsection: remove and send to an appendix ... probably useless, unless it can be
    used to interpret some Clarabel behaviour" (19 Oct, X).
  - Removals requested: Section 6.8, Appendix D.4 (25 Oct, C); bibliography items [6], [7] (19 Oct, X; 24 Oct, C).
- **When a choice removes the reason for a construction, give the remaining reason.** "If q is never free, what is the
  point of calibrating upper and lower bounds together?" (26 Oct, C).
- **Explanations belong in the paper.**
  - "C'est super important, il faut expliquer ça dans le doc" (19 Oct, X).
  - "This is really subtle and linked to the multi-day ring decomposition, need to explain this in the paper"
    (22 Oct, X).
  - "All this in the paper?", "...where is that" (26 Oct, C).
  - "Need to explain what Clarabel selects as unique solution and why this is not reasonable" (24 Oct, C).
- **Tools are explained.** "We need an annex explaining the use of CVXPY and Clarabel" (20 Oct, X).
- **The introduction names the numerical method.** "Is the intro mentioning the numerical method??? IPM??? And just a
  word that first order plus cutting planes / sparse constraints is needed for d ≥ 2" (25 Oct, C).
- **Headings and navigation.**
  - Use short, descriptive headings that name the subject directly. Avoid question-style titles beginning with
    "Why", "What", "How", or similar words. Prefer direct statements to rhetorical question lead-ins in the prose.
    Scan the whole document for this wording when applying the rule.
    "Slow DR convergence is a better title [than Why DR can converge slowly]; scan and remove why, what ... from
    the paper; add this rule to writing-rules.md" (26 Oct, X).
  - "4.2 title: the RND for the widest pair is spiky" (25 Oct, C).
  - "Make a TOC" (20 Oct, X).
- **Detailed summaries.** "Make a more detailed summary" (20 Oct, X).
- **Titles are the author's decision.**
  - "Bid Ask Model Free Calibration" (22 Oct, X).
  - "Bid Ask Model Free Calibration with Fisher Information Regularization" (25 Oct, C).
  - "Model Free Dynamic Bid Ask Calibration" (25 Oct, C).

## 6. Mathematics

- **Detailed derivations, no skipped steps.**
  - "Detail the math, do not skip arguments" (16 Oct, C).
  - "Make a detailed math derivation, do not skip steps" (16 Oct, C).
  - "Too fast, incomprehensible" (19 Oct, X).
  - "Too many shortcuts" (21 Oct, X).
  - "Explain??", "detail", "??? proof" on proof steps (19–20 Oct, X).
  - "Multiplying by q_t removes the products ...??????" (18 Oct, C).
- **Say why a step is taken.** "So that it is compatible with the kernel? Better say so if this is the case"
  (20 Oct, X).
- **Verify the mathematics.** "You can also check the math", "can you verify the maths?" (19 Oct, X).
- **State existence and feasibility explicitly.** "C'est de la faisabilité pour vérifier que le théorème 5 n'est pas
  vide???" (19 Oct, X).
- **Clear presentations of delicate notions.** "Still not crystal clear for me. Try to shorten and make it clearer,
  especially the realised notion" (17 Oct, C).

## 7. Numerical results, tables and figures

- **Few numbers in the text.** "Scan all the paper for discussions involving numerical results and throwing lots of
  numbers to the reader, this is not readable. Refer instead clearly to tables and plots and where to read in them"
  (25 Oct, C). Comparisons go in tables with self-contained captions; the text gives the question, the settings and a
  short conclusion, and does not narrate table rows.
- **Each numerical study ends with its conclusion.**
  - "Conclusions?" (19 Oct, X).
  - "What is missing in the numerical study, also in the appendix, is some conclusion on what we show???" (19 Oct, X).
  - "What are the clear messages of each numerical study subsection??", "what is the conclusion of 5.5?" (23 Oct, C).
- **Tests must make sense.** "Not sure this test really makes sense, what do you think?" (19 Oct, X).
- **Precise test descriptions.** "What does every fifth mean (one out of five???), clarify" (23 Oct, C).
- **Figures readable.**
  - "Enlarge, we don't see anything" (Fig. 5), "on voit pas grand-chose" (Fig. 8) (19 Oct, X).
  - "Be careful, the captions and labels are too small sometimes" (25 Oct, C).
  - "Make figures with no more than 2 plots per line" (25 Oct, C).
  - "Figure 3 red lines labels????" (25 Oct, C): every curve is named in a legend or the caption.
- **Captions with formulas.** "The figure text is hard to follow, real math formulas would help" (23 Oct, C).
- **Plots wanted.**
  - Smiles and RND plots: "improve the numerical report with smiles and also plots of RND" (18 Oct, C).
  - "Convergence plots would be nice" (19 Oct, X).
  - "A more comprehensive numerical study with plots of convergence, bid–ask etc." (22 Oct, X).
  - You like the RND and implied-volatility plots of the Fisher appendix (25 Oct, C).
- **Check results that look wrong and explain them.**
  - "Fig. 5 bottom left: Fisher reg does not look good?" (25 Oct, C).
  - "Initially the pure LP RND did not seem so spiky, now it is very spiky. Is that normal, why the inconsistency with
    the former results?" (25 Oct, C).
- **Numbers come from scripts**, as LaTeX macros, never typed by hand. This is the standing practice of the project,
  from `Z/CLAUDE.md`.

## 8. Claims and consistency

- **Claims supported by results in the paper, without exaggeration.**
  - "So it does not work at all?", "where are these results in the paper???", "c'est exagéré" (20 Oct, X).
  - "Joint calibration changes the fit only modestly ... ???" (19 Oct, X).
- **Consistency between sections.** "But then it works with 23 maturities in Section 7??? This is inconsistent?"
  (20 Oct, X).
- **Consistency after a change of method.** "Numerical results and notebook up to date with the new q strategy?"
  (26 Oct, C).
- **Implementation matches the text.**
  - "Is it implemented?" (22 Oct, X).
  - "Can you check what really is in the code???" (22 Oct, X).
- **No claim stronger than the evidence.** Keep proved, conditional and empirical statements distinct (`Z/CLAUDE.md`).

## 9. References and data

- **Complete bibliography.**
  - "Also Müller??? Henry-Labordère??? Scan all bibs in martingale calibration, a lot is missing" (19 Oct, X).
  - "Add SSVI and eSSVI bibs to Section 1, first paragraph" (23 Oct, C).
  - "Cite Benamou–Hoffmann–Loeper and Benamou–Chazareix–Loeper, 2 papers" (25 Oct, C).
  - Related work that you point to is added: "need to add this to our paper", about the Neufeld paper (22 Oct, X).
- **Prior work on a tool.** "A history of Fisher in finance calibration?", "Cramér–Rao in the paper?" (25 Oct, C).
- **Data source.** "Need to add a precise reference for where the data come from, and a bib entry" (25 Oct, C).
- **Verify a reference in its source before citing it** (`Z/CLAUDE.md`).

## 10. Code, notebook and interface

- **The notebook is an interface to the code, not a user guide.** "Rewrite Appendix G. The notebook is not the user
  guide, it is an interface to the code" (25 Oct, C). It runs the method with or without the Fisher regularisation.
- **Interface.** "Modify the interface so that the user can pick observation days and maturities with a GUI"
  (25 Oct, C).
- **Faster solver.** "Why not switch the code and the timings of the paper to it if it is faster?" (25 Oct, C).

## 11. Working rules

- **Resume after a session limit.**
  - "If you hit the session limit, resume automatically when the limit resets" (24–25 Oct, C, repeated).
  - "Restart the session as soon as possible" (23 Oct, C).
- **Persist until the problem is solved.**
  - "Do not stop until you found a market-compatible and computable regularisation" (24 Oct, C).
  - "Do not stop until the coupling problem has a clear and relevant solution" (25 Oct, C).
- **Apply the recommended option from the start.** "Why did you not perform the recommended default from the
  beginning?" (25 Oct, C).
- **Test carefully, delete what fails.** "Test a tie-breaker that is still a linear program -> yes, do this carefully",
  then "delete tie breaker" (24 Oct, C).
- **Formulate and test alternatives precisely.** "Make several appendices that formulate precisely and test all that"
  (19 Oct, X).
- **Answer questions; edit only on request.** A question asks for an answer, not a rewrite: "don't modify the document
  but report on this" (23 Oct, C). Comments made on the PDF are applied as edits.
- **Line numbers.** Remarks given as "line N: remark" refer to the `lineno` numbers of the current PDF (`Z/CLAUDE.md`).
- **Builds.** After every build, report errors, undefined references and overfull boxes (`Z/CLAUDE.md`).
- **Git.** Do not commit unless asked (`Z/CLAUDE.md`).
