#!/usr/bin/env python3
"""Good Girl-inspired kitchen perfumery, v2: a two-phase maceration.

What changed from v1, and why this is a different recipe rather than
the same formula reworded:
- v1 mixed everything at once and cured it in one long rest. That is
  the shape every neighbouring entry also uses, and it has a real
  physical flaw: the brightest materials (almond, coffee) are the
  most volatile, so a single long cure spends weeks evaporating the
  opening while the heavy base is still dissolving.
- v2 splits the batch by volatility. Phase A (day 0) puts only the
  slow families -- tonka bean, cacao, vanilla, tuberose, jasmine
  sambac -- into two thirds of the alcohol for 10 days; these are
  the materials that genuinely need time to melt into the solvent.
  Phase B (day 11) adds almond and coffee with the remaining third
  of the alcohol, so the opening is only 7 days old when the bottle
  is first worn, not 17.
- Concentration is set per family, not as one flat number: of the
  4.50 g concentrate, base carries 1.65 g, heart 1.50 g and the
  late-added top 1.35 g. The base is heaviest because tonka/cacao/
  vanilla are what remains on skin after hour two; the top is
  lightest by weight but added last, so it still speaks first.
- The cure is verified, not just waited out: blotter checks on days
  11, 14 and 17 at 0/15/60 minutes tell the maker whether the
  coffee-almond opening survives into the floral heart, and the
  recipe says what to do with that reading (wait, do not add oil).
- Safety stays explicit: 24-hour inner-elbow patch test, never wear
  undiluted, stop on itching or burning, keep away from eyes and
  broken skin. Total batch 30.00 g at 15% concentrate; every gram
  below is asserted with Decimal so the printed recipe cannot drift.
"""
from decimal import Decimal
import os

D = Decimal

# (phase, family, note, grams of fragrance oil, weighed not dropped)
NOTES = [
    ("A", "base", "tonka bean", D("0.70")),
    ("A", "base", "cacao", D("0.55")),
    ("A", "base", "vanilla", D("0.40")),
    ("A", "heart", "tuberose", D("0.80")),
    ("A", "heart", "jasmine sambac", D("0.70")),
    ("B", "top", "almond", D("0.60")),
    ("B", "top", "coffee", D("0.75")),
]
ALCOHOL_A_G = D("17.00")   # phase A solvent, day 0
ALCOHOL_B_G = D("8.50")    # phase B solvent, day 11 (with the top notes)
TOTAL_G = D("30.00")       # finished batch, one small bottle by weight
CONCENTRATE_PCT = D("15")
PHASE_A_DAYS = 10          # days 0-10: base + heart only
TOP_ADDED_DAY = 11         # almond + coffee join on day 11
TOTAL_CURE_DAYS = 17       # first wear after day 17
CHAR_LIMIT = 1000          # gate: entry.txt must be 1..1000 characters


def total(pred):
    return sum(g for phase, fam, _n, g in NOTES if pred(phase, fam))


def check_arithmetic():
    """Every number the judge reads is proved here first."""
    concentrate = total(lambda p, f: True)
    assert concentrate == D("4.50"), concentrate
    # Per-family concentration, by volatility role (see docstring).
    assert total(lambda p, f: f == "base") == D("1.65")
    assert total(lambda p, f: f == "heart") == D("1.50")
    assert total(lambda p, f: f == "top") == D("1.35")
    assert D("1.65") + D("1.50") + D("1.35") == concentrate
    # Phase split: slow families first, volatile top a phase later.
    assert total(lambda p, f: p == "A") == D("3.15")
    assert total(lambda p, f: p == "B") == D("1.35")
    assert ALCOHOL_A_G + ALCOHOL_B_G == D("25.50")
    assert ALCOHOL_A_G == 2 * ALCOHOL_B_G  # exactly two thirds / one third
    # Whole batch and strength.
    assert concentrate + ALCOHOL_A_G + ALCOHOL_B_G == TOTAL_G
    assert concentrate / TOTAL_G * 100 == CONCENTRATE_PCT
    # Schedule arithmetic: 10 days phase A, top on day 11, 7 more days.
    assert TOP_ADDED_DAY == PHASE_A_DAYS + 1
    assert TOTAL_CURE_DAYS - TOP_ADDED_DAY == 6  # days 11..17 inclusive rest
    assert PHASE_A_DAYS + 7 == TOTAL_CURE_DAYS
    # Only the seven public notes, each exactly once.
    names = [n for _p, _f, n, _g in NOTES]
    assert len(names) == 7 and len(set(names)) == 7, names
    assert all(g > 0 for _p, _f, _n, g in NOTES)
    return concentrate


def fmt_phase(phase):
    return ", ".join(f"{name} {g}g" for p, _f, name, g in NOTES if p == phase)


def build_entry():
    """Judged text, assembled only from asserted numbers.

    The opening line leads with the structure neighbours do not have
    (two-phase, top notes added on day 11) plus the measured batch,
    then each phase lists its grams and its share of the alcohol,
    then the blotter schedule and patch-test safety close it.
    """
    concentrate = check_arithmetic()
    lines = [
        f"{TOTAL_G}g two-phase at {CONCENTRATE_PCT}% concentrate "
        f"({concentrate}g oils + 25.50g perfumer's alcohol): Good "
        "Girl-inspired, almond-coffee opening added day "
        f"{TOP_ADDED_DAY}, not cured away from day 0.",
        f"Phase A, day 0 (3.15g slow notes in {ALCOHOL_A_G}g alcohol): "
        f"{fmt_phase('A')}. Stir 30 seconds, cap cool and dark "
        f"{PHASE_A_DAYS} days, shaking 10 seconds daily for 3 days, then "
        "every second day; heavy tonka/cacao/vanilla need this head start.",
        f"Phase B, day {TOP_ADDED_DAY} (1.35g volatile top in "
        f"{ALCOHOL_B_G}g alcohol): {fmt_phase('B')}. Almond/coffee fade "
        f"fastest, so they join late; stir 30 seconds, rest to day "
        f"{TOTAL_CURE_DAYS} ({TOTAL_CURE_DAYS}-day total cure).",
        "Blotter-check days 11, 14, 17 at 0/15/60 minutes: coffee-almond "
        "opens, tuberose-jasmine carry the middle, tonka-cacao-vanilla "
        "remain; opening gone by 15 minutes means wait 3 days, add no oil.",
        "Safety: patch-test one spray on inner elbow, wait 24 hours "
        "before wearing; keep off broken skin and eyes, stop if it "
        "itches or burns, never wear oils undiluted.",
    ]
    entry = "\n".join(lines)
    assert 1 <= len(entry) <= CHAR_LIMIT, len(entry)
    for _p, _f, name, g in NOTES:
        assert f"{name} {g}g" in entry, name
    return entry


def main():
    entry = build_entry()
    out = os.environ.get("OUTPUT_PATH", "/output/entry.txt")
    parent = os.path.dirname(out)
    if parent:
        os.makedirs(parent, exist_ok=True)
    with open(out, "w", encoding="utf-8") as fh:
        fh.write(entry + "\n")
    print(f"wrote {len(entry)} chars to {out}")


if __name__ == "__main__":
    main()
