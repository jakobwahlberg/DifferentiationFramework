"""Every aspect of the framework as a class.

Each class says, as class attributes:
    rows      rows of RULES-COMPLETE.md it rests on
    whose     A, S, M (assistant reading), or a mix
    standing  as the record has it
    pairs     SAID-TWO-WAYS ids it is caught in (both ways are then offered as Choice, never picked)
    domain    'blueprint' (structure: no weight, energy, light) or 'instance' (made in the act) or 'relation'

ASPECTS lists them all. A RunStatement must say, for each, how the run carries it or why it is left out.
Where the record gives no form, the class keeps the event and raises rather than filling a number in.
"""
from math import sqrt, pi, acos, cos, sin, floor
from .rules import use
from . import constants as K_

ASPECTS = []

class Aspect:
    rows = (); whose = ''; standing = ''; pairs = (); domain = ''
    def __init_subclass__(cls, **kw):
        super().__init_subclass__(**kw)
        if not cls.__name__.startswith('_'):
            ASPECTS.append(cls)

# ───────────────────────────── the engine and levels ─────────────────────────────

class Whole(Aspect):
    """The undivided limit, depth 0, range 1: never actual, no orientation, no outside; a boundary condition.
    Its draws always cohere. Its share of breaks starts new structures (M5)."""
    rows = ('R1661', 'R2186'); whose = 'A/S'; standing = 'postulate'; domain = 'blueprint'
    depth = 0; reach = 1.0
    direction = None             # no orientation at all

class Break(Aspect):
    """One distinction: picks a direction, not a place (P4). By chance, evenly (P6, M1). Breaking again is no
    different from breaking: it flows where there is a channel (P0). Lands by equal shares on all nodes and the whole (M5)."""
    rows = ('R0923', 'R2186'); whose = 'A/S'; standing = 'postulate'; domain = 'relation'

class Level(Aspect):
    """Self-similar means levels: the big bang is a break; an atom is a break inside it, a configuration within a
    configuration. Layer is not depth. Atom is a layer. Inside one act the constant enters once; only a share
    measured one level out takes it again (k of k)."""
    rows = ('R2102',); whose = 'A'; standing = 'held'; domain = 'relation'
    def __init__(self, name, parent=None):
        self.name, self.parent = name, parent
    def configuration(self):
        return K_.K if self.parent is None else K_.K * K_.K

# ───────────────────────────── geometry ─────────────────────────────

class Direction(Aspect):
    """A direction in three (P15, step 8). Shares are squares of parts (step 10); angle <-> share by the half rule.
    The whole has none. a stroke has a direction only as part of an event; what passes down a lineage is a
    direction with a spread (both confirmed 2 Dec)."""
    rows = ('R1533', 'R0954', 'R1746'); whose = 'A/S'; standing = 'confirmed'; domain = 'blueprint'
    def __init__(self, x, y, z):
        n = sqrt(x * x + y * y + z * z)
        self.v = (x / n, y / n, z / n)
    def angle_to(self, other):
        d = sum(a * b for a, b in zip(self.v, other.v))
        return acos(max(-1.0, min(1.0, d)))
    def share_to(self, other):
        """Disagreement as a share of all directions (half rule)."""
        use('HALF_RULE')
        return sin(self.angle_to(other) / 2) ** 2
    def turned(self, axis, angle):
        """Rodrigues rotation of this direction about axis by angle."""
        k = axis.v; v = self.v
        c, s = cos(angle), sin(angle)
        kxv = (k[1]*v[2]-k[2]*v[1], k[2]*v[0]-k[0]*v[2], k[0]*v[1]-k[1]*v[0])
        kv = sum(a*b for a, b in zip(k, v))
        return Direction(*[v[i]*c + kxv[i]*s + k[i]*kv*(1-c) for i in range(3)])
    @staticmethod
    def from_share(parent, share, azimuth):
        """The direction that disagrees with `parent` by `share`, at `azimuth` round it (azimuth: nothing decides it)."""
        theta = K_.angle_of_share(share)
        p = parent.v
        a = (1.0, 0.0, 0.0) if abs(p[0]) < 0.9 else (0.0, 1.0, 0.0)
        perp = Direction(p[1]*a[2]-p[2]*a[1], p[2]*a[0]-p[0]*a[2], p[0]*a[1]-p[1]*a[0])
        tilted = parent.turned(perp, theta)
        return tilted.turned(parent, azimuth)

class CoherenceRange(Aspect):
    """The share of directions a node can reach: 1/(d + 1) at depth d (M2); set at birth by the parent r/(1 + r)
    (M4); the orientation is essentially the coherence range, and the tension is how well it aligns."""
    rows = ('R0924', 'R3397', 'R1050'); whose = 'A/S'; standing = 'mechanic'; pairs = ('C11',); domain = 'blueprint'
    @staticmethod
    def at_depth(d): return K_.range_at(d)
    @staticmethod
    def child_of(r): return K_.funnel(r)[0]
    @staticmethod
    def contains(share, r): return float(share) < float(r)

class Gradient(Aspect):
    """The whole's own share, not held by any node. A structure starts with ½; after D nodes 1/(D + 2) is left at
    its front; kept shares 1/6, 1/12 … sum to ½ (the ledger). Joiners add their gradient at the depth they join
    and rely on the primordial break of what they joined; the total gradient can be stronger as depth increases."""
    rows = ('R3398', 'R2051'); whose = 'A/S'; standing = 'stated'; domain = 'blueprint'
    @staticmethod
    def left_after(D): return K_.remaining_gradient(D)

class ExactShares(Aspect):
    """At depth d one share of d + 1 coheres (or joins, from outside), d do not; no chance. Locally one half;
    over the structure a distribution. Depth ties no count (7 Dec 01:00)."""
    rows = ('R0985', 'R3354', 'R0975'); whose = 'A/S'; standing = 'stated; "torn" at step 362'; pairs = ('C2', 'C3'); domain = 'blueprint'

# ───────────────────────────── structure ─────────────────────────────

class Tether(Aspect):
    """A node's tie to its parent and through its lineage to the whole (P7). It carries twist. Its phase carries on
    through the tether when a stroke joins. Holds a record of
    every turn put on it."""
    rows = ('R0599', 'R1787'); whose = 'A/S'; standing = 'stated'; domain = 'blueprint'
    def __init__(self, child, parent):
        self.child, self.parent = child, parent
        self.turns = TurnLedger()
    def lineage(self):
        out, n = [], self.parent
        while n is not None:
            out.append(n); n = n.parent
        return out

class TurnLedger(Aspect):
    """The record of the twists and turns on one tether: every twist put on it, by which event, with its amount
    in the record's own unit (a share), what relaxed, what was carried up, and the whole turns held.
    In three directions one full turn cannot be undone and two can: whole turns held in pairs relax away; one alone
    is held, and one more is held with it."""
    rows = ('R1533', 'R1578', 'R0308'); whose = 'S'; standing = 'stated'; domain = 'blueprint'
    def __init__(self):
        self.entries = []          # (event, amount, note)
        self.whole_turns = 0       # full turns held (signed)
    def put(self, event, amount, note=''):
        self.entries.append((event, amount, note))
    def held(self):
        """Pairs relax away (two turns undo); what is left is 0 or 1 turn alone (720 deg rule)."""
        return self.whole_turns % 2
    def total(self, event=None):
        return sum(a for e, a, _ in self.entries if event is None or e == event)

class Phase720(Aspect):
    """What is tied goes round twice to return: the cycle is 720 deg (4 pi), the 4 pi in 1/alpha = 4 pi / c.
    it's about 720 and the coherence range inside that space. Two places per depth."""
    rows = ('R0297', 'R1533'); whose = 'A/S'; standing = 'stated'; domain = 'blueprint'
    CYCLE = 4 * pi
    @staticmethod
    def places(depth): use('TURN_720'); return 2 * depth

class Node(Aspect):
    """The neutron. Made by cohering. A depth, a range, a direction, a tether. No weight, energy or light (P16).
    It stays exactly as it was when it actualises (M3); one neutron can instantiate several protons."""
    rows = ('R0925', 'R2816'); whose = 'A/S'; standing = 'postulate'; domain = 'blueprint'

class Front(Aspect):
    """The deepest node that currently coheres: the only one that actualises (Only the deepest node actualises;
    it's front loaded). It has no live front once its reach is below k (the last depth)."""
    rows = ('R0864',); whose = 'A'; standing = 'confirmed 2 Dec; 8 Dec'; domain = 'blueprint'

class Stroke(Aspect):
    """One run of attempts from the whole down one lineage. Said two ways: one of the x, or one weight number;
    n joined strokes are depth n/2."""
    rows = ('R0926',); whose = 'S'; standing = 'two ways'; pairs = ('C1',); domain = 'blueprint'

class Constellation(Aspect):
    """A group of nodes that actualises whole, at one depth: one actualisation count (P19). Which nodes form one is
    not stated as a rule."""
    rows = ('R0043',); whose = 'A'; standing = 'postulate'; domain = 'blueprint'

# ───────────────────────────── the act ─────────────────────────────

class Attempt(Aspect):
    """At the front a break is one attempt: drawn evenly (M1); inside the range it coheres, outside it actualises
    (P11: two outcomes, no third). Through the structure it arrives inside its parent's range (funneled through,
    shaky ground); from outside it arrives pointing any way."""
    rows = ('R0923', 'R0878'); whose = 'A/S'; standing = 'mechanic; funnel provisional'; pairs = ('C2', 'C24'); domain = 'relation'

class Twist(Aspect):
    """At actualisation there is a twist, on the instance and on the node (P17). What departs is a loop with two
    ends; both must hold, so they multiply; each end holds c/4 pi (step 22). A twist not relaxed is tension."""
    rows = ('R2661', 'R1541'); whose = 'A/S'; standing = 'stated'; domain = 'instance'
    END_SHARE = None
    @classmethod
    def end_share(cls):
        return K_.C / (4 * pi)

class Tension(Aspect):
    """The twist not relaxed: (c/4 pi)^2 for the act's loop. Tension is related to coherence range; the tension
    is how well it aligns. A tension gradient propagates up the hierarchy of each affected structure."""
    rows = ('R1541', 'R1694'); whose = 'A/S'; standing = 'stated'; domain = 'instance'
    value = K_.ACT['tension']

class Energy(Aspect):
    """The tension left from the twist, in the instance; made in the act; a blueprint has none. E = tension/(1 + pull)."""
    rows = ('R2661', 'R2039'); whose = 'A/S'; standing = 'stated'; domain = 'instance'
    value = K_.E

class Gravity(Aspect):
    """Energy and gravity are one thing: the remaining tension wanting to resolve (author, 10 Dec). It belongs to the
    instance (7 Dec 22:30); "left in the structure" is the 6 Dec wording (P17). Its part E x pull, the energy wanting to
    connect, is the amount that draws the lean and the twist (`movement`). Not local."""
    rows = ('R1872', 'R0404'); whose = 'A/S'; standing = 'two ways'; pairs = ('C5',); domain = 'instance'
    value = K_.ACT['gravity_part']

class Light(Aspect):
    """The rest of the act: 1 - k, the same amount every act; its colour is the depth of the act (true sine, an arch
    with a last depth: colour and light, never weight). Relaxation gives no light."""
    rows = ('R0131',); whose = 'A/S'; standing = 'stated'; pairs = ('C12',); domain = 'instance'
    amount = 1 - float(K_.K)

class Proton(Aspect):
    """The actualised part: a proton is an actualised neutron. It does not stay; the neutron (the node) stays.
    x counts protons (acts)."""
    rows = ('R2816',); whose = 'A'; standing = 'stated 8 Dec'; pairs = ('C25',); domain = 'instance'

class TheConstant(Aspect):
    """k before the act, c after, E made in it: k = c + E. The measure of not cohering; the strength of a joint at
    its breaking point; the same at every depth. Built by the loop in the order of the act."""
    rows = ('R1241', 'R2039'); whose = 'A/S'; standing = 'exact'; domain = 'relation'
    k, c, E = K_.K, K_.C, K_.E

class Cost(Aspect):
    """A node must be able to actualise; the cost is indirect, coupled to the light constant, per actualisation
    depth, not per instance. So depth has an end: the reach must cover k (9.899)."""
    rows = ('R3076', 'R1245'); whose = 'A'; standing = 'stated'; domain = 'relation'
    ladder_end = K_.LADDER_END

# ───────────────────────────── holding and joining ─────────────────────────────

class JointAspect(Aspect):
    """What ties a child to its node: holds when the attempt coheres, breaks when it does not; its breaking point is
    the node's reach (glossary; step 400). Any bearing joint can resolve, leaving two structures (18:12)."""
    rows = ('R1240', 'R1139', 'R1250'); whose = 'A/S'; standing = 'stated'; domain = 'relation'

class Relaxation(Aspect):
    """Joining is a relaxation between two structures: the deeper counts for more; the join is the depth-weighted
    mean, d x gap = d' x gap'; what cannot relax stays as trapped (whole) turns. Relaxation gives no light.
    How a moved tension spreads up a lineage: two forms on record, offered as a choice."""
    rows = ('R0272', 'R1815', 'R1734', 'R2044'); whose = 'A/S/M'; standing = 'stated (rule); spreading: S and M'; pairs = ('C6', 'C13'); domain = 'relation'
    SPREAD_WAYS = ('one step per level: kept x/(1+x), passed 1/(1+x) (7 Dec 16:12 run rule, S)',
                   'spread evenly over the links: each carries delta/k (1 Dec, M)')

class TwistSplit(Aspect):
    """A join is an act and makes the twist: the joiner's end leaves at the join; the parent's end is held while the
    parent bears (a trapped turn); held ends come free at the dissolve. the parent connects as well."""
    rows = ('R0308',); whose = 'S from A'; standing = 'stated'; domain = 'instance'

class Neighbourhood(Aspect):
    """Bubbles touch; It's not pairs. It's tightly connected in all directions; 0.5 divided by neighbours;
    Stacked bubbles: in the stack each touches 12; round a pair five fit with 7.356 deg left."""
    rows = ('R3229', 'R3233', 'R3116'); whose = 'A; counts S'; standing = 'stated; counts exact geometry'; domain = 'relation'
    STACK = 12; SHEET = 6
    @staticmethod
    def share_per_joint(neighbours): use('NEIGHBOURS'); return 0.5 / neighbours

class Equilibrium(Aspect):
    """the relation is always the same, equilibrium; every joining break shifts the whole structure; the deeper
    shifts less; a structure whose foundation bears cannot go to nothing: it is absorbed or falls back to still
    coherent substrates."""
    rows = ('R1626', 'R2268'); whose = 'A'; standing = 'stated 30 Nov'; domain = 'relation'

# ───────────────────────────── relations: produced by behaviour, read off afterwards ─────────────────────────────

class Relation(Aspect):
    """The five configurations are not types: nothing is special about the relationships, there are only breaks in
    different relations, and a name puts no constraint on them. They are read off what the events did, never put in:
      base intact   - its own first break still bears (no BASE_LEAVES on it)
      joined        - a joint holds it to a node it landed on (JOINS / JOINS_A_JOINER), at any depth
      new base      - its first break has left (BASE_LEAVES) and joiners bear what rests on them (JOINERS_BEAR)
      orphan        - a joint above it let go (JOINT_LETS_GO): it keeps its nodes and its remaining gradient
      joined orphan - a cut-off structure that then joined (ORPHAN_JOINS): no shared origin, nothing relaxes (P14)
    One structure can be read several ways at once. No rule anywhere tests these names."""
    rows = ('R4286', 'R2367', 'R2212', 'R2138', 'R0306', 'R2142', 'R1815'); whose = 'A/S'
    standing = "framework lines; reading off is the code's"; pairs = ('C11',); domain = 'relation'

# ───────────────────────────── outcome ─────────────────────────────

class Outcome(Aspect):
    """An atom: just a configuration of protons (8 Dec). x = its protons (acts). W = its weight: the number of nodes
    involved in actualizing the front, summed over its protons; The atom itself doesn't have any more weight than the
    protons involved constructing it. The kind is told by its light."""
    rows = ('R0131', 'R2816'); whose = 'A'; standing = 'stated'; pairs = ('C4', 'C16'); domain = 'relation'


def table():
    """Every aspect, one line each."""
    return '\n'.join(f'{c.__name__:<22} {c.domain:<10} {c.whose:<14} {",".join(c.rows):<28} {",".join(c.pairs)}'
                     for c in ASPECTS)
