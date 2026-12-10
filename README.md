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
| Proton ÷ electron | 1836.152673424 | inside the measured 1836.152673426(32). Nothing measured goes in (since 10 Dec). lean² is ½ − 0.2411481 × g and the twist is 2/9 − (½ − (2/3)² k) × g ÷ (1 + g)², with g = E × pull. The lean's number is computed; the twist's form is a reading, see below |
| Muon ÷ electron, tau | 206.7682826, 1776.985 MeV | from the same two angles. Measured: 206.7682827(46), 0.02 uncertainties apart; 1776.93 ± 0.09 MeV, 0.6 apart |
| Lasting forms, x = 1 to 20, W ≥ 2x | 44 of 44 | one extra form (Ca-45); H-1 (the unit) and He-3 have W < 2x and are not covered |
| Weight numbers, x up to 30 | 73 of 73 | a check, not a prediction: a form with W = 2x + e is built with e joins. One configuration (parts and turns) each |
| He-4 mass | 0.0000 % off | exact |
| He-4 and C-12 to Zn-70 masses | all within ±0.03 %; 68 of 73 atoms within 0.02 %, 57 within 0.01 % | from C-12 on: typical 0.008 %, mean 0.000 %; N-14 (−0.021 %) and F-19 (−0.025 %) are the two past 0.02 %. C-12 (−0.004 %) and O-16 (+0.003 %) by the closing, a reading, see below |
| H-2 | −0.001 % | one stroke takes the rate of one more joined at one stroke, E / (s(1) − s(2)) = 0.0778 %, in place of the layer; a reading, see below (with the layer in full: −0.63 %) |
| Li-6, Li-7 | +0.016 %, +0.009 % | by the lone stroke on one whole cut, a reading, see below (without it: −0.19 and −0.17 %) |
| Be-9, B-10, B-11 | −0.085, −0.096, −0.051 % | open: the last piece on two to four whole cuts is only partly taken in |
| Ga to Pb, 190 lasting forms | all 190 within 0.02 %, 157 within 0.01 %; typical 0.007 % | by the arch over the kinds, see below. Before it (first run, 10 Dec): all too light, up to −0.17 % at Pb-208 |
| All 263 lasting forms, H-2 to Pb-208 | 258 within 0.02 %, 214 within 0.01 % | from C-12 on: typical 0.007 % (about 9 MeV), furthest F-19 −0.025 % |

![Every lasting atom to x = 30](images/all-atoms.png)

(Drawn from the code as it stands by `python -m framework.chart`.)

![Map of the exact results](images/exact-mappings-2026-12-09.png)

## What is recorded or chosen, not derived

- **The twist is computed; its form is a reading (10 Dec).** `movement.twist`: 2/9 − (½ − (2/3)² k) × g ÷ (1 + g)², with g = E × pull. No measured number goes in any more. What it says happens: the act twists by 2/9; what has not settled is the remaining tension, which wants to resolve (energy and gravity are that one thing); resolving is un-twisting. The direction, read at one end of a tension that has two, gives up half of g. The configuration, k, gets twist back through the cut's two ends. The double is a product, never the ends added: each end falls with the rest, 2/3 × 2/3. The same count gives the twist itself, one end with the picked and one with the rest, 1/3 × 2/3 = 2/9. The amount passes its own level once for each end: an amount passing a level of range x arrives divided by 1 + x, so g arrives as g ÷ (1 + g)². The two ends live with the tension, so all of this is on the twist and not on the lean.
  - **Where it lands.** Proton ÷ electron 1836.152673424 against the measured 1836.152673426(32): inside the measurement. Muon ÷ electron 0.02 uncertainties from measured.
  - **Standing.** A reading, not a derivation. The first-order form, ½ − (2/3)² k, was found by trying simple expressions against what the muon and the proton ask of the twist (0.459216 ± 0.000143 and 0.4592189 ± 0.0000001 of g; the two measurements agree). In a family of 533 simple expressions it stands alone; a made-up target gets a hit that close 0.4 % of the time, and the family was drawn up afterwards. The level step was added after seeing that what was left, 0.37 parts per billion, was of the size of the next order in g. Other next-order forms land inside the proton's measurement too (g less g², less (8/9) g², less (1 − k) g²) and the proton cannot tell them apart; the level is taken because it is the framework's own rule. The same level on the lean as well puts the proton 0.36 parts per billion low again, so it is on the twist alone. The reading in the author's statements was put together after the numbers were seen.
  - **Tried and set aside.** The two ends read at k and at c, (2/9)(k + c): proton 2.0 parts per billion low. Half of h(1/3), 0.459148 of g: 10 high. 5 k: misses the muon by 3.2 uncertainties. The spiral with volume on the lean with the twist whole (lean² = ½ + g/26): fits the muon, leaves the proton 9.8 parts per million low. Twist back on the lean as well: the muon misses by hundreds of uncertainties. `python -m framework.last_amounts` prints these beside the twist the measured muon asks for (`movement.TWIST_RECORDED`, the one recorded number until 10 Dec: proton 1836.152671).
- **0.2411481 is computed, not recorded (10 Dec).** `constants.not_cohering_by_chance` builds it from its definition: the share not cohering, (1 − along ÷ √all) ÷ 2, averaged over many strokes joined by chance. Nothing is put in; the same definition gives 0.211325 for one stroke and k for four that agree. One reading in it is still open in the record: the calculation gives each joined stroke a direction of its own.
- **Rules settled with the measured masses in view.** No measured atom is a numeric input, but these choices were made by comparing readings with the measurements; the comments where they live say so:
  - the foundation half of `relations_held`, which stops the relations at 12 per part (the span-only count drifted to −0.24 % at Zn);
  - a cut-off place releasing nothing of its own, and the arch read past its middle only (10 Dec, with Ga to Pb in view; see "Past zinc");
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

## Past zinc: the arch over the kinds (10 Dec)

The rules above were worked out on H-2 to Zn-70. `python -m framework.beyond_zinc` runs the same code on the 190 lasting forms from Ga to Pb.

**The first run failed.** On the code as it stood, every one of the 190 came out too light, the miss growing steadily to −0.17 % at Pb-208. Measured, the light per unit peaks near Fe and Ni and comes down (8.79 MeV at Fe-56, 7.87 MeV at Pb-208). Calculated, it kept rising. Two things were behind it:

- A place cut off (more than 9.899 behind the front) was given a release of its own, its held end, E/2. That is something special for one kind of place, and it grows without end: 5 such places at Zn, 31 at Pb.
- Nothing in the mass followed the arch over the kinds, which the record has had since 8 Dec: kinds are places squared, the ladder's last place is 1/k, and light follows a true sine over it.

**The fix.** A cut-off place releases nothing of its own. What the joins let go is read on the arch (`constants.arch`): all of it up to the arch's middle (place 1/(2k), kind 29.7), and sin(π √x k) of it past the middle, x the kind. The rising side is not taken from the sine; up to the middle the count of joins is what rises. Nothing but k goes in, and there is no step anywhere.

| Kinds | Forms | Typical miss | Within 0.01 % | Within 0.02 % | Furthest |
|---|---|---|---|---|---|
| 1 to 30 | 73 | 0.018 % | 57 | 68 | B-10 −0.096 % |
| 31 to 40 | 33 | 0.004 % | 32 | 33 | Y-89 +0.012 % |
| 41 to 50 | 42 | 0.004 % | 41 | 42 | Sn-124 −0.011 % |
| 51 to 60 | 39 | 0.007 % | 35 | 39 | Nd-150 −0.016 % |
| 61 to 70 | 36 | 0.010 % | 19 | 36 | Gd-160 −0.014 % |
| 71 to 82 | 40 | 0.008 % | 30 | 40 | W-186 −0.013 % |

![The same rule on every lasting atom to x = 82](images/to-lead.png)

- Calculated light per unit now comes down with the measured one: 8.70 MeV at Fe-56 (measured 8.79), 8.56 at Sn-120 (8.50), 7.93 at Pb-208 (7.87).
- **Standing.** The arch's shape, its last place and the squaring are the record's, from 8 Dec, and were not moved. Two things were chosen on 10 Dec with the 190 forms in view: that a cut-off place releases nothing, and that the sine is read past the middle only. Read from the turn (kind 19.8) the result is the same past zinc and within 0.001 % of it below; read everywhere it spoils the atoms below Ca. So the 190 are no longer forms that shaped no rule.
- **What it costs below zinc.** Without the cut-off ends, six atoms from V-51 to Cu-65 move from just inside 0.01 % to just outside (+0.010 to +0.015 %), and Zn-67 and Zn-70 move in. `derived_weight` prints the old count beside the new one.
- **What is left past zinc.** The calculated masses run a little light from kind 51 on (mean −0.006 to −0.009 %), and nothing in the mass tells isotopes of one kind apart beyond their joins. For scale, the textbook five-parameter formula gives 0.002 % on these 190 and 0.010 % on C-12 to Zn-70.

## Leads (not in the reported result)

- **Light by depth.** Counted from the top of the earliest pylon that is still active to the front (`pylons.depth_from_earliest_active_pylon`), the depth goes on past calcium (Fe 12, Ni 13, Zn 14) and the measured light per unit rises, peaks at depth 12 to 13 and comes down: an arch. `python -m framework.light_tests` prints it (T4). The mass now follows the arch over the kinds (places, √kind); whether the place should be read from this depth of the act is open. The guard `earliest_active` still asserts the other reading of that depth.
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
python -m framework.beyond_zinc      # the same rule from Ga to Pb, beside the first run
python -m framework.last_amounts     # the lean and the twist against the muon, the proton and the tau
python -m framework.chart            # redraws the two charts in images/ (SVG)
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
| `framework/beyond_zinc.py` | the mass rule on Ga to Pb, with the arch and as first run |
| `framework/last_amounts.py` | the last small amounts on the lean and the twist, set beside the measured ratios |
| `framework/chart.py` | draws `images/all-atoms.svg` and `images/to-lead.svg` from the code |
| `PHYSICS.md` | the framework's terms in standard physics terms |
| `docs/` | start page, animation and step-by-step page (open `docs/index.html` in a browser) |
| `framework/derived_weight.py` | the full table |
