# deslop

A [Claude Code](https://docs.anthropic.com/en/docs/claude-code) skill for editing scientific
and grant prose that a language model drafted. It cuts or questions what makes such text read
as hollow and machine-made, and it never invents a fact to do so. When a fix needs a number,
a protocol or a baseline, deslop asks you for it and leaves the sentence alone.

It is for cleaning a draft before you put your name on it. It does not teach you to write
better and it does not detect AI text. To improve prose you wrote yourself, use
[paper-sharpener](https://github.com/borgr/paper-sharpener).

## What it catches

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

Each rule has a test that must fail before anything is flagged, and a list of what to keep, so
it leaves good human prose alone. Later passes handle wording tics, jargon and terminology
drift, and sentence flow after Gopen & Swan's "The Science of Scientific Writing".

The output puts questions for you first, then the revised text with proposed cuts marked
`[cut? ...]`, then one report line per change.

## Install

As a plugin:

```sh
claude plugin marketplace add borgr/deslop
claude plugin install deslop@deslop
```

Or link the skill directory, so `git pull` updates it:

```sh
git clone https://github.com/borgr/deslop.git ~/deslop
ln -s ~/deslop/skills/deslop ~/.claude/skills/deslop
```

The skill runs only when asked. Type `/deslop` followed by the text or the file.

## Make it yours

`skills/deslop/house-style.md` holds one author's word and punctuation rules (no colon
lead-ins, no semicolon chains, no em dashes, no "where" clauses, no "what" as a noun). They
are preferences, and pre-2023 papers break them freely. Replace the file with your own list, or
delete it to skip that pass.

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
`eval/`. A new rule needs the same form as the existing ones (pattern, test, reader line, fix,
keep list) and evidence that it fires on model text more than on human text.

## Sources

- The author's corrections to model drafts of grant proposals.
- The pattern catalog in [blader/humanizer](https://github.com/blader/humanizer) (MIT), which
  builds on Wikipedia's "Signs of AI writing".
- Gopen & Swan, "The Science of Scientific Writing" (American Scientist, 1990).

---
More tools and guides by Leshem Choshen: [tools](https://borgr.github.io/tools/) · [guides](https://borgr.github.io/guides/) · [homepage](https://borgr.github.io/)
