"""One kind of break.

Supersedes the weight rule of model.Structure.actualise, which added a joined break's power to the weight of the
protons below it while a break's own places added nothing: special treatment of joiners.

    Pylon       every break: its own steps, strength one share of s + 1 at step s, 9.899 per node, remaining power
                1/(D + 2) at own depth D. The first break of a structure is a Pylon like any other (own depth 0).
    Structure   pylons joined. It has no host, no joiner, no primordial, no orphan field: asking for one raises.
                step / half_step: the front coheres one place / one stroke further (bridge: two strokes a depth).
                join: a pylon of own depth D coheres onto a live neutron at depth j. Its D places hang below the joint;
                the join is one relation with two ends: one turn.
                actualise: the front does not cohere; the whole acts at once. Every proton weighs its act's depth, 2,
                by one rule for all; the turns held are the extras (STATEMENT-LATTICE.md, pairing).
    holds       the pairing rule (model.holds), unchanged.
Guard: check_uniform() builds the same places two ways (one pylon; two joined) and fails if any proton is weighed
by which pylon it came from.
"""
from .model import Neutron, holds, END, DIRS
from .structure import Thread, Event
from .rules import use

FORBIDDEN = ('host', 'joiner', 'primordial', 'orphan', 'is_joiner', 'kind', 'first_pylon')


class Pylon:
    _n = 0
    def __init__(self, own_depth=0):
        Pylon._n += 1
        self.id = Pylon._n
        self.D = own_depth
    def strength(self, s):
        use('PYLON_STRENGTH'); return 1 / (s + 1)
    def remaining_power(self):
        use('LEDGER'); use('OWN_DEPTH'); return 1 / (self.D + 2)
    def __getattr__(self, name):
        if name in FORBIDDEN:
            raise AttributeError(f'no special breaks: a pylon has no "{name}"')
        raise AttributeError(name)


class Structure:
    def __init__(self, thread=None, first_stroke_only=False):
        self.thread = thread or Thread()
        self.pylons = []
        self.neutrons = []
        self.turns = 0
        self.front_depth = 0
        p = self._new_pylon(0)
        self.front_depth = 1
        self._put(p, step=1, depth=1, sides=(0,) if first_stroke_only else (0, 1))

    def __getattr__(self, name):
        if name in FORBIDDEN:
            raise AttributeError(f'no special breaks: a structure has no "{name}"')
        raise AttributeError(name)

    def _new_pylon(self, D):
        p = Pylon(D); self.pylons.append(p); return p

    def _put(self, pylon, step, depth, sides=(0, 1)):
        use('TWO_PER_STEP')
        for side in sides:
            self.neutrons.append(Neutron((pylon.id, step), side, pylon, step, depth))
        self.thread.write('place', pylon=pylon.id, step=step, depth=depth, sides=len(sides))

    def _drop(self):
        """No running drops. Dropping nodes as the structure grows made the
        result depend on the order of steps and joins. Every node stays; the 9.899 window is read from the
        configuration at the act (`parts`), not along the way."""
        return

    def live(self):
        return [n for n in self.neutrons if n.live]

    def step(self, sides=(0, 1)):
        """The front coheres one place further (a direction; places have no positions)."""
        use('COHERE_OR_NOT')
        front = max(self.live(), key=lambda n: n.depth)
        self.front_depth += 1
        self._put(front.brk, front.step + 1, self.front_depth, sides)
        self._drop()
        self.thread.record(Event.COHERES, 'direction', 'exact_shares')

    def half_step(self):
        self.step(sides=(0,))

    def join(self, depth, own_depth):
        """A pylon of own depth D coheres onto a live neutron at depth j: one relation, two ends, one turn."""
        use('ANY_DEPTH'); use('JOIN_RULE'); use('JOINER_NEUTRONS')
        if not any(n.depth == depth for n in self.live()):
            raise ValueError('no live neutron at that depth')
        p = self._new_pylon(own_depth)
        anchor = next(n for n in self.live() if n.depth == depth)
        if not hasattr(self, '_joint_of'):
            self._joint_of = {}
        self._joint_of[p.id] = anchor.place
        for i in range(1, own_depth + 1):
            self._put(p, step=i, depth=depth + i)
        self.front_depth = max(self.front_depth, depth + own_depth)
        self.turns += 1
        self._drop()
        self.thread.record(Event.JOINS, 'direction', 'exact_shares')
        return p

    # ---- relations between places (STATEMENT-LATTICE.md: one rule for every relation) ----
    def places(self):
        """Each live place once: (pylon id, step) -> depth. A place is a cut; its sides are its neutrons."""
        out = {}
        for n in self.live():
            out[n.place] = n.depth
        return out

    def _parent(self):
        """The place each place cohered from: the step before in its own pylon, or, for a joined pylon's first step,
        the place it joined at. One rule for every pylon."""
        par = {}
        joint_of = getattr(self, '_joint_of', {})
        for (pid, step), depth in self.places().items():
            if step > 1:
                par[(pid, step)] = (pid, step - 1)
            elif pid in joint_of:
                par[(pid, step)] = joint_of[pid]
            else:
                par[(pid, step)] = None
        return par

    def span(self, a, b):
        """Steps between two places along the structure (through joints). No positions."""
        par = self._parent()
        def up(p):
            d, out = 0, {}
            while p is not None:
                out[p] = d; p = par.get(p); d += 1
            return out
        ua, ub = up(a), up(b)
        common = [c for c in ua if c in ub]
        return min(ua[c] + ub[c] for c in common) if common else None

    def relations_held(self, foundation=True, orphans_own_top=False):
        """ONE RULE FOR EVERY NODE AND EVERY RELATION.
        A relation bears one turn (0.2113; 0.2411 gives the same boundary). It holds only while BOTH strengths are
        above that load:
          - its span m: 1/(m + 1), so spans 1 to 3 (the last three);
          - its foundation, the earlier place, at its step s from the top of the CURRENT EARLIEST ACTIVE pylon of its
            part (step 0 at the top, read at the act, no history): 1/(s + 1), so foundations at steps 0 to 3.
        FIX (9 Dec, drift past sulphur): the span half alone gave 3n - 6 for ever, so every place past the seventh added
        three relations and the release grew without bound (Ca -0.09 %, Zn -0.24 %). With the foundation half the
        relations stop at 12 per part: the release saturates.
        An orphan part keeps what is below and loses the bearing: it is above the front part's top, so it has no foundation there and none of its relations holds.
        Both readings computed (9 Dec): orphans_own_top=True (each orphan read from its own top) drifts to -0.15 % at
        Zn; the default (no foundation) leaves no drift. Its weight is still read at its own depth (`parts`).
        foundation=False is the old span-only count (kept for comparison and for check_relations)."""
        use('PYLON_STRENGTH'); use('LONE_TURN'); use('PER_NODE_WINDOW')
        return sum(1 for _ in self._held(foundation, orphans_own_top))

    def _held(self, foundation=True, orphans_own_top=False):
        """Every relation that holds, as (span m, foundation step s); s is None when the foundation half is off.
        The rule is `relations_held`'s; this only walks it, so the count and the twist split read the same relations."""
        from .model import LONE
        ps = list(self.places())
        top_step = {}
        if foundation:
            pl = parts(self)
            front_top = min(n.depth for n in pl[0][1])
            for k, (d, nodes) in enumerate(pl):
                top = min(n.depth for n in nodes) if (orphans_own_top or k == 0) else front_top
                for n in nodes:
                    top_step[n.place] = n.depth - top
        for i in range(len(ps)):
            for j in range(i + 1, len(ps)):
                m = self.span(ps[i], ps[j])
                if m is None or not 1 / (m + 1) > LONE:
                    continue
                s = None
                if foundation:
                    s = min(top_step[ps[i]], top_step[ps[j]])
                    if s < 0 or not 1 / (s + 1) > LONE:     # above the front part's top: cut off, no foundation there
                        continue
                yield m, s

    def relations_leaving(self):
        """THE TWIST SPLIT OF EVERY RELATION THAT HOLDS, BY DEPTH (10 Dec).
        The join mechanics (`structure.Configuration.join`) split a join's twist by depth: of the whole twist, d / (d + D)
        leaves and D / (d + D) is held, d the depth of the node joined onto and D the joiner's own depth (the deeper
        counts for more). `weigh.Weigher.releases` took a flat half for every join. That is the split only when the two
        depths are equal: the two sides of a cut, two strokes of the same depth. He-4 has nothing else, so it stays.
        A relation is a new cut (own depth 1) resting on an earlier place, its foundation, at depth d = s + 1 from the
        top of the current earliest active pylon: the same step its foundation strength 1 / (s + 1) is read at. So
        d / (d + 1) of its twist leaves: 1/2, 2/3, 3/4, 4/5 at foundation steps 0 to 3.
        Returns the leaving shares summed over the relations that hold, in twists (one twist is E).
        READING, NOT IN THE RECORD AS A LINE: that a relation's joiner is one cut of own depth 1. The split itself is
        the join's."""
        use('TWIST_SPLIT'); use('JOIN_RULE'); use('OWN_DEPTH')
        return sum((s + 1) / (s + 2) for _, s in self._held())

    def actualise(self):
        """The whole acts at once. One rule for every proton: it weighs its act's depth, 2. Turns held are extras."""
        use('WHOLE_ACTUALISES'); use('WEIGHT_ACT_DEPTH'); use('X_IS_COUNT')
        weights = [2 for _ in self.live()]
        x = len(weights)
        e = self.turns
        self.thread.record(Event.ACTUALISES, 'act_energy_light_gravity', 'exact_shares')
        return {'x': x, 'W': sum(weights) + e, 'e': e, 'weights': weights, 'lasts': holds(x, e)}


def build(x, joins=0, own_depth=0):
    """x protons from one pylon (half_step for odd x), then `joins` pylons of own depth D joined at depth 1."""
    s = Structure(first_stroke_only=(x == 1))
    placed = 1 if x == 1 else 2
    while placed + 2 <= x:
        s.step(); placed += 2
    if placed < x:
        s.half_step(); placed += 1
    for _ in range(joins):
        s.join(1, own_depth)
    return s


def check_uniform():
    """Fails if a proton is weighed by which pylon it came from. Same 12 protons: one pylon of 6 places, and one of 3
    places with a pylon of own depth 3 joined. Every weight must be the same; only the turn count may differ."""
    a = build(12).actualise()
    s = Structure(); s.step(); s.step()
    s.join(3, 3)
    b = s.actualise()
    assert a['x'] == b['x'] == 12, (a['x'], b['x'])
    assert set(a['weights']) == set(b['weights']) == {2}, 'a proton is weighed by its pylon: special treatment'
    assert b['e'] - a['e'] == 1, 'a join is one turn, no more'
    for name in FORBIDDEN:
        for obj in (s, s.pylons[0]):
            try:
                getattr(obj, name); raise AssertionError(f'{name} exists')
            except AttributeError:
                pass
    return True


def check_relations():
    """One pylon of n places holds 3n - 6 relations (n >= 3): the 'last three' from span strength. And the rule does
    not ask which pylon a place is in: a chain made of two joined pylons (the second joined at the first's last place)
    holds exactly what one pylon of the same length holds."""
    for n in range(3, 11):
        s = build(2 * n)
        assert len(s.places()) == n, (n, len(s.places()))
        assert s.relations_held(foundation=False) == 3 * n - 6, (n, s.relations_held(foundation=False))
    for a in range(1, 6):
        for D in range(1, 6):
            s = Structure()
            for _ in range(a - 1):
                s.step()
            s.join(a, D)                       # joined at the last place: the same chain, two pylons
            one = build(2 * (a + D))
            assert s.relations_held(foundation=False) == one.relations_held(foundation=False), (a, D)
    return True


def light_ratio(n, reading, k=None):
    """Per-act light of a one-pylon atom of n places relative to He-4: 1 + k * sum(w) / n over held relations."""
    from .model import LONE, K
    k = K if k is None else k
    s = build(2 * n)
    ps = list(s.places())
    tot = 0.0
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            m = s.span(ps[i], ps[j])
            st = 1 / (m + 1)
            if st <= LONE:
                continue
            tot += {'flat': 1.0, 'strength': st / 0.5, 'margin': (st - LONE) / (0.5 - LONE)}[reading]
    return 1 + k * tot / n


def light_ratio_turn(n, reading='A', k=None):
    """The turn read from the front (STATEMENT-LATTICE.md, 'Statement: the turn read from the front'). One pylon of
    n places; a place t steps from the front agrees with the act by a(t); a held relation gives k * norm * mean a."""
    from math import cos, radians
    from .model import LONE, K
    use('HALF_RULE'); use('TURN_720'); use('FRONT_ONLY')
    k = K if k is None else k
    s = build(2 * n)
    pl = s.places()
    front = max(pl.values())
    def a(p):
        t = front - pl[p]
        return cos(radians(60 * t)) ** 2 if reading == 'A' else cos(radians(120 * t)) ** 2
    norm = 3 if reading == 'A' else 2
    ps = list(pl)
    tot = 0.0
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            m = s.span(ps[i], ps[j])
            if 1 / (m + 1) > LONE:
                tot += norm * (a(ps[i]) + a(ps[j])) / 2
    return 1 + k * tot / n


def light_ratio_combo(n, turn=True, power=True, k=None):
    """Turn from the front (full turn, 360 deg) and/or power left behind the front, per end; flat if neither."""
    from math import cos, radians
    from .model import LONE, K
    use('PER_NODE_WINDOW')
    k = K if k is None else k
    s = build(2 * n); pl = s.places(); front = max(pl.values())
    def f(p):
        t = front - pl[p]
        v = 1.0
        if turn: v *= 2 * cos(radians(120 * t)) ** 2
        if power: v *= (END - t) / END
        return v
    ps = list(pl); tot = 0.0
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            if 1 / (s.span(ps[i], ps[j]) + 1) > LONE:
                tot += (f(ps[i]) + f(ps[j])) / 2
    return 1 + k * tot / n


def light_ratio_f(n, f, k=None):
    """Light per act with a per-place factor f(t), t = steps from the front; held relations by span strength."""
    from .model import LONE, K
    k = K if k is None else k
    s = build(2 * n); pl = s.places(); front = max(pl.values())
    ps = list(pl); tot = 0.0
    for i in range(len(ps)):
        for j in range(i + 1, len(ps)):
            if 1 / (s.span(ps[i], ps[j]) + 1) > LONE:
                tot += (f(front - pl[ps[i]]) + f(front - pl[ps[j]])) / 2
    return 1 + k * tot / n


def build_atom(x, e, where):
    """An atom of x protons and e held turns, past calcium (STATEMENT-LATTICE.md, 'the blind test past calcium').
    One pylon of up to 10 places (9.899 per node); the rest of the places from e joined pylons, as evenly as the
    count allows, joined (a) at the deepest place, (b) at the first place, (c) one per depth from the top.
    Returns None if it cannot be built."""
    n_places = x / 2
    host = min(int(n_places), 10)
    rest = int(n_places) - host
    if rest > 0 and e == 0:
        return None
    s = Structure()
    for _ in range(host - 1):
        s.step()
    sizes = [rest // e + (1 if i < rest % e else 0) for i in range(e)] if e else []
    for i, D in enumerate(sizes):
        depths = sorted({nn.depth for nn in s.live()})
        if where == 'a':
            j = max(depths)
        elif where == 'b':
            j = min(depths)
        else:
            j = depths[i % len(depths)]
        s.join(j, D)
    if x % 2 == 1:
        s.half_step()
    return s


def light_ratio_atom(s, k=None):
    from math import cos, radians
    from .model import LONE, K
    k = K if k is None else k
    pl = s.places(); front = max(pl.values()); ps = list(pl); n = len(ps)
    f = lambda t: 2 * cos(radians(120 * t)) ** 2
    tot = 0.0
    for i in range(n):
        for j in range(i + 1, n):
            m = s.span(ps[i], ps[j])
            if m is not None and 1 / (m + 1) > LONE:
                tot += (f(front - pl[ps[i]]) + f(front - pl[ps[j]])) / 2
    return 1 + k * tot / n


def join_light_per_act(s, E_units=True):
    """Each place is a cut whose two sides are joined (P4; item 68). A join is an act and creates E; its twist has two
    ends of E/2, one counted (the record's helium reading, R0403/R0308): E + E/2 per place. Counted only for a place
    whose own step strength holds the load (1/(s + 1) > 0.2113, steps 0 to 3 from the top): a place past that does
    not bear (the nine-step weakness). A place alone (one place, nothing related to it) carries none: its twist's two
    ends relax each other ('two trapped turns relax away', 37c). Returns E per act."""
    from .model import LONE
    use('ONE_JOIN_ONE_ACT'); use('TWIST_SPLIT'); use('PYLON_STRENGTH')
    pl = s.places(); top = min(pl.values()); n = len(pl)
    if n < 2:
        return 0.0
    carrying = sum(1 for d in pl.values() if 1 / ((d - top) + 1) > LONE)
    return 1.5 * carrying / len(s.live())


def join_light_per_act_ref(s, ref='top'):
    """join_light_per_act with the bearing step counted from the top or from the front."""
    from .model import LONE
    pl = s.places(); n = len(pl)
    if n < 2:
        return 0.0
    top, front = min(pl.values()), max(pl.values())
    step = (lambda d: d - top) if ref == 'top' else (lambda d: front - d)
    carrying = sum(1 for d in pl.values() if 1 / (step(d) + 1) > LONE)
    return 1.5 * carrying / len(s.live())


def parts(s):
    """The configuration at the act, read without history. Every node stays a proton of the atom. A part
    more than 9.899 steps behind the deepest front is cut off: it is an orphan, a structure in its own right, with
    whatever depth it is, read from its own top, no ghost depth. Returns [(depth, nodes)] from the front part
    up. A part's depth: its places from its own top, a place with one side counting 1/2. Not capped: 9.899 is per node,
    not a limit on a structure's depth."""
    from .model import END
    use('ORPHAN_GOES_ON'); use('PER_NODE_WINDOW')
    nodes = list(s.neutrons)
    out = []
    while nodes:
        front = max(n.depth for n in nodes)
        here = [n for n in nodes if front - n.depth <= END]
        rest = [n for n in nodes if front - n.depth > END]
        levels = {}
        for n in here:
            levels.setdefault(n.depth, set()).add((n.brk.id, n.side))
        depth = sum(1.0 if len(v) >= 2 else 0.5 for v in levels.values())
        out.append((depth, here))            # no cap: 9.899 is per node, it only decides where a part is cut
        nodes = rest
    return out


def actualisation_depth(s):
    """THE ACTUALISATION DEPTH: the funnel depth counted from the top of the CURRENT EARLIEST ACTIVE pylon.
    Read at the act (no history): of the parts, the front part; within it, its earliest pylon that is still
    active (within 9.899 of the front, per node), and the depth counted from that pylon's top to the front."""
    use('WHOLE_ACTUALISES'); use('PER_NODE_WINDOW')
    front_part = parts(s)[0][1]
    front = max(n.depth for n in front_part)
    earliest_top = min(n.depth for n in front_part)        # the earliest active pylon's top in the front part
    levels = {}
    for n in front_part:
        if n.depth >= earliest_top:
            levels.setdefault(n.depth, set()).add((n.brk.id, n.side))
    return sum(1.0 if len(v) >= 2 else 0.5 for v in levels.values())


def depth_from_earliest_active_pylon(s):
    """THE DEPTH OF THE ACT, FROM THE TOP OF THE EARLIEST ACTIVE PYLON TO THE FRONT (10 Dec).
    Light is the earliest active pylon to the front depth. `actualisation_depth` says so in words, but counts from the
    earliest NODE still within 9.899 of the front, so past calcium it stays at 10. Here a pylon is active while any of
    its nodes is within 9.899 of the front, and the depth is counted from that pylon's own top, the whole pylon, to
    the front (a place with one side counting 1/2). Up to titanium the two agree; past it this one goes on:
    V 10.5, Cr 11, Fe 12, Ni 13, Zn 14.
    The guard `earliest_active` in settled.py asserts the other reading (one pylon of 14 places read at 10). It is
    left as it is until the line is settled; nothing that gives a mass uses this function yet."""
    from .model import END
    use('WHOLE_ACTUALISES'); use('PER_NODE_WINDOW')
    front = max(n.depth for n in s.neutrons)
    active = {n.brk.id for n in s.neutrons if front - n.depth <= END}
    top = min(min(n.depth for n in s.neutrons if n.brk.id == pid) for pid in active)
    levels = {}
    for n in s.neutrons:
        if n.depth >= top:
            levels.setdefault(n.depth, set()).add((n.brk.id, n.side))
    return sum(1.0 if len(v) >= 2 else 0.5 for v in levels.values())


def closes(s):
    """A READING, IN THE REPORTED RESULT SINCE 10 DEC: the structure closes like a bubble, its first and last place
    connecting. Read here as: one break's own run of whole cuts, nothing joined and no stroke left alone, short enough
    that first to last still holds one turn: the funnel strength 1 / (m + 1) over the m steps between them is above
    0.2113. Three cuts (1/3) and four (1/4) close; five (1/5) do not: the same edge as the 7.356 degrees left when
    five fit round a pair. Rests on two atoms, C-12 and O-16; the same structures with a join or a lone stroke on
    them show no closing."""
    from collections import Counter
    from .model import LONE
    use('PYLON_STRENGTH'); use('LONE_TURN'); use('BUBBLES_TOUCH')
    if len(s.pylons) != 1 or s.turns:
        return False
    sides = Counter(n.place for n in s.neutrons)
    if any(v < 2 for v in sides.values()):
        return False
    n = len(sides)
    return n >= 3 and 1 / n > LONE


def lone_stroke_on_one_cut(s):
    """A READING, IN THE REPORTED RESULT SINCE 10 DEC: the structure is one whole cut with one stroke left alone on it
    (Li-6, Li-7). Measured, that stroke falls short of the layer by what one stroke alone (H-2) does."""
    from collections import Counter
    sides = Counter(n.place for n in s.neutrons)
    return sum(1 for v in sides.values() if v >= 2) == 1 and sum(1 for v in sides.values() if v == 1) == 1


def check_no_history():
    """Guards: every node stays a proton (no protons lost by building); an orphan's depth is its own (no ghost)."""
    for x in (20, 22, 26, 30):
        for w in 'ab':
            st = build_atom(x, 2, w)
            assert st is not None and len(st.neutrons) == x, (x, w, len(st.neutrons))
    a = Structure(); [a.step() for _ in range(13)]                   # 14 places, one chain
    ps = parts(a)
    assert sum(len(n) for _, n in ps) == 28
    assert len(ps) == 2 and ps[1][0] == 4.0, ps                       # top 4 places cut off, read as depth 4 from itself
    return True



def nine_step_lost(s):
    """NE'S FIFTH PLACE (derived, 9 Dec, COHERENCE Orphans and the nine-step strength): counted from the top of the
    current earliest active pylon, a place at step s has strength 1/(s + 1). Step 4 gives 1/5, under the load of one
    turn (0.2113) and of a chance join (0.2411), so the fifth place cannot hold one of its relations alone. A sixth
    place makes the structure joint, and the fractions of the span range hold together (2 x 0.732 > 1): the relation
    returns. Derived for five and six places only; what happens from seven on is not derived. Returns the relations
    lost: 1 for a single part of exactly five places, else 0."""
    from .model import LONE
    use('PYLON_STRENGTH'); use('PER_NODE_WINDOW')
    lost = 0
    for d, nodes in parts(s):
        places = len({n.depth for n in nodes})
        if places == 5 and 1 / (4 + 1) < LONE:
            lost += 1
    return lost
