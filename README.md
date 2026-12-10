# Differentiation: atoms from one kind of break

A framework that builds every lasting atom from a single kind of break, and computes its mass from the same movement that gives the proton-to-electron mass ratio. All the rules are written once, in the classes under `framework/`, and guards check them before any computation runs.

## See it

- [The film](https://claude.ai/artifact/WY7nSnMp9fRTMKLiVC3bEA): the whole idea as one animated story, from the first break to the atoms.
- [Step by step](https://claude.ai/artifact/8GGJ8hX5QdcFDLgRtJM3JA): every calculation from the first break to each lasting atom, run live, with the standard-physics reading beside each step.

The same pages are in `docs/`, with a plain-language start page (`docs/index.html`).

## Results

| What | Result | Status |
|---|---|---|
| Fine-structure constant | 1/α = 4π/c = 137.035999198 | exact |
| Proton ÷ electron | 1836.152671 | the guard's target is 1836.152674. The twist is 2/9 − 0.459 × E × pull and lean² is ½ − 0.2411481 × E × pull; the 0.459 is recorded, not derived |
| Lasting forms, x = 1 to 20, W ≥ 2x | 44 of 44 | one extra form (Ca-45); H-1 (the unit) and He-3 have W < 2x and are not covered |
| Weight numbers, x up to 30 | 73 of 73 | a check, not a prediction: a form with W = 2x + e is built with e joins. One configuration (parts and turns) each |
| He-4 mass | 0.0000 % off | exact |
| He-4 and C-12 to Zn-70 masses | all within ±0.03 %; 68 of 73 atoms within 0.02 %, 61 within 0.01 % | from C-12 on: typical 0.007 %, mean −0.003 %; N-14 (−0.021 %) and F-19 (−0.025 %) are the two past 0.02 %. C-12 (−0.004 %) and O-16 (+0.003 %) by the closing, a reading, see below |
| H-2 | −0.001 % | one stroke takes the rate of one more joined at one stroke, E / (s(1) − s(2)) = 0.0778 %, in place of the layer; a reading, see below (with the layer in full: −0.63 %) |
| Li-6, Li-7 | +0.016 %, +0.009 % | by the lone stroke on one whole cut, a reading, see below (without it: −0.19 and −0.17 %) |
| Be-9, B-10, B-11 | −0.085, −0.096, −0.051 % | open: the last piece on two to four whole cuts is only partly taken in |

![Every lasting atom](images/all-atoms-2026-12-09.png)

(The chart is the 9 Dec state, with the flat half for every join. The table above is the current reading.)

![Map of the exact results](images/exact-mappings-2026-12-09.png)

## What is recorded or chosen, not derived

- **The twist's departure.** `movement.TWIST` is 2/9 less 0.459 × E × pull. The 0.459 is a recorded number. With the twist exactly 2/9 and lean² exactly ½ the ratio is 1836.153802; with the twist exactly 2/9 and the code's lean² it is 1836.273314.
- **0.2411481** (`constants.S_CHANCE`) is taken as recorded, not recomputed.
- **Rules settled with the measured masses in view.** No measured atom is a numeric input, but these choices were made by comparing readings with the measurements; the comments where they live say so:
  - the foundation half of `relations_held`, which stops the relations at 12 per part (the span-only count drifted to −0.24 % at Zn);
  - orphan parts read with no foundation (read from their own top they drift to −0.15 % at Zn);
  - the base W (m_p + m_e) in `mass_released` (taken off W m_p + x m_e, He-4 came out one electron share light);
  - of the six readings `derived_weight` prints, the first ("split by depth, layer") is the one reported above.
- **The twist split of a relation, by depth (10 Dec).** The join mechanics (`structure.Configuration.join`) split a join's twist by depth: d / (d + D) leaves. The mass used a flat half for every join. `pylons.Structure.relations_leaving` now applies the join's split to every relation that holds: d / (d + 1) at foundation depth d. The split is the join's own; reading a relation's joiner as one cut of own depth 1 is a reading, and it was adopted after seeing that the flat half left the atoms from C-12 on 0.007 % heavy on average. With the flat half (still printed, second column): 41 of 73 within 0.01 %, 65 within 0.02 %.
- **The layer of one stroke (10 Dec).** The proton's rate ε = E / (k − s(5)) is the rate of one more joined at four strokes, and the layer ε₂ is that rate one layer out. For one stroke alone (H-2) `weigh.Weigher.releases` now takes the same rate at one stroke, E / (s(1) − s(2)), once (`constants.rate_joined`). No new number: s(1) is the lone turn, 0.211325. It is a reading, adopted after seeing that H-2 lacks 0.0768 % where this rate is 0.0778 %: one atom, close but not exact. What Be and B take is not settled by it.
- **Coverage.** H-1 is the unit, not a prediction. He-3 (W < 2x) has no configuration.

## Two readings in the reported result since 10 Dec

Found on 10 Dec by grouping the atoms that were left over, so chosen with the measured masses in view. Each rests on two atoms. Both use rates already in the framework and add no number. `derived_weight` prints the result without them as its second column: 58 of 73 within 0.01 %, 64 within 0.02 %, largest miss 0.194 % (Li-6).

- **The bubble closes.** One break's own run of three or four whole cuts, with nothing joined and no stroke left alone, closes on itself, first and last place connecting: one more joined, ε, once for the atom (`pylons.closes`). C-12 goes from +0.026 % to −0.004 %, O-16 from +0.025 % to +0.003 %. Five cuts do not close: first to last is four steps, strength 1/5, under the load of one turn (0.2113), the same edge as the 7.356° left round a pair. The same structures with a join or a lone stroke on them (C-13, N-14, N-15, O-17, O-18, F-19) show no closing. Rests on two atoms.
- **A stroke left alone on one whole cut** takes the rate of one more joined at one stroke, as H-2 does (`pylons.lone_stroke_on_one_cut`). Li-6 goes from −0.194 % to +0.016 %, Li-7 from −0.171 % to +0.009 %. Rests on two atoms.

## Leads (not in the reported result)

- **Light by depth.** Counted from the top of the earliest pylon that is still active to the front (`pylons.depth_from_earliest_active_pylon`), the depth goes on past calcium (Fe 12, Ni 13, Zn 14) and the measured light per unit rises, peaks at depth 12 to 13 and comes down: an arch. `python -m framework.light_tests` prints it (T4). The guard `earliest_active` still asserts the other reading of that depth.
- **Held turns pair.** Along one element, a held turn left alone brings less light than a unit of the bare structure, and the one that pairs it brings more (Ca-43: 167 E, Ca-44: 235 E, against 189 E). The mass gives every held turn the same.
- **What is still open.** Be-9, B-10, B-11, N-14 and F-19: a last piece (a lone stroke or an extra break) resting on two to four whole cuts is only partly taken in, and nothing here says by how much.

## For physicists

`PHYSICS.md` translates the framework's words into standard ones and gives the mass formula in the usual notation. `docs/index.html` is a plain-language start page; it opens `docs/film.html` (an animation) and `docs/steps.html` (every calculation step by step, with the standard-physics reading beside each).

## Running it

```
pip install -r requirements.txt
python -m framework.settled          # every settled rule, as a guard
python -m framework.check_model      # the lasting forms against the pairing rule
python -m framework.derived_weight   # the mass of every lasting atom to x = 30
```

`derived_weight` stops if any guard fails. Measured masses come from `periodictable` (AME); the lasting forms come from `data/stability_order.csv`. No measured atom is used as an input.

## Layout

| File | What it holds |
|---|---|
| `framework/constants.py` | k, c, E, the pull, ε, ε₂, the 9.899 ladder |
| `framework/movement.py` | the movement and its exact conversion (amplitudes squared) |
| `framework/pylons.py` | breaks, joins, places, relations (span and foundation strength), parts and orphans, actualisation depth |
| `framework/configurations.py` | every configuration the rules allow; the one that gives each weight number |
| `framework/weigh.py` | weight of nodes through actualisation depth, releases, mass |
| `framework/measure.py` | the measured side, in the framework's units |
| `framework/rules.py` | the registry of rules, and where each one lives (class, superseded or missing) |
| `framework/settled.py` | the guards |
| `framework/check_model.py` | the lasting forms of the table; the pairing rule checked against them |
| `PHYSICS.md` | the framework's terms in standard physics terms |
| `docs/` | start page, animation and step-by-step page (open `docs/index.html` in a browser) |
| `framework/derived_weight.py` | the full table |
