# Follow-up integration

Run only when the author replies to Questions, `[cut?]` proposals or author-text proposals
(skipping Passes 0–4):

1. **Lock untouched text.** Edit only sentences (or a Pass 0 G paragraph) with an answered
   Question, an accepted `[cut?]` or proposal, a Pass 4 Report-noted follow-up fix (even if
   that fix lands in an otherwise untouched paragraph), or an explicit author edit request.
2. **Minimal-syntax binding.** Weave each author-supplied fact into its flagged slot in plain
   scientific register, with no editorial gloss, justification padding or added commentary.
3. **Apply decisions.** Delete accepted `[cut? ...]` sentences (applying Report-noted opener
   or acronym fixes). Unwrap rejected `[cut? ...]` verbatim (integrating any answered Question
   or explicit edit). Leave undecided `[cut? ...]` wrapped verbatim. Apply accepted
   author-text proposals and leave rejected ones verbatim.
4. **Targeted audit.** Run Pass 1a on newly inserted or rewritten wording, and Pass 1b only on
   newly inserted or rewritten wording in model-drafted paragraphs (never run Pass 1b on
   author-written paragraphs, and never re-edit untouched words of a sentence that only
   received a mechanical opener or acronym fix). Run Pass 4 faithfulness and self-slop checks
   on modified wording (not untouched original words), plus full-draft consistency (raising
   Questions only, never silently editing locked text) and full-draft word count.
5. **Output.** Return remaining unanswered Questions (plus any new consistency Questions), the
   full updated Revised text, and a follow-up Report covering only newly applied changes plus
   the updated full-draft word count.
