"""The mass rule on every lasting form to lead. Run: `python -m framework.beyond_zinc`.

The rules were worked out on the lasting forms from H-2 to Zn-70 (kinds 1 to 30), several of them with the measured
masses in view (README). This runs the same code on every lasting form from Ga to Pb (kinds 31 to 82).

10 Dec, first run, on the code as it stood: all 190 came out too light, the miss growing with the kind (-0.17 % at
Pb-208). Two things were behind it. A place cut off was given a release of its own, which grows without end past
zinc. And nothing in the mass followed the arch over the kinds, which the record has had since 8 Dec.
10 Dec, fixed: a cut-off place releases nothing of its own, and the joins' release is read on the arch past its middle
(`constants.arch`). All 190 are within 0.02 %. The first run's count is printed beside it.
The 190 were in view when this was fixed, so they are no longer forms that shaped no rule.
"""
from math import sqrt

M_NEUTRON = 1838.68366173          # neutron mass in electron masses (CODATA 2022), for the binding per unit only
ME_MEV = 0.51099895069


def run(xmax=82, **reading):
    from .settled import guards
    from .configurations import configuration_of
    from .weigh import Weigher
    from .measure import mass_in_electrons, lasting_forms
    if not all(ok for _, ok, _ in guards()):
        raise SystemExit('STOP: a settled line is broken')
    w = Weigher()
    m_h = mass_in_electrons('H', 1)
    rows = []
    for name, x, W in lasting_forms(xmax):
        s = configuration_of(x, W)
        if s is None:
            continue
        meas = mass_in_electrons(name.split('-')[0], W)
        pred, _ = w.mass_released(s, **reading)
        unbound = x * m_h + (W - x) * M_NEUTRON
        rows.append((name, x, W, pred / meas - 1, (unbound - meas) * ME_MEV / W, (unbound - pred) * ME_MEV / W))
    return rows


def main():
    print('settled guards: all hold')
    for title, reading in (('reported: the arch on the joins, cut-off places release nothing', {}),
                           ('first run of 10 Dec: cut-off ends, no arch', dict(arch=False, cut_off_ends=True))):
        rows = run(**reading)
        print()
        print(title)
        print(f'{"kinds":14} {"forms":>5} {"typical":>9} {"mean":>9} {"within 0.01 %":>14} {"within 0.02 %":>14}   furthest')
        for label, lo, hi in (('1-30', 1, 30), ('31-82', 31, 82), ('  31-40', 31, 40), ('  41-50', 41, 50),
                              ('  51-60', 51, 60), ('  61-70', 61, 70), ('  71-82', 71, 82), ('1-82', 1, 82), ('6-82', 6, 82)):
            sel = [r for r in rows if lo <= r[1] <= hi]
            o = [r[3] for r in sel]
            far = max(sel, key=lambda r: abs(r[3]))
            print(f'{label:14} {len(sel):5d} {100 * sqrt(sum(v * v for v in o) / len(o)):8.4f}% {100 * sum(o) / len(o):+8.4f}% '
                  f'{sum(abs(v) <= 1e-4 for v in o):14d} {sum(abs(v) <= 2e-4 for v in o):14d}   {far[0]} {100 * far[3]:+.3f} %')
        print('light per unit (binding energy per nucleon, MeV): measured, calculated')
        for name in ('Fe-56', 'Zn-64', 'Zr-90', 'Sn-120', 'Nd-142', 'Yb-174', 'Pb-208'):
            r = next(r for r in rows if r[0] == name)
            print(f'  {name:7} {r[4]:.3f}  {r[5]:.3f}')


if __name__ == '__main__':
    main()
