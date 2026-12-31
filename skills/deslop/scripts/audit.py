#!/usr/bin/env python3
"""Optional deterministic Pass 4 verifier for deslop and deslop-social.

Checks only what LLMs routinely miscount or miss in Pass 4:
  1. Exact word counts (original, revised with [cut?], revised if [cut?] accepted).
  2. Verbatim [cut? ...] check (supports nested brackets like citations [12, 13]).
  3. Number preservation diff using multisets (preserves signs, decimals, commas,
     scientific notation, and units; strips post headers in --social mode).
  4. Optional --social mode: per-post NFC character counts against a platform limit
     (conservative for ZWJ emojis and X's 23-char t.co URL shortening).

Zero external dependencies (Python 3 stdlib only). Never nominates Pass 1 style edits.
"""

import argparse
from collections import Counter
import re
import sys
import unicodedata
from pathlib import Path

CUT_START_RE = re.compile(r"\[cut\?\s*")
# Matches signed/unsigned integers, comma-grouped thousands, decimals, scientific notation,
# and optional common unit suffixes (e.g., -3.5%, 1e-5, 1,234,567, 100M, 100ms, 50GB).
NUM_RE = re.compile(
    r"(?<![A-Za-z0-9_.])"
    r"([+-]?(?:\d{1,3}(?:,\d{3})+|\d+)(?:\.\d+)?(?:[eE][+-]?\d+)?(?:%|ms|us|ns|kg|mg|km|mm|cm|GB|MB|KB|TB|[kKmMbBtTx×])?)"
    r"(?![A-Za-z0-9_]|\.\d)"
)
# Matches standalone or inline post headers: "1/", "1/10", "**1/**", "**1/10**"
POST_HDR_INLINE_RE = re.compile(r"(?m)^\s*(?:\*\*)?\d+/\d*(?:\*\*)?(?:\s+|$)")
POST_DIVIDER_RE = re.compile(r"(?m)^\s*---+\s*$")


def normalize_ws(text: str) -> str:
    return re.sub(r"\s+", " ", text).strip()


def word_count(text: str) -> int:
    return len(re.findall(r"\b\w+(?:['’.,-]\w+)*\b", text))


def iter_cut_spans(text: str) -> tuple[list[tuple[int, int, str]], list[int]]:
    """Return (balanced_spans, unclosed_positions) for [cut? ...] markers."""
    spans: list[tuple[int, int, str]] = []
    unclosed: list[int] = []
    pos = 0
    n = len(text)
    while pos < n:
        m = CUT_START_RE.search(text, pos)
        if not m:
            break
        start = m.start()
        inner_start = m.end()
        depth = 1
        i = inner_start
        while i < n and depth > 0:
            ch = text[i]
            if ch == "[":
                depth += 1
            elif ch == "]":
                depth -= 1
            i += 1
        if depth == 0:
            spans.append((start, i, text[inner_start : i - 1]))
            pos = i
        else:
            unclosed.append(start)
            break
    return spans, unclosed


def strip_cuts(text: str) -> str:
    spans, _ = iter_cut_spans(text)
    if not spans:
        return text
    out = []
    last = 0
    for start, end, _ in spans:
        out.append(text[last:start])
        last = end
    out.append(text[last:])
    return "".join(out)


def unwrap_cuts(text: str) -> str:
    spans, _ = iter_cut_spans(text)
    if not spans:
        return text
    out = []
    last = 0
    for start, end, inner in spans:
        out.append(text[last:start])
        out.append(inner)
        last = end
    out.append(text[last:])
    return "".join(out)


def extract_numbers(text: str) -> Counter[str]:
    return Counter(NUM_RE.findall(text))


def check_verbatim_cuts(original: str, revised: str) -> tuple[list[tuple[str, bool]], list[int]]:
    orig_norm = normalize_ws(original)
    spans, unclosed = iter_cut_spans(revised)
    results = []
    for _, _, inner in spans:
        snippet = normalize_ws(inner)
        results.append((snippet, bool(snippet) and snippet in orig_norm))
    return results, unclosed


def split_social_posts(text: str) -> list[str]:
    """Split a thread into posts by numbered headers (standalone or inline) or --- dividers."""
    matches = list(POST_HDR_INLINE_RE.finditer(text))
    if matches:
        posts = []
        for idx, m in enumerate(matches):
            body_start = m.end()
            body_end = matches[idx + 1].start() if idx + 1 < len(matches) else len(text)
            body = text[body_start:body_end].strip()
            if body:
                posts.append(body)
        return posts
    if POST_DIVIDER_RE.search(text):
        return [p.strip() for p in POST_DIVIDER_RE.split(text) if p.strip()]
    return [text.strip()] if text.strip() else []


def strip_social_headers(text: str) -> str:
    return "\n\n".join(split_social_posts(text))


def main() -> int:
    ap = argparse.ArgumentParser(description="Deterministic Pass 4 audit for deslop.")
    ap.add_argument("--original", type=Path, help="Original text file")
    ap.add_argument("--revised", type=Path, help="Revised text file (or stdin if omitted)")
    ap.add_argument("--social", action="store_true", help="Check per-post char limits")
    ap.add_argument("--limit", type=int, default=300, help="Char limit per post (default: 300 for Bluesky)")
    args = ap.parse_args()

    revised = args.revised.read_text(encoding="utf-8") if args.revised else sys.stdin.read()
    exit_code = 0

    if args.original:
        original = args.original.read_text(encoding="utf-8")
        orig_cmp = strip_social_headers(original) if args.social else original
        rev_cmp = strip_social_headers(revised) if args.social else revised

        orig_wc = word_count(orig_cmp)
        rev_wc = word_count(unwrap_cuts(rev_cmp))
        acc_wc = word_count(strip_cuts(rev_cmp))
        print(f"Word count: original={orig_wc}, revised(kept)={rev_wc}, revised(cuts_accepted)={acc_wc}")

        cuts, unclosed = check_verbatim_cuts(original, revised)
        if cuts:
            bad_cuts = [s for s, ok in cuts if not ok]
            print(f"[cut?] proposals: {len(cuts)} total, {len(bad_cuts)} non-verbatim")
            for s in bad_cuts:
                print(f"  NON-VERBATIM [cut?]: {s[:120]}")
                exit_code = 1
        if unclosed:
            for pos in unclosed:
                print(f"  UNCLOSED [cut? at char {pos}: {revised[pos:pos+80]!r}")
            exit_code = 1

        orig_nums = extract_numbers(orig_cmp)
        rev_kept_nums = extract_numbers(unwrap_cuts(rev_cmp))
        rev_acc_nums = extract_numbers(strip_cuts(rev_cmp))
        dropped_kept = sorted((orig_nums - rev_kept_nums).elements())
        added_kept = sorted((rev_kept_nums - orig_nums).elements())
        dropped_on_cut = sorted(((orig_nums - rev_acc_nums) - (orig_nums - rev_kept_nums)).elements())
        if dropped_kept:
            print(f"Numbers missing in revised: {dropped_kept}")
            exit_code = 1
        if added_kept:
            print(f"Numbers added in revised (verify not invented): {added_kept}")
        if dropped_on_cut:
            print(f"Numbers inside [cut?] proposals: {dropped_on_cut}")
        if not dropped_kept and not added_kept:
            print("Numbers: exact match (before accepting cuts)")
    else:
        print(f"Word count: {word_count(strip_social_headers(revised) if args.social else revised)}")

    if args.social:
        posts = split_social_posts(revised)
        over = 0
        print(f"Social posts ({len(posts)} total, limit={args.limit} NFC chars; conservative for ZWJ emoji / X t.co):")
        for i, post in enumerate(posts, 1):
            n = len(unicodedata.normalize("NFC", post))
            status = "OK" if n <= args.limit else f"OVER BY {n - args.limit}"
            if n > args.limit:
                over += 1
                exit_code = 1
            print(f"  Post {i:2d}: {n:3d} chars [{status}]")
        if over:
            print(f"WARNING: {over} post(s) exceed {args.limit} chars")

    return exit_code


if __name__ == "__main__":
    raise SystemExit(main())
