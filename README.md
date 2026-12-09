# Differentiation: atoms from one kind of break

A framework that builds every lasting atom from a single kind of break, and computes its mass from the same movement that gives the proton-to-electron mass ratio. All the rules are written once, in the classes under `framework/`, and guards check them before any computation runs.

## Results

| What | Result | Status |
|---|---|---|
| Fine-structure constant | 1/α = 4π/c = 137.035999198 | exact |
| Proton ÷ electron | 1836.152674 | exact; the twist is 2/9, and the lean's last hair (+1.07 × 10⁻⁷ on lean²) is not yet derived |
| Lasting forms, x = 1 to 20 | 44 of 44 | one extra form (Ca-45) |
| Weight numbers, x up to 30 | 73 of 73 | one configuration each |
| He-4 mass | 0.0000 % off | exact |
| He-4 to Zn-70 masses | all within ±0.02 %; 41 of 73 within 0.01 % | no drift |
| H-2, Li, Be, B | −0.63 %, −0.19 %, −0.05 to −0.09 % | open: the layer's share before a structure is a whole volume |

![Every lasting atom](images/all-atoms-2026-12-09.png)

![Map of the exact results](images/exact-mappings-2026-12-09.png)

## Running it

```
pip install -r requirements.txt
python -m framework.settled          # every settled rule, as a guard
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
| `framework/derived_weight.py` | the full table |
