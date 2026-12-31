---
name: deslop-social
description: Edit model-drafted social media posts and threads (Bluesky, X/Twitter, short
research posts) to remove AI slop, meta-framing, manufactured drama, vague back-references and
scope-dropping compression while keeping a natural human voice. Run only when the author asks.
disable-model-invocation: true
---

# De-slop pass (social media and research threads)

Edit model-drafted posts and threads so they read like a human researcher talking to peers,
with a clear takeaway and no AI scaffolding. Unlike `deslop` (plain scientific prose), keep a
natural conversational voice, line breaks separating distinct topics, and hook-first ordering
when helpful.

## Ground rules

- **Never invent facts.** Never supply numbers, benchmarks, citations, handles, or causal
  links not in the draft or verified sources.
- **Never strengthen a claim or drop scope to fit character limits.** Under 280/300-char caps,
  cut meta-framing, filler, and redundant examples first. Never delete regime, sample, model
  scale, or hedge qualifiers that turn a study-scoped finding into a universal law.
- **Apply safe edits and ask about missing facts.** Leave uncertain claims intact and ask.
- **Keep author-written lines intact.** Only edit lines that fail a rule below.

## Checks (run in order)

### 1. House style (optional)
If `<skill-dir>/../deslop/house-style.md` exists (where `<skill-dir>` is the directory
containing this `SKILL.md`), apply its punctuation rules (no colon lead-ins, no semicolons
between clauses, no em dashes or spaced en dashes, no "where" relative clauses) and word tics.
On threads, tighten two rules further:
- **Unintroduced back-reference nouns.** Flag nouns pointing back to a label that never
  appeared in earlier posts ("across stages", "the transition", "the mechanism"). Name the
  concept directly or introduce the label first.
- **Vague bare "what".** Flag bare "what" ("to see what survives", "what transfers") when the
  referent can be named from the paper ("which weights survive") or asked. Keep open questions
  whose referent is genuinely unenumerated.

### 2. Social AI-slop rules
- **No meta-framing (writing about writing).** Cut labels announcing the rhetorical role of
  the next sentence: "Quick context:", "Bottom line:", "The twist:", "Here is why:", "Read
  these together and...", "In this thread I'll...". State the content directly instead.
- **Manufactured drama, false surprise and reaction adjectives.** Flag phrasing that asserts
  secrecy, sudden drama, or tells readers how to feel without stating the prior expectation
  or evidence ("quietly rewrote", "turns out", "even wilder", "plot twist", "intriguing",
  "promising", "interesting", "surprising", "notable", "striking", "curious", "fascinating").
  - *Test:* Delete the drama or reaction word. If the factual contrast still stands, cut it.
    If it relies on an unstated expectation, state the expectation only if given in the draft,
    ask, or drop the word. Never delete under negation, lexical negatives ("no", "not",
    "without", "unlikely"), comparatives ("more/less promising"), or when the adjective carries
    a substantive hedge.
  - Also check unquantified evaluative adjectives ("cheap", "cheaper", "small") standing in for
    a real comparison or number. Replace them with the concrete contrast or ask.
- **Not X, it's Y.** State the claim directly unless rebutting a named claim from a specific
  paper or earlier post.
- **Inline rule-of-three padding.** Flag rhythmic three-item lists ("faster, cleaner, and more
  scalable") when an item pads cadence rather than adding a distinct verifiable point. Keep
  concrete triples naming distinct items (three datasets, three mechanisms).
- **Zero-value filler modifiers.** Cut "quick", filler "brief", non-restrictive "just",
  "simply", "actually", "basically". Rare informal emphasis is acceptable (at most once in a
  thread), never stacked or used as a tic. Keep restrictive "just" (= "only"), temporal
  "brief" ("a brief 50 ms stimulus"), and contrastive "actually".
- **Staccato fake-profundity vs. intentional breaks.** Keep blank lines separating distinct
  topics (especially in Post 1). Flag LinkedIn-style single-sentence dramatic drops
  ("They were wrong.\nEverything changed.\nHere is why.").
- **Performative engagement-bait closers.** Cut generic CTAs ("Agree? Let me know in the
  comments", "Repost tweet 1 if useful", "Let's discuss 👇" with no specific prompt). End
  either on a specific question you genuinely want answered, or cleanly on the last point.
- **No decorative bullet lists** when prose reads more naturally, and no buzzword fluff
  (delve, tapestry, landscape, leverage, robust, seamless, unpack, paradigm shift, game-changer).

### 3. Reader payoff and compression audit
- **Post 1 earns the click without meta-teasers.** Lead with the concrete claim or practical
  takeaway, separate distinct beats with line breaks, and avoid vague summary sentences.
- **Introduce papers once and refer back cleanly.** Give the link, handles, and plain-language
  finding once. Refer back by short author name later without restating the whole paper.
- **Character and faithfulness check.** Re-read revised against original to confirm no scope
  qualifier, number, or hedge was dropped during trimming, and no slop tic crept back in. If a
  shell is available and `<skill-dir>/../deslop/scripts/audit.py` exists, optionally run
  `python3 <skill-dir>/../deslop/scripts/audit.py --social --limit 300 --original <orig> --revised <rev>`
  (use `--limit 280` for X).

## Output

Return:
1. **Questions / missing facts** (if any, such as unverified handles or missing baselines).
2. **Revised thread** (ready to post, with exact per-post lengths checked).
3. **Short change log** (each cut or rewording and the rule that caught it).
