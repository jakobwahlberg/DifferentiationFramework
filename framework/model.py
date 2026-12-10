"""The model as it stands on the evening of 8 Dec 2026, as classes. Every rule below names its source.
Sources: the framework lines.

    Neutron     a node: blueprint, no weight. At a place reached by steps in three directions; two per place (the two
                sides of the cut, P4; n strokes at depth n/2, item 68). Bears 9.899 steps below it.
    Break       a pylon: a regular break with its own steps; strength at step s is one share of s + 1; remaining power 1/(D + 2) at own depth D.
    Structure   the live neutrons of one or more joined breaks. The front is the deepest neutron that coheres.
                Nodes more than 9.899 steps above the front drop; what remains goes on.
    Joint       where a front's step lands on a place already taken: the joining break adds its remaining power there,
                shared from the joint down; its own neutrons join the structure, and they too bear 9.899 steps.
    Atom        when the front does not cohere, the whole structure actualises: every live
                neutron is read as a proton. x = protons. Each proton weighs its act's depth: 2, plus the shared
                power of the joints above it. W = the sum. Neutrons are not in the atom.
    Holding     a lone unit (odd count) holds by itself while 0.211325 (one trapped turn alone, LOG 303) is under the
                reach at its depth x/2 (LOG 400; M2): x < 2(2 + sqrt 3). Past it, it holds only with one more: W + 1.
Not in the model, stated: what limits the larger extras (+3 and up are made but do not last); x = 4 (Be-8);
helium-3; what holds a structure past the turn beyond the per-node window.
"""
from math import sqrt
from fractions import Fraction as Fr
from .structure import Thread, Event          # the append-only thread is kept as it was
from .rules import use

K = (1 - sqrt(2 / 3)) / 2
END = 1 / K - 1                               # 9.899: steps a node bears below it (per node)
LONE = (1 - 1 / sqrt(3)) / 2                  # 0.211325: what one trapped turn alone does not cohere
LONE_LIMIT_X = 2 * (2 + sqrt(3))              # 7.464: odd x below this holds at 2x
DIRS = [(1,0,0),(-1,0,0),(0,1,0),(0,-1,0),(0,0,1),(0,0,-1)]   # three directions, a cut has two sides


class Neutron:
    """Blueprint: no weight, energy or light. A place, the break it belongs to, its step in that break."""
    __slots__ = ('place', 'side', 'brk', 'step', 'depth', 'live')
    def __init__(self, place, side, brk, step, depth):
        self.place, self.side, self.brk, self.step, self.depth, self.live = place, side, brk, step, depth, True
    def strength(self):
        use('M2_RANGE'); return Fr(1, self.step + 1) if isinstance(self.step, int) else 1 / (self.step + 1)
    def __getattr__(self, name):
        if name in ('weight', 'energy', 'light', 'mass'):
            raise AttributeError(f'a neutron has no {name}: it is on the blueprint side')
        raise AttributeError(name)


class Break:
    """A pylon: its own steps; at own depth D it brings 1/(D + 2)."""
    _n = 0
    def __init__(self, own_depth=0):
        Break._n += 1; self.id = Break._n; self.D = own_depth
    def remaining_power(self):
        use('LEDGER'); use('OWN_DEPTH'); return Fr(1, self.D + 2)


class Joint:
    def __init__(self, place, depth, joiner, power):
        self.place, self.depth, self.joiner, self.power = place, depth, joiner, power


class Atom:
    """The actualised structure: protons only. x and W read off; nothing put in."""
    def __init__(self, weights):
        self.weights = weights
        self.x = len(weights)
        self.W = sum(weights)
    def holds(self):
        e = self.W - 2 * self.x
        return e.denominator == 1 and holds(self.x, int(e)) if hasattr(e, 'denominator') else holds(self.x, int(e))
    def held(self):
        """The holding rule for a lone unit (odd x): returns the weight that holds."""
        use('LONE_TURN')
        if self.x % 2 == 1 and self.x > LONE_LIMIT_X:
            return self.W + 1          # the lone turn past its breaking point is held by one more
        return self.W


def _pow2(n):
    return n >= 1 and n & (n - 1) == 0


def holds(x, e):
    """The pairing rule (STATEMENT-LATTICE.md, pencil sections 1, 2, 4, 6). x protons, extra e = W - 2x (e >= 0).
    Turns pair into one root (37c two relax away; P0; P14 one tension). Each turn's two ends take depth 2: T turns fit while T <= x/4. A lone turn holds alone
    below x = 2(2 + sqrt 3), else with one more node. A lone joiner turn needs the tether (R1991, 37k): x/2 + 1 <= 9.899.
    Past the turn (x/2 > 9.899): the orphan's cut gives two tensions (R1300), two roots each within x/4, no lone root
    alone. Be-8 (x 4, e 0) is placed separately: s(4) = k."""
    use('LONE_TURN'); use('TURN_720'); use('ORPHAN'); use('NEW_BASE')
    if e < 0:
        return False
    cap = x / 4
    if x / 2 > END:                                   # past the turn
        roots = [p for p in (1, 2, 4, 8, 16, 32) if p <= cap]
        sums = {0} | set(roots) | {a + b for a in roots for b in roots}
        return e in sums and e != 1
    if x % 2 == 1:                                    # own lone turn
        if e == 1:
            # held by one more node (or paired with one joiner turn). Holding is at a node, and the first node is at
            # depth 1 (R0511; item 68: depth 1 is two joined strokes). x = 1 is one stroke, depth 1/2: no node to hold at.
            return x / 2 >= 1
        if e == 0:
            return x < LONE_LIMIT_X
        T = 1 + e
        return _pow2(T) and T <= cap
    if e == 0:
        return x != 4                                 # Be-8: s(4) = k, placed separately
    if e == 1:
        return 1 <= cap and x / 2 + 1 <= END          # a lone joiner turn needs the tether
    return _pow2(e) and e <= cap


class Structure:
    """One break and whatever has joined it. Depth is counted in steps from the structure's current top."""
    def __init__(self, thread=None, own_depth=0, start=(0, 0, 0)):
        self.thread = thread or Thread()
        self.brk = Break(own_depth)
        self.neutrons = []
        self.joints = []
        self.turns = []
        # the first place is the first cut, depth 1 (item 68: depth 1 is two joined strokes; RF line 157)
        self.top = start
        self.front_place, self.front_depth = start, 1
        self._place(start, self.brk, 1, 1)
        self.thread.write('structure', brk=self.brk.id, own_depth=own_depth)

    # ---- reading ----
    def live(self):
        return [n for n in self.neutrons if n.live]
    def occupied(self, place):
        return any(n.place == place and n.live for n in self.neutrons)

    # ---- events ----
    def _place(self, place, brk, step, depth):
        use('THREE_DIRECTIONS'); use('TWO_PER_STEP')
        for side in (0, 1):                     # a cut has two sides: two neutrons per place (P4; item 68)
            self.neutrons.append(Neutron(place, side, brk, step, depth))
        self.thread.write('place', at=place, brk=brk.id, step=step, depth=depth)

    def _drop(self):
        """Every node bears 9.899 steps below it: those more than that above the front drop."""
        use('LADDER_END'); use('PER_NODE_WINDOW'); use('ORPHAN_GOES_ON')
        for n in self.neutrons:
            if n.live and self.front_depth - n.depth > END:
                n.live = False
                self.thread.write('drop', at=n.place, depth=n.depth)

    def propagate(self, direction):
        """The front coheres in a direction and the place is free: two new neutrons, the front moves one step."""
        use('COHERE_OR_NOT')
        p = tuple(a + b for a, b in zip(self.front_place, direction))
        if self.occupied(p):
            raise ValueError('the place is taken: that is a join')
        self.front_depth += 1
        self._place(p, self.brk, self.front_depth, self.front_depth)
        self.front_place = p
        self._drop()
        self.thread.record(Event.COHERES, 'direction', 'range_as_alignment', 'exact_shares')
        return p

    def half_step(self, direction):
        """The front coheres one stroke further: the next cut's first side only. Strokes come one at a time, two to a
        depth (bridge, item 68: n strokes at depth n/2), so a structure can act with its last cut half made: odd x.
        Same rule as propagate; nothing special."""
        use('COHERE_OR_NOT'); use('TWO_PER_STEP')
        p = tuple(a + b for a, b in zip(self.front_place, direction))
        self.front_depth += 1
        self.neutrons.append(Neutron(p, 0, self.brk, self.front_depth, self.front_depth))
        self.thread.write('half place', at=p, brk=self.brk.id, depth=self.front_depth)
        self.front_place = p
        self._drop()
        self.thread.record(Event.COHERES, 'direction', 'range_as_alignment', 'exact_shares')
        return p

    def take_joiner(self, joint_depth, own_depth):
        """A break at its own depth D coheres onto a neutron of this structure at joint_depth. It adds its remaining power there, shared from the joint down; its own D steps of neutrons, two per
        step, hang below the joint; they too bear 9.899 steps."""
        use('ANY_DEPTH'); use('JOIN_RULE'); use('JOINER_NEUTRONS'); use('MANY_JOINERS'); use('PYLON_STRENGTH')
        b = Break(own_depth)
        power = b.remaining_power()
        before = (self.front_depth, len(self.live()))
        if joint_depth == 0:
            place = self.top            # at the top, above the first cut: not at a neutron (kept as a separate reading)
        else:
            anchor = [n for n in self.live() if n.depth == joint_depth]
            if not anchor:
                raise ValueError('no live neutron at that depth')
            place = anchor[0].place
        self.joints.append(Joint(place, joint_depth, b, power))
        self.turns.append((own_depth, joint_depth) + before)      # D, j, host front depth, host live count
        for i in range(1, own_depth + 1):
            q = (place[0], place[1], place[2] + 1000 * b.id + i)    # its own places, off this structure's line
            self._place(q, b, i, joint_depth + i)
        self.front_depth = max(self.front_depth, joint_depth + own_depth)
        self._drop()
        self.thread.write('joint', depth=joint_depth, joiner=b.id, D=own_depth, power=float(power))
        self.thread.record(Event.JOINS, 'direction', 'range_as_alignment', 'exact_shares')
        return b

    def along_share(self, d_is='joint', combine='shares'):
        """The turn-lean relaxation through the whole.
        A joined group of x strokes has the share x/(x + 2) along its axis (step 241). Each joiner arrives joined by
        chance, 0.2411481 not cohering (step 29); the whole takes D/(D + d) of it (P14, depth-weighted mean).
        d_is: 'joint' (depth of the joint), 'front' (host front depth), 'size' (host live count) - all computed.
        combine: 'shares' (summed) or 'angles' (half rule, angles summed)."""
        use('COHERENCE_RANGE'); use('P14_JOINING'); use('NOT_COHERING'); use('HALF_RULE')
        from math import acos, asin, cos
        from .constants import S_CHANCE
        x = len(self.live())
        base = x / (x + 2)
        us = []
        for D, j, fd, size in self.turns:
            d = {'joint': j, 'front': fd, 'size': size}[d_is]
            us.append(float(S_CHANCE) * D / (D + d) if D + d > 0 else 0.0)
        if combine == 'shares':
            return base - sum(us)
        th = acos(sqrt(base)) + sum(2 * asin(sqrt(u)) for u in us)
        return cos(th) ** 2 if th < 3.14159 / 2 else 0.0

    def coheres(self, d_is='joint', combine='shares'):
        """The front coheres while the share along the axis is above the edge, 1/2 (step 38)."""
        return self.along_share(d_is, combine) > 0.5

    def actualise(self):
        """SUPERSEDED 9 Dec by pylons.Structure.actualise: adding a joined break's power to the weight treats joiners
        specially. Kept only so the earlier runs can be reproduced.
        The front does not cohere: the whole structure actualises at once. Each live neutron
        is read as a proton, weighing its act's depth: 2, plus the shared power of every joint above it."""
        use('X_IS_COUNT'); use('P17_ACT'); use('WHOLE_ACTUALISES'); use('WEIGHT_ACT_DEPTH'); use('SHARED_BELOW')
        weights = []
        for n in self.live():
            w = Fr(2)
            for j in self.joints:
                if n.depth > j.depth or n.brk is j.joiner:
                    w += j.power
            weights.append(w)
        a = Atom(weights)
        self.thread.write('atom', x=a.x, W=float(a.W))
        self.thread.record(Event.ACTUALISES, 'act_energy_light_gravity', 'exact_shares')
        return a


def light_per_act_lead(x):
    """LEAD, NOT EXACT (STATEMENT-LATTICE.md, 'The joined pair and the places', 9 Dec). For a W = 2x atom with no
    extras: per-act light relative to He-4 = 1 + k * relations / places. Places n = x/2. A relation between places
    spanning m steps has strength 1/(m + 1) and bears one turn (0.2113): spans 1 to 3 hold, so relations = 3n - 6
    (n >= 3; 1 at n = 2). Within 1.4 % of the measurement from C-12 to Ca-40; the unevenness (Ne -1, Si/S/Ca +1)
    is not derived. k per relation is the assistant's reading of s(4) = k."""
    use('NOT_COHERING'); use('PYLON_STRENGTH')
    n = x // 2
    if n < 2:
        return 1.0
    held = 1 if n == 2 else 3 * n - 6
    return 1 + K * held / n
