# deslop

A [Claude Code](https://docs.anthropic.com/en/docs/claude-code) plugin with two skills:
- **`/deslop`** edits model-drafted scientific and grant prose to cut hollow sentences,
  checklist paragraphs and placeholder specifics without inventing facts.
- **`/deslop-social`** edits model-drafted social media posts and research threads (Bluesky,
  X/Twitter) to remove meta-framing, manufactured drama, reaction adjectives and
  compression-induced overclaiming while preserving a human voice.

When a fix needs a number, protocol or baseline, both skills ask you for it and leave the
sentence alone. They clean drafts before you put your name on them. They do not detect AI
text. To improve prose you wrote yourself, use
[paper-sharpener](https://github.com/borgr/paper-sharpener).

## What `/deslop` catches

Model drafts are fluent, so word lists catch little. Most of what gives them away is content
that is thinner than its form.

| Rule | The draft says | What the reader experiences |
|---|---|---|
| A. Nothing new | "a gain counts only when it appears on unseen patients" | Every proposal says this. It spends lines meant for your method |
| B. Said twice | "The real clinics measure progress: a gain counts only when..." | The second half repeats the first with the facts the first lacked |
| C. Figure for a mechanism | datasets "feed" training, WP1 "hands" WP2 | It sounds like an explanation, yet no step is named |
| D. Unearned totality | "every session records", "solely due to" | Every? Trust drops for the whole paragraph |
| E. Placeholder specifics | "pre-specified thresholds", "selected layers" | It reads as concrete, but no choice was made |
| F. No stake | "we will investigate", "more robust" | Nothing can fail, so nothing is promised |
| G. Checklist paragraph | ethics, compute, a pilot and code release, one sentence each | Every box at the same volume, so the reader cannot tell what the plan hinges on |

Each rule has a test that must fail before anything is flagged, and a Keep list so it leaves
good human prose alone. Later passes handle wording tics, editorial hype and reaction
adjectives, jargon and terminology drift, sentence flow after Gopen & Swan's "The Science of
Scientific Writing", and post-cut continuity.

Follow-up integration lives in `skills/deslop/references/followup.md` so it is loaded only when
you reply to Questions or `[cut?]` proposals. An optional Pass 4 helper script
(`skills/deslop/scripts/audit.py`) checks exact word counts, per-post social character limits,
preserved numbers and verbatim `[cut? ...]` spans deterministically.

The output puts questions for you first, then the revised text with proposed cuts marked
`[cut? ...]`, then one report line per change.

## Install

As a plugin:

```sh
claude plugin marketplace add borgr/deslop
claude plugin install deslop@deslop
```

Or link the skill directories, so `git pull` updates them:

```sh
git clone https://github.com/borgr/deslop.git ~/deslop
ln -s ~/deslop/skills/deslop ~/.claude/skills/deslop
ln -s ~/deslop/skills/deslop-social ~/.claude/skills/deslop-social
```

Both skills run only when asked (`/deslop` or `/deslop-social` followed by the text or file).

## Make it yours

`skills/deslop/house-style.md` holds one author's word and punctuation rules (no colon
lead-ins, no semicolon chains, no em dashes, no "where" relative clauses, no bare "what" as a
noun). They are preferences, and pre-2023 papers break them freely. Replace the file with your
own list, or delete it to skip that pass.

## How well it works

The rules were tuned against introductions of four pre-2023 papers and tested blind on 20
held-out paragraphs, 12 human and 8 model-written. On that set the content rules flag model
paragraphs about five times as often as human ones (1.5 to 2.4 flags per model paragraph,
0.25 to 0.42 per human one), across two Claude annotators and an independent Gemini review.
Rule G never fired on human text.

Every annotator still told the human and model paragraphs apart 20 times out of 20, so some of
what gives model text away is outside these rules. Uniform sentence length is a likely part
of it. A clean run does not make a draft read as human.

The test material, the key and all annotations are in [`eval/`](eval/README.md).

## Contributing

Run the skill on real drafts and report what it got wrong. [`REVIEW_PROMPT.md`](REVIEW_PROMPT.md)
is a ready-made brief for having another model test, criticize and extend the skill against
`eval/`. A new rule needs the same form as the existing ones (pattern, test, fix, keep list)
and evidence that it fires on model text more than on human text.

## Related skills and sources

- `self-check` in [paper-sharpener](https://github.com/borgr/paper-sharpener) queries a
  finished paper against itself (numbers, cross-references, claim calibration, terminology
  drift). Run `self-check` after `deslop` before submission.
- Grant-writing skills in `borgr/bsf-review` budget emphasis devices, including "not X but Y"
  (D4). `deslop` cuts only the empty cases.
- Sources: the author's corrections to model drafts of grant proposals; the pattern catalog in
  [blader/humanizer](https://github.com/blader/humanizer) (MIT), which builds on Wikipedia's
  "Signs of AI writing"; Gopen & Swan, "The Science of Scientific Writing" (American Scientist,
  1990).

---
More tools and guides by Leshem Choshen: [tools](https://borgr.github.io/tools/) · [guides](https://borgr.github.io/guides/) · [homepage](https://borgr.github.io/)
