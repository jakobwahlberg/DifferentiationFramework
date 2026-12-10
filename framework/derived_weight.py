"""The weight of every lasting atom from what is derived, and nothing else. Run: `py -m framework.derived_weight`.

What goes in:
  1. The forms: the configuration the classes build for each lasting form (`configurations`): one kind of break, no
     history, orphans at their own depth, held turns = the extras.
  2. The weight: actualised nodes through the actualisation depth, every part at its own depth, plus the held turns
     (`Weigher.weight_of_nodes`, 'per'), each node through the movement's exact conversion.
  3. Each node's lean and turn: the same as the break alone (derived 9 Dec: every node is a break, one rule for all,
     and the constant is the same at every depth). So each node's squared amplitude equals the break alone's.
  4. Units: the proton from the movement (m_p / m_e = 1836.152673, `Weigher`); one instantiation per act, so x electron
     shares.
Prediction: m_atom = (weight of nodes / break alone's squared amplitude) x m_p + x m_e, in electron units.
Measured: `measure.mass`, converted with the electron's mass in u (CODATA). No measured atom is used as an input.
The difference is what the derived pieces do not give. It is reported as it is: nothing is added to close it.
"""


OLD = dict(arch=False, cut_off_ends=True)       # the count before the arch: every cut-off place releases its held end
READINGS = [('reported (10 Dec)', dict()),
            ('cut-off ends, no arch', dict(OLD)),
            ('the same, no closing or lone stroke', dict(OLD, leads=False)),
            ('the same, flat half', dict(OLD, leads=False, split='flat')),
            ('the same, flat half + turns', dict(OLD, leads=False, split='flat', turns_too=True)),
            ('the same, flat half, no layer', dict(OLD, leads=False, split='flat', layer=False))]


def run(xmax=30):
    from .settled import guards
    from .configurations import configuration_of
    from .weigh import Weigher
    from .measure import mass_in_electrons, lasting_forms
    if not all(ok for _, ok, _ in guards()):
        raise SystemExit('STOP: a settled line is broken')
    w = Weigher()
    rows = []
    for name, x, W in lasting_forms(xmax):
        s = configuration_of(x, W)
        meas = mass_in_electrons(name.split('-')[0], W)
        offs = []
        for _, kw in READINGS:
            pred, _ = w.mass_released(s, **kw)
            offs.append(pred / meas - 1)
        rows.append((name, x, W, meas, offs))
    return rows


def main():
    rows = run()
    print('settled guards: all hold')
    print('atom      ' + ' | '.join(f'{r[0]:>28}' for r in READINGS))
    for name, x, W, meas, offs in rows:
        print(f'{name:9} ' + ' | '.join(f'{100 * o:+27.4f}%' for o in offs))
    for i, (label, _) in enumerate(READINGS):
        o = [abs(r[4][i]) for r in rows]
        print(f'{label:30} largest {100 * max(o):.3f} %   typical {100 * (sum(v * v for v in o) / len(o)) ** .5:.3f} %   within 0.01 %: {sum(v <= 1e-4 for v in o)}   within 0.02 %: {sum(v <= 2e-4 for v in o)} of {len(o)}')
    print('reported reading (split by depth, layer, closing, lone stroke on one cut, the arch), past 0.02 %: ' + ', '.join(f'{r[0]} {100 * r[4][0]:+.3f} %' for r in rows if abs(r[4][0]) > 2e-4))


if __name__ == '__main__':
    main()
