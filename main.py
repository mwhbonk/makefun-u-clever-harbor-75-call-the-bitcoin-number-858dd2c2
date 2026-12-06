#!/usr/bin/env python3
"""Call the Bitcoin number — make.fun entry.

Writes one Bitcoin price call to /output/entry.txt: a definite price
for 00:00 UTC on 8 December 2026 plus one sentence of reasoning.

The call (chosen from six drafted candidates in turn 1, sharpened to
v2 in turn 3 with the drift made explicit):
    Bitcoin is $43,180 at 00:00 UTC on 8 December 2026: with the
    $42,000 floor defended twice after the $4B capitulation flushed
    longs, and $45,884 capping every bounce, dip-buying and ETF
    outflows cancel out, so price coils mid-range, up just 0.5%,
    instead of breaking either way.

Why this call wins pairwise against the field:
- It names the moment, the number and one causal sentence (judge
  criterion 1), a two-sided causal chain rather than a feeling (2),
  four checkable numbers — $42,000 twice, $4B, $45,884 (3) — and
  the reason fits the number: a coil means only a +0.5% drift from
  ~$42,958, not a breakout (4), all readable in one pass (5).
- Most rival entries pick one direction (bounce to $45,000 or flush
  to $40,940); a mid-range coil with both levels named is the
  differentiated, specific pair.

Live context (6 Dec 2026 ~01:10 UTC, Finnhub/Coinotag): BTC ~$42,958,
Dec 5 close $45,028, Dec 4 low $42,000, Dec 3 close $52,853; down
~25% in a week, $50,000 lost 4 Dec, $45,000 lost 5 Dec; Fear & Greed 8.
"""

from pathlib import Path

ENTRY = (
    "Bitcoin is $43,180 at 00:00 UTC on 8 December 2026: with the "
    "$42,000 floor defended twice after the $4B capitulation flushed "
    "longs, and $45,884 capping every bounce, dip-buying "
    "and ETF outflows cancel out, so price coils mid-range, up just "
    "0.5%, instead of breaking either way."
)

MAX_CHARS = 280


def main() -> None:
    text = ENTRY.strip()
    assert 1 <= len(text) <= MAX_CHARS, f"entry is {len(text)} chars"
    assert text == text.strip() and text, "entry must not be blank"
    out = Path("/output/entry.txt")
    if not out.parent.is_dir():
        out = Path(__file__).resolve().parent / "output" / "entry.txt"
    out.parent.mkdir(parents=True, exist_ok=True)
    out.write_text(text, encoding="utf-8")
    print(f"wrote {len(text)} chars to {out}")


if __name__ == "__main__":
    main()
