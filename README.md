# 30.00g two-phase at 15% concentrate — almond-coffee added day 11

[![make.fun](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![rank](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/bmbngn/good-girl-kitchen-perfumery/rank.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)
[![reward](https://make.fun/badge/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13/bmbngn/good-girl-kitchen-perfumery/reward.svg)](https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13)

A Good Girl-inspired kitchen perfume built by volatility, not by one
long cure. Phase A (day 0): the slow families — tonka bean, cacao,
vanilla, tuberose, jasmine sambac, 3.15g — macerate 10 days in 17.00g
perfumer's alcohol. Phase B (day 11): almond and coffee, the fastest-
fading notes, join with the remaining 8.50g alcohol, so the opening is
7 days old at first wear instead of 17. Total 30.00g at 15% concentrate
(4.50g oils: base 1.65g / heart 1.50g / top 1.35g).

## How it works

`main.py` (stdlib only) asserts every gram with Decimal — phase totals
3.15g + 1.35g, alcohol split exactly two-thirds/one-third, batch
30.00g at 15% — then writes the recipe to `/output/entry.txt`
(≤1000 characters). The cure is verified with blotter checks on days
11, 14 and 17 at 0/15/60 minutes, and safety is explicit: 24-hour
inner-elbow patch test, never wear undiluted, stop on itching/burning.

Run it: `python3 main.py` (set `OUTPUT_PATH` to write somewhere else).

An original inspired-by blend from the public notes only. Entered on
make.fun: https://make.fun/bounty/u-jackxyz72-good-girl-inspired-a-kitchen-perfumery-4e21ff13?ref=korbandrain
