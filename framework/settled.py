"""Every settled line of the framework, as a guard. Run before any computation: `py -m framework.settled`.
If a guard fails, nothing is computed until it is fixed. Add a guard for every new settled line.
"""
import inspect


def _src(mod):
    return inspect.getsource(mod)


def guards():
    from . import pylons, movement, weigh, measure
    from .model import END
    out = []

    def g(name, f):
        try:
            ok = f()
            out.append((name, bool(ok), ''))
        except Exception as e:
            out.append((name, False, f'{type(e).__name__}: {e}'))

    # one kind of break
    g('no special breaks', pylons.check_uniform)
    g('relations: last three from span strength', pylons.check_relations)
    # no history; an orphan has whatever depth it is
    g('no history; orphans at their own depth', pylons.check_no_history)

    # one rule for every relation: span AND foundation strength, 1/(s + 1)
    def foundation():
        s = pylons.Structure()
        for _ in range(9):
            s.step()                                  # ten places, one part
        assert s.relations_held(foundation=False) == 24
        assert s.relations_held() == 12, 'relations must stop where the foundation is too weak (steps 0 to 3 only)'
        src = _src(weigh.Weigher.releases)
        assert 'p in front' in src, 'the sides of a cut join only where it has a foundation (front part)'
        return True
    g('relations: span and foundation strength', foundation)

    # 9.899 is per node, never a cap on a structure's depth
    def per_node():
        src = _src(pylons.parts)
        assert 'min(depth, END)' not in src and 'min(best, END)' not in _src(pylons.actualisation_depth)
        s = pylons.Structure()
        for _ in range(9):
            s.step()                                  # ten places
        d = pylons.parts(s)[0][0]
        assert d == 10.0, f'a ten-place structure read at {d}: 9.899 used as a structure-wide cap'
        return True
    g('9.899 is per node, not a cap', per_node)

    # actualisation depth: from the top of the current earliest active pylon
    def earliest_active():
        s = pylons.Structure()
        for _ in range(13):
            s.step()                                  # 14 places: the top 4 are past 9.899 from the front
        d = pylons.actualisation_depth(s)
        assert d == 10.0, f'14 places: the earliest active pylon is 9 steps behind the front, depth 10; got {d}'
        s2 = pylons.Structure(); [s2.step() for _ in range(4)]
        assert pylons.actualisation_depth(s2) == 5.0
        return True
    g('actualisation depth: from the current earliest active pylon', earliest_active)

    # the movement and its exact conversion
    g('movement: shares are squares of amplitudes; proton/electron 1836.152673', movement.check_movement)
    g('weigher: weight read from the movement', weigh.check_weigher)

    # light is purely the actualisation depth, read in the funnel of the deepest break
    def light_by_depth():
        src = _src(weigh.Weigher.light)
        assert 'actualisation depth' in src and 'funnel depth' in src
        return True
    g('light is a function of the actualisation depth alone', light_by_depth)

    # every light reading goes through the movement's curve
    def light_through_movement():
        from . import light_tests
        src = _src(light_tests.light_curve)
        assert 'actualisation_depth(structure)' in src, 'the light curve must read the actualisation depth'
        body = src.split('"""', 2)[2]
        for bad in ('shares(', 'amplitudes(', 'TWIST', 'relations_held'):
            assert bad not in body, f'the light curve reads something besides the actualisation depth: {bad}'
        return True
    g('light: the sine curve read at the actualisation depth, nothing else', light_through_movement)

    # weight is node count through depth, the nodes with their lean and turn
    def weight_through_depth():
        src = _src(weigh.Weigher.weight_of_nodes)
        assert 'actualisation_depth(structure)' in src, 'weight must use the actualisation depth'
        assert 'W / x' not in src, 'weight must not use W / x as its depth'
        assert 'structure.turns' in src, 'weight must include the held turns (the extras) already in the classes'
        from .pylons import build_atom
        st = build_atom(26, 4, 'b')                     # x 26, four held turns
        got = weigh.Weigher().weight_of_nodes(st, lambda n, d: (0.0, 0.0, 0.0), 'per')
        want = sum(len(n) ** 2 / d for d, n in pylons.parts(st)) + st.turns
        assert abs(got - want) < 1e-9, 'weight must read every part (orphans) at its own depth, plus the held turns'
        try:
            weigh.Weigher().weight_of_nodes(__import__('framework.pylons', fromlist=['build']).build(6)); return False
        except weigh.NotDerived:
            return True
    g('weight: actualised nodes through the actualisation depth, with lean and turn', weight_through_depth)

    # one weigher uses every derived piece
    def every_piece_used():
        src = _src(weigh.shortfall)
        for piece in ('holds(', 'relations_held(', 'nine_step_lost(', 'join_light_per_act_ref(', 's_he4'):
            assert piece in src, f'a derived piece is not used by the shortfall: {piece}'
        assert 'lack_against_breaks' in src, 'the instantiation (electron share) must be named'
        return True
    g('the shortfall uses every derived piece', every_piece_used)

    # the derived weight runs through the classes only
    def derived_through_classes():
        from . import derived_weight
        body = _src(derived_weight.run)
        for need in ('configuration_of(', 'w.mass_released(', 'mass_in_electrons(', 'lasting_forms('):
            assert need in body, f'derived weight bypasses a class: {need}'
        for bad in ('lambda', 'cos(', 'ME_U', 'csv'):
            assert bad not in body, f'derived weight computes something inline: {bad}'
        src_w = _src(weigh.Weigher.lean_turn_of_node)
        assert 'radius()' in src_w and 'TWIST' in src_w, 'each node leans and turns as the break alone'
        return True
    g('the derived weight goes through the classes only', derived_through_classes)

    # the releases take their relations from the classes
    def releases_use_relations():
        src = _src(weigh.Weigher.releases)
        assert 'relations_held()' in src, 'the releases must take every relation that holds from the classes'
        return True
    g('the releases use every relation that holds', releases_use_relations)

    # the twist of a relation splits by depth, as a join's does (structure.Configuration.join)
    def split_by_depth():
        one = pylons.build(2)                          # He-4: two nodes, one cut, no relation
        assert one.relations_leaving() == 0
        s = pylons.Structure()
        for _ in range(9):
            s.step()                                  # ten places: three relations on each of the foundation steps 0 to 3
        assert abs(s.relations_leaving() - 3 * (1 / 2 + 2 / 3 + 3 / 4 + 4 / 5)) < 1e-12
        src = _src(weigh.Weigher.releases)
        assert 'relations_leaving()' in src, 'the releases must split a relation\'s twist by depth'
        w = weigh.Weigher()
        assert w.releases(one) == w.releases(one, split='flat'), 'equal depths: half leaves either way'
        return True
    g('relations: the twist splits by depth', split_by_depth)

    # the layer is the rate of one more joined: at four strokes for a structure, at one stroke for one stroke alone
    def layer_by_strokes():
        from . import constants as K_
        assert abs(K_.rate_joined(4) - float(K_.EPS)) < 1e-18, 'the proton\'s rate is one more joined at four strokes'
        w = weigh.Weigher()
        one = pylons.Structure(first_stroke_only=True)
        assert abs(w.releases(one) - K_.rate_joined(1)) < 1e-18, 'one stroke alone takes the rate at one stroke'
        pair = pylons.build(2)                         # He-4: the layer in full, and its one join
        assert abs(w.releases(pair) - (float(K_.EPS2) + 1.5 * float(K_.E))) < 1e-15
        return True
    g('layer: the rate of one more joined, by strokes', layer_by_strokes)

    # 0.2411481 is computed from its definition, not recorded (10 Dec); the same definition gives one stroke and k
    def not_cohering_by_chance_is_computed():
        from . import constants as K_
        from math import sqrt as _sqrt
        assert abs(float(K_.S_CHANCE) - 0.2411481) < 5e-9, float(K_.S_CHANCE)
        assert abs(K_.not_cohering_by_chance(steps=8000) - K_.not_cohering_by_chance()) < 1e-12, 'the rule has converged'
        share = lambda R, n: (1 - R / _sqrt(2 * n + R * R)) / 2          # the definition, for a sum of length R
        assert abs(share(1, 1) - float(K_.s_open(1))) < 1e-15 and abs(share(4, 4) - float(K_.K)) < 1e-15
        assert 'Blueprint(0.2411481)' not in _src(K_), 'the number is computed, not written in'
        return True
    g('not cohering by chance: computed from its definition', not_cohering_by_chance_is_computed)

    # the twist is computed, with nothing measured put in (10 Dec): half of g off, twist back to the configuration
    # through the two ends as a product, each end with the rest, (2/3)(2/3) k; the amount through its own level twice
    def twist_is_computed():
        from . import constants as K_
        g_ = float(K_.E) * K_.PULL
        want = 2 / 9 - (1 / 2 - (2 / 3) ** 2 * float(K_.K)) * g_ / (1 + g_) ** 2
        assert movement.TWIST == movement.twist() and abs(movement.TWIST - want) < 1e-18
        assert abs(movement.TWIST - movement.TWIST_RECORDED) < 0.000143 * g_, 'inside what the measured muon allows'
        src = _src(movement)
        assert 'TWIST = twist()' in src and 'TWIST = 0.' not in src.replace('TWIST_RECORDED = 0.', ''), 'the twist is not written in'
        return True
    g('the twist: computed, nothing measured put in', twist_is_computed)

    # the arch over the kinds is in the mass (10 Dec): the joins' release is read on it past its middle, with no step;
    # a place cut off releases nothing of its own
    def arch_in_the_mass():
        from . import constants as K_
        from math import sin as _sin, pi as _pi, sqrt as _sqrt
        from .configurations import configuration_of
        k_ = float(K_.K)
        assert K_.arch(2) == 1.0 and K_.arch(29) == 1.0 and abs(K_.arch(float(K_.ARCH_MIDDLE)) - 1.0) < 1e-12
        assert abs(K_.arch(30) - _sin(_pi * _sqrt(30) * k_)) < 1e-15 and 1 - K_.arch(30) < 1e-4, 'no step at the middle'
        assert abs(_sin(_pi * _sqrt(float(K_.LAST_KIND)) * k_)) < 1e-12, 'nothing at the last kind'
        w = weigh.Weigher()
        for x, W in ((20, 40), (50, 120), (82, 208)):
            s = configuration_of(x, W)
            joins = w.releases(s, arch=False) - float(K_.EPS2)
            assert abs(w.releases(s) - (float(K_.EPS2) + joins * K_.arch(x))) < 1e-15, (x, W)
            assert w.releases(s, arch=False) == w.releases(s, arch=False, cut_off_ends=False)
        s = configuration_of(82, 208)
        assert w.releases(s, arch=False, cut_off_ends=True) > w.releases(s, arch=False), 'the old count gave cut-off places a release'
        return True
    g('the arch over the kinds: on the joins past its middle; cut-off places release nothing', arch_in_the_mass)

    # the closing and the lone stroke on one whole cut are in the reported reading (10 Dec); each rests on two atoms
    def closing_and_lone_stroke():
        from . import constants as K_
        from .configurations import configuration_of
        w = weigh.Weigher()
        for x, W, closes_, lone in ((6, 12, True, False), (8, 16, True, False), (3, 6, False, True), (3, 7, False, True),
                                    (6, 13, False, False), (10, 20, False, False), (2, 4, False, False)):
            s = configuration_of(x, W)
            assert pylons.closes(s) == closes_ and pylons.lone_stroke_on_one_cut(s) == lone, (x, W)
            change = (float(K_.EPS) / W if closes_ else 0.0) - (2 * (float(K_.EPS2) - K_.rate_joined(1)) / W if lone else 0.0)
            assert abs(w.releases(s) - w.releases(s, leads=False) - change) < 1e-15, (x, W)
        return True
    g('closing and lone stroke: in the reported reading', closing_and_lone_stroke)

    # hydrogen: not an atom, a unit (the break described alone); the act yardstick has no hydrogen in it
    g('measure: act yardstick without hydrogen', measure.check_no_hydrogen)
    return out


def main():
    res = guards()
    for name, ok, msg in res:
        print(f'{"ok  " if ok else "FAIL"} {name} {msg}')
    print('ALL SETTLED LINES HOLD' if all(ok for _, ok, _ in res) else 'STOP: a settled line is broken')


if __name__ == '__main__':
    main()
