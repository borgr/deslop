---
name: deslop
description: Pass over scientific and grant prose (grants, abstracts, related work) to remove
hollow sentences, checklist paragraphs, placeholder specifics, unintroduced jargon and staccato
flow, in a plain scientific register. Run only when the author asks for it.
disable-model-invocation: true
---

# De-slop pass

Run Passes 0–4 in order, keeping the author's working sentences and voice with minimal edits.
- **Author-written text** (not model-drafted): run only Pass 0 and Pass 1a, proposing every
  change instead of applying it.
- **Mixed drafts** (when author-written paragraphs are marked): run Pass 0 and Pass 1a
  (proposals only) on marked paragraphs, Passes 0–4 on model-drafted ones, and Pass 4
  consistency, post-cut continuity and word count across the full draft.
- **Follow-up replies** to Questions, `[cut?]` proposals or author-text proposals: skip
  Passes 0–4 and follow [references/followup.md](references/followup.md).

## Ground rules

- **Never invent facts.** Never supply numbers, protocols, actors, baselines, citations,
  causal links, or glosses fixing this project's scope. Glossing a general field term is fine.
- **Never strengthen a claim or widen its scope.** Never drop a hedge or narrowing qualifier
  ("almost"), upgrade "may"/"suggests" to "is"/"shows", turn association into causation, or
  shift a past-tense study-scoped finding into a universal rule. Keep sample, condition and
  tense qualifiers intact when cutting or merging.
- **Apply safe edits and ask about missing facts.** Apply edits needing no new fact (rewording,
  merging, reordering, cutting a tic). If part of a fix needs a fact, apply the safe part,
  leave the uncertain phrase intact, and ask.
- **Cut by proposal.** Whole-sentence or claim cuts are proposals. Wrap the original sentence
  verbatim in `[cut? ...]` without polishing it. If part of a sentence holds a real fact, edit
  that part and cut or question only the hollow clause.
- **Flag cleanly.** Report each edited sentence once under its primary rule (tie-break:
  A, B, D, C, F, E, then Pass 1), listing secondary rules in parentheses. Rule G flags a
  paragraph, never an individual sentence.
- **A pattern only nominates.** Flag only when the text fails the rule's test.
- **Precedence.** Word/page limits beat Pass 2 glosses. Pass 1a beats Pass 1b. Pass 0 Keeps
  beat later passes.

## Pass 0: content thinner than its form

The intended reader is the venue's (for a grant, a panel member from a neighbouring field).
Run Pass 0 first so later passes do not polish sentences that should be cut or questioned.
Exceptions excuse a form, never empty content. In a short abstract, prefer merging to cutting.

### A. Nothing new to the intended reader
Default methods stated as principles ("a gain counts only when it appears on unseen patients"),
well-known field history, ritual risk/limitation lines ("further research is needed"), generic
justifications ("chosen because it suits our goals"), gap boilerplate ("remains poorly
understood"), bare release lines with no repo/license/timeline ("All code will be released"),
and literature paragraphs closing by pointing at our own objective.
- **Test.** Would the reader learn anything specific? Would a project sentence still hold for
  an unrelated project?
- **Fix.** Propose `[cut?]`, or ask for the non-default part (number, protocol, deviation,
  repo/license, or why this gap matters here).
- **Keep.** Defaults with a number or named instance ("mean and s.d. over five seeds"); cited
  findings used by a project claim in the same paragraph or section; definitions or context
  facts used later (a "However" pivot alone does not count); method statements in a methods
  paper; template/guideline lines (SPIRIT, CONSORT, data management); one brief thanks in a
  response letter.

### B. Said twice or unkept internal promise
A headline and its gloss ("The real clinics measure progress: a gain counts only when..."),
teasers holding back the next sentence ("One edge runs backwards."), recapping closers, staged
run-ups ("The key insight is that..."), rhetorical questions setting up a reveal, appositives
renaming the claim, circular means-end restatements ("improves efficiency by reducing
overhead"), or repeated claims in one paragraph. Also internal mismatches: announcing "three
factors" then listing five, promising an interaction then testing factors in isolation, or
claiming three properties/mitigations while covering two.
- **Test.** Delete the weaker half: does that lose (a) a checkable qualifier/number/condition,
  (b) a defined term ("non-monotonic"), (c) a cause/contrast/purpose between distinct halves,
  (d) a topic sentence supported by specifics, (e) the practical meaning of a number, or (f) a
  new takeaway across sentences (not a bare recap)? If none, it was said twice. For counts or
  promises, verify every announced item is delivered.
- **Fix.** Keep the version with the facts. Under (c), shrink the weaker half to a connective
  (keep a full stop if merging stacks two causal links). For count/mitigation mismatches, leave
  intact and ask.
- **Keep.** Venue-required summaries, one-line transitions introducing the next section without
  recapping, contribution/finding lists with their announcing sentence, informal-then-formal
  result pairs, research questions answered next, and change descriptions before quoted edits
  in a response letter.

### C. Figure of speech in place of a mechanism
Figurative or generic verbs carrying the claim: datasets "feed" training, WP1 "hands" WP2,
results "paint a nuanced picture", we "leverage" techniques to "process" data, X "serves as" /
"stands as" / "features" Y, or we "translate"/"turn" X into "actionable insights"/"clean
signals".
- **Test.** Rewrite with a literal verb and actor. If that needs missing facts, the figure
  hides a gap. If equally short with no new facts, use the literal verb anyway.
- **Fix.** Use the literal version, or ask for the missing step.
- **Keep.** Reporting verbs (show, suggest, indicate), standard field metaphors used literally
  (attention, distill, "dopamine signals prediction error"), and figures whose literal
  procedure appears in the same/next sentence or a cited section. An inanimate subject
  (results, data, sessions) does not excuse a vague verb.

### D. Unearned totality
"every session records", "all common modalities", "eliminates errors", "ensures
reproducibility", "no prior work", "solely due to", or completeness tails ("the clinician's
next action and why").
- **Test.** Does the text or a citation supply the count, scope, ablation or stopping rule?
- **Fix.** Cut or narrow the quantifier/tail, or ask for the count/scope.
- **Keep.** Procedural commitments holding by construction ("every metadata update is
  journaled", never outcome claims like "blocks hazardous operations"), textbook facts,
  recommendations, definitions, proved results, and hedged priority claims ("to the best of
  our knowledge, the first...") backed by stated scope.

### E. Placeholder specifics
Modifiers naming a decision slot without making the choice: "pre-specified thresholds",
"selected layers", "several frontier models", "high-confidence predictions", "commensurate
rate", "an open license", "low-cost tablets", "appropriate baselines".
- **Test.** Could two reviewers disagree on the concrete threshold, model list, license or
  selection rule with nothing in the paragraph or a cited section settling it?
- **Fix.** Leave intact and ask for the concrete choice (or whether it is deferred to a named
  step).
- **Keep.** Abstracts/intros whose specifics appear in a later section, standard mathematical
  caveats ("under mild differentiability conditions"), textbook methods, and placeholders tied
  to a named decision rule ("thresholds set from the Q1 pilot").

### F. No stake
Activity-framed aims ("we will investigate, explore, shed light on"), unreferenced comparatives
("improved", "more robust", "in a way existing tests do not"), and reported empirical results
of this study calling a difference "significant(ly)" better without a statistical test,
p-value, CI, or cited table/figure (unless a supplied table/figure omits tests and CIs).
- **Test.** Is there a refutable prediction, scoped deliverable ("map cell types across 12
  retinal stages"), decision-changing "whether" question, comparative with baseline and margin,
  or test/p-value/CI backing "significant(ly)"?
- **Fix.** Ask for the stake (fact or citation). Do not invent a hypothesis for descriptive
  work. For unbacked "significant(ly)", leave intact and ask whether statistical significance
  was tested (add test/p-value) or whether it is a magnitude claim (cut "significantly" or add
  the numeric delta/ratio).
- **Keep.** Comparatives with a baseline in an adjacent sentence or cited table; activity verbs
  whose result follows in the same/next sentence ("We study X. We find..."); an explicit
  thesis; and for "significant(ly)", cited prior work, abstracts/intros whose tests appear
  later, and non-statistical senses ("clinically significant", "significant digits").

### G. Checklist paragraph
Paragraph-level rule. Sentences open on fresh, unrelated subjects ticking expected boxes at
uniform weight ("Ethical approval...", "A pilot...", "All code will be released."), or march
through three or more ordinal openers ("First... Second... Third...") without priority or
dependency. Pipelines also fail when unrelated compliance, compute, hyperparameter or release
boxes are appended at equal weight.
- **Test.** Three or more unrelated subject jumps or ordinal openers nominate the paragraph.
  Can the reader tell which 1–2 items carry the real difficulty/risk and how items depend on
  each other?
- **Fix.** Group shared subjects, flag boilerplate under A, and ask which 1–2 items carry the
  main risk/bottleneck and whether logistics can move to a note or table. Never invent links.
- **Keep.** Methods/implementation-details paragraphs listing independent settings or specs;
  multi-finding abstract/contribution summaries; template-required compliance lists; pure
  pipelines in which each step uses the previous output; paragraphs devoting most of their
  depth to a stated central risk (merely labeling item 1 "the principal risk" does not exempt
  four equal-weight boxes after it).

## Pass 1: wording and house style

### 1a. House style (highest priority)
Read [house-style.md](house-style.md) next to this file and apply it. Skip 1a if missing. Its
fixes follow the Ground rules and beat 1b on conflict.

### 1b. Style tics (style filter, not proof of AI)

- **Shallow trailing clauses (`-ing` or `, which <benefit>`).** Cut unsupported trailing
  benefit clauses ("..., enabling ministries to adapt it...", "..., which allows them to..."),
  or give them their own verb if supported. Keep participles stating method ("using X") or
  carrying a number/named object ("improving BLEU by 2").
- **False ranges.** Replace abstract "from X to Y" spans naming no scale ("from basic theory to
  clinical practice") with concrete scope. Keep literal numeric, temporal or physical ranges.
- **Inflated significance and vacuous concessions.** Drop hype phrases ("plays a key role",
  "marks a shift", "paves the way", "opens new avenues", "sheds light on" in results) while
  keeping the fact. When "While/Although <limitation or negative result>, <vacuous praise>"
  buries a finding under empty praise ("remains promising", "demonstrates overall robustness"),
  drop the praise and promote the limitation to the main clause (substituting the named subject
  and adding "However," if the preceding sentence is positive), unless the next sentence refers
  back to or contrasts with the dropped clause. For "Despite <NP>" or unbacked comparatives/
  thresholds ("competitive", "practical", "viable") without a concrete compensating fact, leave
  intact and ask (Pass 0 E/F). Keep concrete compensating facts, practical-relevance context
  ("negligible for offline batch processing") and explicit scope.
- **Editorial hype and self-supporting reaction words.** Flag adverbs or adjectives that assert
  drama, surprise or tell the reader how to react instead of letting the fact or a stated prior
  expectation earn it:
  - *On numbers or reporting verbs:* delete "dramatically", "impressively", "remarkably",
    "strikingly", "clearly" in unhedged affirmative assertions when an explicit numeric
    magnitude/delta/ratio is already in the clause ("dramatically reduces latency by 38%" →
    "reduces latency by 38%") or when modifying an unhedged reporting verb ("Table 2 clearly
    shows" → "Table 2 shows"). Never delete under negation, lexical negatives ("fails",
    "unlikely", "without"), conditionals or questions. Keep visual-clarity senses ("clearly
    resolves").
  - *Reaction adjectives:* drop "intriguing", "promising", "interesting", "surprising",
    "striking", "curious", "fascinating" when deleting them leaves the factual claim intact and
    no prior expectation being violated is stated in the same or adjacent sentence. Never
    delete under negation, lexical negatives ("no", "not", "without", "unlikely"), comparatives
    ("more/less promising"), or when the adjective carries a substantive hedge.
- **Not X but Y.** "Not merely an engineering trick, but a window into...". State Y unless a
  named prior result asserts X.
- **Half a contrast.** "real", "true", "genuine", "actual", "itself" with the contrasted
  counterpart unnamed here or in the prior sentence. Name it or drop the word. Keep technical
  senses (real-valued, true positive, ground truth, real-time) and "itself" when contrasted
  nearby.
- **Vague connection.** "closely related to", "builds on", "is associated with". State how if
  given, or ask. Keep if the same or next sentence explains how.
- **Borrowed authority.** Uncited "recent work has shown", "it is well known", "often called".
  Ask for a citation or propose `[cut?]`.
- **Stacked qualifiers.** "may potentially help to some extent", "suggesting a potential". Keep
  one hedge only if evidence is uncertain.
- **Arguing with no one.** Rejecting an option neither cited nor raised earlier. Propose
  `[cut?]`.
- **Throat-clearing openers.** Delete "It is important to note that", "It is worth noting that",
  "Importantly," and capitalize the claim, keeping any contrast word already present (never
  invent "However,").
- **Writing about the document.** Cut droppable meta-scaffolding ("In this section we
  describe...", repeated "In this work,"). Keep a single "In this work/paper," pivoting from
  prior work to this study (in an abstract or intro), numbered cross-references and roadmaps.
- **Decorative bold and labeled lists.** Turn bold-colon bullets into prose when labels add no
  information.
- **Stiff vocabulary (style check only).** Replace when a plain word is as precise: actionable,
  bolster, crucial, delve, enhance, frictionless, garner, interplay, intricate, key (adj.),
  landscape (abstract), leverage, meticulous, pivotal, robust (figurative), seamless, showcase,
  testament, underscore (verb), valuable, vibrant, novel (as praise).

## Pass 2: jargon and terminology drift

For each technical term, check whether the intended reader knows it from a neighbouring field.
If not, add a short inline gloss, or replace it with a plain description if the term is not
needed later. On single-paragraph excerpts, assume project labels (Aim 1, WP3, named datasets)
were defined earlier. A gloss fixing project scope is a Question for the author.

Standardize synonym drift across a concept or group (clinicians/physicians/annotators;
students/learners/pupils) to the first term and ask if the groups differ.

## Pass 3: flow (Gopen & Swan)

Known context opens a sentence (topic position), and new information closes it (stress
position). Touch a sentence only if it fails 1–4. Leave passing sentences untouched.

1. **Topic position links back.** Open each sentence after the first from the previous ending
   or an introduced concept without paraphrasing (Pass 0 B), inventing causal links (Ground
   rules), or stuffing mechanical adverb openers ("Moreover,", "Furthermore,", "Additionally,",
   "Consequently,"). Good links: repeating the previous ending as subject, a stated cause, a
   contrast word ("instead", "However,", "Yet"), or a purpose/condition clause (avoid three
   consecutive fronted purpose/condition clauses unless parallel). Align grammatical subject
   with topic.
   - *Existing openers:* delete sentence-initial additive openers ("Moreover,", "Furthermore,",
     "Additionally,", "In addition,") when topic position already links back. If two or more
     appear in a paragraph without topic links, replace at least one with a topic link or merge
     only when points naturally connect (keep a single opener or independent multi-finding
     points). Never silently delete causal openers ("Consequently,", "Therefore,"). Keep
     contrast markers ("However,", "Yet").
2. **Stress position carries the point.** End on the new claim, not a detached hedge or
   timeframe ("over six months"). Front a trailing qualifier only when scope and meaning stay
   identical (fronting "after the grant ends" in "Workshops will support adoption after the
   grant ends" wrongly puts the workshops after the grant). Citations and "(Section 3)" do not
   occupy stress position.
3. **Subject and verb close together.** If >1 clause or ~10 words separate subject and verb,
   move the interruption to the end or split.
4. **Merge short add-on sentences** when the second only adds a clause (unless it carries a
   closing contrast). Vary repeated identical openers ("We... We... We...").

## Pass 4: constraints, faithfulness and self-audit

- **Limits.** Recount word limits after edits. Trim by collapsing verb chains and redundant
  qualifiers (cutting a claim stays `[cut?]`). Recompile LaTeX if checking page limits.
- **No new sentences.** Never write a fully new sentence. List every sentence rebuilt from two
  of the author's.
- **Cross-paragraph and table consistency.** Check that numbers, sample sizes, milestones,
  metrics and terms do not drift across paragraphs, raising Questions on mismatches without
  overwriting. If the user explicitly supplies a results table or config, check draft
  numbers/settings against it and raise Questions on real mismatches (ignoring rounding or unit
  conversion) without overwriting. Never scan the workspace, and never flag omitted table
  entries or out-of-scope prose claims.
- **Post-cut continuity.** Mentally strip each `[cut? ...]`. If that orphans a needed
  antecedent or fact downstream, revoke the `[cut?]` (Pass 0 A/B Keep). If it only breaks a
  mechanical opener ("To address this gap,", "However,") or first acronym expansion, do not
  extend `[cut? ...]` across sentence boundaries or pre-apply the fix to the surviving
  sentence. Note the conditional fix on the `[cut?]` sentence's Report line (for example,
  `if cut accepted: in P2, drop "To address this gap," / expand "EHRs" at next mention`).
- **Faithfulness and self-slop audit.** Re-read revised against original: confirm no number,
  hedge, scope qualifier or tense shifted upward, confirm rewrites introduced no `house-style.md`
  or Pass 1b tic (`-ing` / `, which` tails, stiff vocabulary, mechanical transitions), and
  revert any edit not fixing a failing rule in Passes 0–3 (especially wordier Pass 1b or Pass 3
  paraphrases). When a shell is available and files exist, optionally run
  `python3 <skill-dir>/scripts/audit.py --original <orig> --revised <rev>` (where `<skill-dir>`
  is the directory containing this `SKILL.md`) to verify exact word counts, preserved numbers
  and verbatim `[cut? ...]` spans. On high-stakes drafts over 400 words, an independent
  fresh-context faithfulness check is recommended.

## When not to act

- Keep technical uses ("robust estimator", "key" in key-value, "gated" units, "highlight" for
  figure colour) and hedges required by the evidence.
- Do not inject "voice" or personality. Target plain scientific prose.
- Hollow and AI-sounding differ. Uniform sentence length and spotless grammar are not targets
  to break. A clean audit does not prove human authorship.

## Output

Return, in this order:
1. **Questions for the author.** Quote each phrase, name the missing decision or fact, and
   state whether the answer is a project fact or a citation.
2. **Revised text.** Keep proposed whole-sentence cuts verbatim in `[cut? ...]`.
3. **Report.** One line per changed or flagged sentence: paragraph number, old → new (or
   `[cut?]`), primary rule + failed test (secondary rules in parentheses). Group Pass 3 links
   on one line unless a sentence moved. End with word count before and after (and if `[cut?]`
   proposals are accepted) plus the list of rebuilt sentences.
