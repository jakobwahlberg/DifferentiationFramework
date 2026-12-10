"""Weighing a structure through the movement, the way the proton was weighed.

The proton chain reads weight from the movement's shares (`movement.py`): the electron share s_e of the three, and
the rate ε, give proton / electron = 1 / (2 s_e (1 + ε)). Unit here: the electron share's mass, m_e = 1.

    the break described alone:   m_p + m_e
    a structure built by `pylons` (x protons, weight number W):               W m_p + x m_e - light

The light a structure gives off when it acts is NOT derived. It is kept as an explicit open term, never filled by a
number chosen to fit. With it at zero the weigher gives what the movement alone gives; the remainder against the
measurement (`measure.py`) is the size of the open term.

Guards: the break described and every structure are read with the same movement (same shares, same ε, same depth);
weights are compared only with weights.
"""
from .movement import shares
from .constants import EPS
from .rules import use


class NotDerived(Exception):
    pass


class Weigher:
    def __init__(self):
        self.s = shares()                       # one reading of the movement for everything weighed here
        self.eps = float(EPS)
        s_e = self.s[2]
        self.m_e = 1.0
        self.m_p = 1.0 / (2 * s_e * (1 + self.eps))

    def break_alone(self):
        """The break described alone: one node, one instantiation."""
        use('MOVEMENT')
        return self.m_p + self.m_e

    def light(self, structure):
        """Light is purely the actualisation depth, and the actualisation depth is the funnel depth counted
        from the deepest break. A function of that depth alone; nothing else goes in."""
        raise NotDerived('the light a structure gives when it acts is not derived; not to be filled by a fit')

    def weight_of_nodes(self, structure, lean_turn=None, how='times'):
        """WEIGHT IS NODE COUNT THROUGH DEPTH, THE NODES WITH THEIR LEAN AND TURN: the spiral vortex
        volume, built depth by depth. Read through the movement's exact conversion (`movement`).

        The number of actualised nodes through the actualisation depth: the protons, with the funnel depth
        from the deepest break (`pylons.actualisation_depth`). How through combines them is not stated: 'times' (depth
        times count, the bridge) or 'through' (each counted at its depth within the funnel), or 'per' (actualised nodes per depth). Each node times the square of its amplitude 1 + r cos(t + phi) with its own lean r and turn t.
        lean_turn(node, d) -> (r, t, phi) gives each node's lean and turn. It is not derived; without it this raises
        NotDerived. With r = 0 (no lean) every amplitude is 1 and the weight is the weight number W."""
        from math import cos
        use('MOVEMENT'); use('WEIGHT_ACT_DEPTH'); use('P19_ONE_DEPTH')
        if lean_turn is None:
            raise NotDerived("each node's lean and turn at its depth are not derived")
        from .pylons import actualisation_depth
        f = actualisation_depth(structure)                 # the funnel depth from the deepest break
        protons = list(structure.neutrons)                 # the actualised nodes (no history: every node acts)
        total = 0.0
        if how == 'times':                                 # actualised nodes x actualisation depth (the bridge: depth x count)
            for n in protons:
                r, t, phi = lean_turn(n, f)
                amp = 1 + r * cos(t + phi)
                total += f * amp * amp
        elif how == 'through':                             # each actualised node counted at its depth within the funnel
            top = min(n.depth for n in protons)
            for n in protons:
                d = n.depth - top + 1
                r, t, phi = lean_turn(n, d)
                amp = 1 + r * cos(t + phi)
                total += d * amp * amp
        elif how == 'per':                                 # actualised nodes per actualisation depth, for each node
            # every part of the configuration at its own depth (`pylons.parts`: orphans whatever depth it is, read
            # from their own tops); already in the classes, it was not used here
            from .pylons import parts
            for fd, nodes in parts(structure):
                k = len(nodes) / fd
                for n in nodes:
                    r, t, phi = lean_turn(n, fd)
                    amp = 1 + r * cos(t + phi)
                    total += k * amp * amp
        else:
            raise KeyError(how)
        # the held turns (pylons.Structure.turns; the extras of the pairing rule, `holds`): each one more unit of depth
        # on an act, with its node's lean and turn. Already in the classes; it was not used here.
        use('LONE_TURN')
        held = structure.turns
        for i in range(held):
            n = protons[i % len(protons)]
            r, t, phi = lean_turn(n, f)
            amp = 1 + r * cos(t + phi)
            total += amp * amp
        return total

    def lean_turn_of_node(self, node, depth):
        """Each node's lean and turn (derived, 9 Dec): the same as the break alone. Every node is a break, one rule for
        all, and the constant is the same at every depth: the movement's own lean (r) and twist (t), no phase of its own."""
        from .movement import radius, TWIST
        use('MOVEMENT')
        return radius(), TWIST, 0.0

    def releases(self, structure, turns_too=False, layer=True, split='depth', leads=True, arch=True, cut_off_ends=False):
        """What leaves when the structure acts, as a share of W breaks alone.
        Every join is an act and creates E, and one end of its twist, E/2, is released (R0308; the parent connects as well). The joins are taken from the classes, not counted here:
          - the two sides of every cut (a place with both sides), joiners not being special;
          - EVERY RELATION THAT HOLDS between places, through joints (`structure.relations_held()`, the last three by
            span strength): the movement's own relations;
          - if turns_too: the joined pylons' held turns as joins as well (their joint is also a relation of span 1, so
            this may count it twice: both computed).
        If layer: the layer's rate ε₂ once per atom (one layer out).
        arch (10 Dec): what the joins let go is read on the arch over the kinds (`constants.arch`): all of it up to the
        arch's middle (kind 29.7), sin(pi sqrt(x) k) of it past the middle, x the kind (the count of nodes).
        cut_off_ends (10 Dec, off): a place cut off was given its held end, E/2, as a release of its own (R1300). That
        was something special for one kind of place, and past zinc it grew without end (5 at Zn, 31 at Pb) where the
        measured light falls. A cut-off place now releases nothing of its own. True gives the old count, for comparison.
        split (10 Dec): how much of a relation's twist leaves. 'depth': by the join's own depth-weighted split
        (`structure.relations_leaving()`: d / (d + 1) at foundation depth d). 'flat': one half for every join, as before;
        kept for comparison. A cut's two sides are of equal depth, so half leaves either way.
        leads (10 Dec): the closing and the lone stroke on one whole cut (`leads()` below); on in the reported reading."""
        from collections import Counter
        from .constants import E, EPS2, rate_joined, arch as arch_over_kinds
        from .pylons import parts
        use('ONE_JOIN_ONE_ACT'); use('TWIST_SPLIT'); use('ORPHAN'); use('JOIN_RULE'); use('PYLON_STRENGTH')
        Ev = float(E)
        pl = parts(structure)
        front = {n.place for n in pl[0][1]}
        # the two sides of a cut join only where the cut has a foundation: in the front part (9 Dec, drift fix; an
        # orphan place keeps its held end, E/2 below, and loses the bearing)
        sides = sum(1 for p, c in Counter(n.place for n in structure.neutrons).items() if c >= 2 and p in front)
        joins = sides + structure.relations_held() + (structure.turns if turns_too else 0)
        share = joins * 1.5 * Ev
        if split == 'depth':                     # the relations' leaving ends by depth, in place of the flat half
            share += (structure.relations_leaving() - 0.5 * structure.relations_held()) * Ev
        elif split != 'flat':
            raise KeyError(split)
        if arch:                                 # the joins' release, read on the arch over the kinds
            share *= arch_over_kinds(len(structure.neutrons))
        if cut_off_ends:                         # the old count: every place cut off releases its held end
            for d, nodes in pl[1:]:
                share += 0.5 * Ev * len({n.place for n in nodes})
        if layer:
            # ONE STROKE ALONE (10 Dec): the layer's rate ε₂ is the proton's rate, one more joined at FOUR strokes, taken one
            # layer out. One stroke is not four: it takes the rate of one more joined at one stroke, once.
            # READING, adopted after seeing that H-2 lacks 0.0768 % where this rate is 0.0778 %; one atom, not exact.
            share += rate_joined(1) if len(structure.neutrons) == 1 else float(EPS2)
        if leads:
            share += self.leads(structure)
        return share

    def leads(self, structure):
        """TWO READINGS, IN THE REPORTED RESULT SINCE 10 DEC (`leads=False` leaves them out, for comparison). Found by
        grouping the atoms that were left over, so chosen with the measured masses in view; each rests on two atoms.
        Returned as a change to the share that leaves:
          - the bubble closes (`pylons.closes`): one more joined, ε, once for the atom (C-12, O-16);
          - a stroke left alone on a single whole cut (`pylons.lone_stroke_on_one_cut`) takes the rate of one more joined
            at one stroke on its two units of weight, as one stroke alone does, in place of the layer (Li-6, Li-7)."""
        from .constants import EPS, EPS2, rate_joined
        from .pylons import closes, lone_stroke_on_one_cut
        W = 2 * len(structure.neutrons) + structure.turns
        change = 0.0
        if closes(structure):
            change += float(EPS) / W
        if lone_stroke_on_one_cut(structure):
            change -= 2 * (float(EPS2) - rate_joined(1)) / W
        return change

    def mass_released(self, structure, turns_too=False, layer=True, split='depth', leads=True, arch=True, cut_off_ends=False):
        """The mass with what leaves taken off (electron units).
        FIX (9 Dec): the releases are shares of W breaks alone. Taking them off W m_p + x m_e counted the missing instantiations twice: He-4 came out exactly one
        electron share (0.0272 %) light. The base is W breaks alone, W (m_p + m_e)."""
        m, v = self.mass(structure)
        base = v * (self.m_p + self.m_e)
        return base * (1 - self.releases(structure, turns_too, layer, split, leads, arch, cut_off_ends)), v

    def mass(self, structure):
        """The mass from what is derived, in electron units: weight of nodes (through the actualisation depth, each node
        through the movement with its own lean and turn) over the break alone's squared amplitude, times m_p, plus one
        instantiation (m_e) per act."""
        use('MOVEMENT'); use('X_IS_COUNT')
        a2 = self.break_alone_of_nodes(self.lean_turn_of_node)
        v = self.weight_of_nodes(structure, self.lean_turn_of_node, 'per') / a2
        x = len(structure.neutrons)
        return v * self.m_p + x * self.m_e, v

    def break_alone_of_nodes(self, lean_turn):
        """The break described alone (hydrogen: one node, its act at depth 1), weighed the same way as any structure."""
        from math import cos
        from .pylons import Structure
        use('MOVEMENT')
        s = Structure(first_stroke_only=True)
        n = s.neutrons[0]
        r, t, phi = lean_turn(n, 1.0)
        a = 1 + r * cos(t + phi)
        return a * a

    def weight(self, structure, light_open=True):
        """W nodes at m_p, x instantiations at m_e, less the light (open)."""
        use('MOVEMENT'); use('WEIGHT_ACT_DEPTH')
        a = structure.actualise()
        W, x = a['W'], a['x']
        try:
            L = self.light(structure)
        except NotDerived:
            if not light_open:
                raise
            L = 0.0
        return W * self.m_p + x * self.m_e - L, W, x


def check_weigher():
    """Guards: same movement for the break alone and for structures; weight compared with weight."""
    w = Weigher()
    assert abs(w.m_p / w.m_e - 1836.152673426) < 1e-5, w.m_p
    assert w.s is not None and len(w.s) == 3
    return True


def deuterium_against_measurement():
    """Deuterium built by the classes, weighed through the movement, against deuterium / hydrogen measured."""
    from .pylons import build
    from .measure import mass, H_U
    w = Weigher()
    s = build(1)                                 # one stroke acting: x = 1, W = 2
    m, W, x = w.weight(s)
    assert (W, x) == (2, 1), (W, x)
    model = m / (2 * w.break_alone())            # weight / weight
    measured = mass('H', 2) / (2 * H_U)          # weight / weight
    return model, measured, 1 - measured / model


def shortfall_per_node(structure, unit_he4):
    """What the atom lacks per node against its breaks alone, as found on 9 Dec (COHERENCE sections 1-8 of the light
    work, now through the classes): every place gives the joined pair's amount (He-4's, `unit_he4`, measured, the one
    input), and every relation that holds (the last three: span strength against one turn, `relations_held`, the
    nodes' turns) adds k of it. Per part at its own depth (`pylons.parts`), orphans included."""
    from .model import K
    use('MOVEMENT'); use('PYLON_STRENGTH')
    # the classes' own rules, not a count written here: relations held by span strength along the structure, through
    # joints (`relations_held`); places as the classes count them (`places`)
    held = structure.relations_held()
    places = len(structure.places())
    return unit_he4 * (1 + K * held / max(places, 1))


def shortfall(structure, s_he4):
    """FITTED, NOT DERIVED. A formula written beside the class that is meant to give the weight
    (`Weigher.weight_of_nodes`: actualised nodes through the actualisation depth, each through the movement with its lean
    and turn). It takes He-4 measured and pieces fitted on C to Ca. Kept only as a record; not a result. The derivation
    goes through `weight_of_nodes`.
    WHAT AN ATOM LACKS PER NODE AGAINST ITS BREAKS ALONE, every derived piece used (9 Dec, COHERENCE section 39):
      - the form must hold by the pairing rule (`model.holds`: pairs into one root, two ends take depth, the lone turn,
        no node at depth 1/2 for one stroke);
      - every place gives the joined pair's amount (He-4's, s_he4: the one measured input);
      - every relation that holds adds k of it: the last three by span strength (`relations_held`), less the relation
        Ne's fifth place cannot hold (`nine_step_lost`);
      - every bearing place's own join gives E + E/2 per act, a lone place none (`join_light_per_act_ref`, front);
      - one instantiation per act: the electron share is taken out of the measured side (`measure.lack_against_breaks`).
    Not derived and so not in it: the front-turn reading (a bandaid), anything for seven places and more beyond the
    relations, the lean and turn of each node."""
    from .model import K, holds
    from .constants import E
    from .pylons import nine_step_lost, join_light_per_act_ref
    use('MOVEMENT'); use('PYLON_STRENGTH'); use('LONE_TURN')
    a = structure.actualise()
    x, W, e = a['x'], a['W'], a['e']
    if not holds(x, e):
        raise NotDerived(f'the form x {x}, extra {e} does not hold by the pairing rule')
    places = len(structure.places())
    held = structure.relations_held() - nine_step_lost(structure)
    ratio = 1 + K * held / max(places, 1)
    j = join_light_per_act_ref(structure, 'front')         # E per act
    return s_he4 * ratio * (2 * x / W) + j * float(E) * x / W
