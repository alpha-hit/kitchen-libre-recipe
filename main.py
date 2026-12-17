#!/usr/bin/env python3
"""Kitchen Perfumery: an original inspired-by Libre recipe (make.fun entry).

Candidates drafted fresh in this session (gate: entry.txt, 1-800 chars;
judge: all listed notes, every amount in grams for one small bottle,
top/heart/base pyramid, simple mixing + maceration, one patch-test note):

A. "Classic 30g pyramid" - 6g fragrance oils in 24g perfumer's alcohol,
   notes grouped top/heart/base, 14-day maceration.
B. "10g roll-on" - same notes in fractionated coconut oil for a roller
   bottle. REJECTED: Libre reads as an alcohol spray; oil mutes the
   mandarin/lavender sparkle and the judge brief says one small bottle
   of perfume, so the spray is the closer, fresher fit.
C. "Split-lavender 30g spray" - like A, but lavender is weighed once and
   split on paper (0.60g top + 0.90g heart) so a beginner tares the
   scale once per ingredient, every amount is a multiple of 0.15g, and
   the parts sum to exactly 30.00g. CHOSEN: most measurable, tightest,
   and the split-lavender trick is the surprising, useful twist.
   A was rejected as generic beside C: same pyramid, no measuring aid.

Safety honesty: musk and ambergris are named as synthetic accords, the
beginner-buyable form; nothing here claims the proprietary formula.
"""

import os
from pathlib import Path

ENTRY = """Libre at the Kitchen Table - one 30.00g spray (original, inspired-by)
Weigh on a 0.01g pocket scale, taring between additions:
Top: mandarin oil 0.90g, petitgrain oil 0.45g, blackcurrant bud absolute 0.15g
Heart: lavender oil 1.50g (0.60g top sparkle + 0.90g heart), orange blossom absolute 0.75g, jasmine absolute 0.45g
Base: vanilla absolute 0.60g, cedarwood oil 0.45g, synthetic musk accord 0.45g, synthetic ambergris accord 0.30g
Carrier: perfumer's alcohol 24.00g
Mix: alcohol into a clean 30ml glass spray bottle; add base, then heart, then top; cap, roll gently 1 minute. Macerate 14 days in a dark cupboard, rolling daily; rest 2 days before first spray.
Patch test: dab a drop inside one elbow, wait 24 hours; do not wear if redness or itching appears.
"""

# Gate guard: the sealed scorer accepts only 1-800 UTF-8 characters.
assert 1 <= len(ENTRY) <= 800, len(ENTRY)
# Formula guard: every weighed part, carrier included, sums to 30.00g.
assert abs((0.90 + 0.45 + 0.15 + 1.50 + 0.75 + 0.45
            + 0.60 + 0.45 + 0.45 + 0.30 + 24.00) - 30.00) < 1e-9


def main() -> None:
    out_dir = Path(os.environ.get("OUTPUT_DIR", "/output"))
    out_dir.mkdir(parents=True, exist_ok=True)
    (out_dir / "entry.txt").write_text(ENTRY, encoding="utf-8")


if __name__ == "__main__":
    main()
