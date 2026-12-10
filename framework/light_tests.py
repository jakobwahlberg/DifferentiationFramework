"""Light by actualisation depth, tested through the classes only. Run: `py -m framework.light_tests`.

Rules used (each a settled line, guarded in `settled.py`, run first):
  - atoms are built by `pylons` (one kind of break; no history); parts and orphans by `pylons.parts`, each at its own
    depth; 9.899 per node, no cap;
  - the actualisation depth is the front part's depth (`pylons.actualisation_depth`);
  - light is measured by `measure.light_E` (light per node, against the act).
Tests (fixed before running; nothing fitted):
  T1  same actualisation depth -> same light per node; deeper -> more light.
  T2  past calcium: each configuration's light per node predicted from the parts' depths, with the light at each depth
      taken from the atom that sits at that depth below calcium. Where a depth has no such atom, it is reported, not
      filled.
"""
from .pylons import build, build_atom, parts, actualisation_depth
from .measure import light_E

LIGHT = [('H', 2, 1), ('He', 4, 2), ('C', 12, 6), ('O', 16, 8), ('Ne', 20, 10), ('Mg', 24, 12), ('Si', 28, 14),
         ('S', 32, 16), ('Ca', 40, 20)]
PAST = [('Ti', 46, 22), ('Ti', 48, 22), ('Ti', 50, 22), ('Fe', 54, 26), ('Fe', 56, 26), ('Fe', 58, 26),
        ('Ni', 58, 28), ('Ni', 62, 28), ('Zn', 64, 30), ('Zn', 68, 30)]


def structure_of(x, W, where):
    e = W - 2 * x
    return build(x) if e == 0 else build_atom(x, e, where)


def t1():
    rows = []
    for s, W, x in LIGHT:
        st = structure_of(x, W, 'b')
        assert len(st.neutrons) == x
        rows.append((s, W, actualisation_depth(st), light_E(s, W)))
    groups = {}
    for s, W, d, L in rows:
        groups.setdefault(d, []).append((f'{s}-{W}', L))
    same = all(max(L for _, L in v) - min(L for _, L in v) < 1e-9 for v in groups.values())
    order = sorted(groups)
    deeper = all(max(L for _, L in groups[a]) < min(L for _, L in groups[b]) for a, b in zip(order, order[1:]))
    return rows, same, deeper


def t2():
    ref = {}
    for s, W, x in LIGHT:
        ref[actualisation_depth(structure_of(x, W, 'b'))] = light_E(s, W)
    out = []
    for s, W, x in PAST:
        for where in 'ab':
            st = structure_of(x, W, where)
            assert len(st.neutrons) == x
            ps = parts(st)
            missing = [d for d, _ in ps if d not in ref]
            m = light_E(s, W)
            if missing:
                out.append((f'{s}-{W}', where, ps, None, m, missing))
                continue
            pred = sum(ref[d] * len(n) for d, n in ps) / sum(len(n) for _, n in ps)
            out.append((f'{s}-{W}', where, ps, pred, m, []))
    return out


def t4(xmax=30):
    """T4 (10 Dec): the measured light per node of every lasting form, by the depth from the top of the earliest
    active pylon to the front (`pylons.depth_from_earliest_active_pylon`). Nothing predicted: it shows whether the
    light follows that depth, and the shape it takes. Returns {depth: [(name, light in E)]}."""
    from .pylons import depth_from_earliest_active_pylon
    from .configurations import configuration_of
    from .measure import lasting_forms
    out = {}
    for name, x, W in lasting_forms(xmax):
        d = depth_from_earliest_active_pylon(configuration_of(x, W))
        out.setdefault(d, []).append((name, light_E(name.split('-')[0], W)))
    return out


def main():
    from .settled import guards
    g = guards()
    if not all(ok for _, ok, _ in g):
        print('STOP: a settled line is broken'); return
    print('settled guards: all hold')
    rows, same, deeper = t1()
    print('T1 light per node by actualisation depth:')
    for s, W, d, L in rows:
        print(f'   {s}-{W:<3} depth {d:5.2f}  light {L:7.2f} E')
    print(f'   same depth -> same light: {same}; deeper -> more light: {deeper}')
    print('T2 past calcium, predicted from the parts\' depths:')
    for name, where, ps, pred, m, missing in t2():
        p = ', '.join(f'{d:.1f}x{len(n)}' for d, n in ps)
        if pred is None:
            print(f'   {name:6} ({where}) parts {p:22} depth(s) {missing} have no atom below calcium: not filled; measured {m:.2f}')
        else:
            print(f'   {name:6} ({where}) parts {p:22} predicted {pred:7.2f}  measured {m:7.2f}  off {100 * (pred / m - 1):+.2f} %')
    print('T4 measured light per node by the depth from the earliest active pylon to the front:')
    for d, forms in sorted(t4().items()):
        v = [L for _, L in forms]
        print(f'   depth {d:4.1f}  mean {sum(v) / len(v):7.2f} E  from {min(v):7.2f} to {max(v):7.2f}   {", ".join(n for n, _ in forms)}')


if __name__ == '__main__':
    main()


def light_curve_withdrawn(f, reading):
    """Light at actualisation depth f, read through the movement's curve (`movement`): the square of the amplitude
    1 + r cos(t + phase), the lean and twist as in the proton. How depth enters the phase (not stated; each computed):
      'third':  phase = 120 deg x f        (each depth turns a third, the three-way split)
      'stroke': phase = 120 deg x 2f       (each stroke turns a third; two strokes a depth)
      'twist':  phase = twist x (f - 1)    (each depth adds the twist only)"""
    from math import radians
    from .movement import radius, TWIST
    from math import cos
    from .rules import use
    use('MOVEMENT')
    r = radius()
    ph = {'third': radians(120) * f, 'stroke': radians(120) * 2 * f, 'twist': TWIST * (f - 1)}[reading]
    a = 1 + r * cos(TWIST + ph)
    return a * a


def t3():
    """T3: light at each depth through the movement's curve, relative to He-4 (depth 1), against the measurement."""
    rows, _, _ = t1()
    Lhe = [L for s, W, d, L in rows if s == 'He'][0]
    out = {}
    for reading in ('third', 'stroke', 'twist'):
        c1 = light_curve_withdrawn(1.0, reading)
        out[reading] = [(f'{s}-{W}', d, light_curve_withdrawn(d, reading) / c1, L / Lhe) for s, W, d, L in rows]
    return out


def light_curve_plain(f, reading):
    """(b) the plain curve, not squared: |1 + r cos(t + phase)|, same three phase readings as light_curve."""
    from math import radians, cos
    from .movement import radius, TWIST
    from .rules import use
    use('MOVEMENT')
    r = radius()
    ph = {'third': radians(120) * f, 'stroke': radians(120) * 2 * f, 'twist': TWIST * (f - 1)}[reading]
    return abs(1 + r * cos(TWIST + ph))


def t3b():
    rows, _, _ = t1()
    Lhe = [L for s, W, d, L in rows if s == 'He'][0]
    return {rd: [(f'{s}-{W}', d, light_curve_plain(d, rd) / light_curve_plain(1.0, rd), L / Lhe) for s, W, d, L in rows]
            for rd in ('third', 'stroke', 'twist')}



def light_curve(structure, curve=None):
    """THE LIGHT OF AN ACT: the sine curve read at the actualisation depth, and nothing else.
    Light is purely the depth of the actualisation. The curve's argument is `pylons.actualisation_depth(structure)`: no part of the movement
    stepped with depth, no shares, no counts. The form of the curve in the depth is not derived: pass it as `curve`
    (a function of the depth); without it this raises NotDerived."""
    from .pylons import actualisation_depth
    from .weigh import NotDerived
    from .rules import use
    use('MOVEMENT'); use('WHOLE_ACTUALISES')
    f = actualisation_depth(structure)
    if curve is None:
        raise NotDerived('the sine curve in the actualisation depth is not derived')
    return curve(f)
