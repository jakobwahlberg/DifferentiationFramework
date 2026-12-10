"""The exact numbers, each built the way the synthesis builds it. Nothing fitted.

Blueprint side (before the act): k, ranges, depths, s(n).
Instance side (made in the act): c, E, tension, pull, gravity's part, light.
Keep them apart: `Blueprint` and `Instance` values are different types and do not add.
"""
from math import sqrt, pi, acos, cos, sin
from .rules import use


class Blueprint(float):
    """A value before actualisation (structure). Has no weight, no energy, no light."""
    side = 'blueprint'
    def __add__(self, o):
        if isinstance(o, Instance):
            raise TypeError('blueprint + instance: keep them apart (k = c + E is the one bridge, see the_act)')
        return Blueprint(float(self) + float(o))


class Instance(float):
    """A value after actualisation (stuff): c, E, light, gravity's part."""
    side = 'instance'
    def __add__(self, o):
        if isinstance(o, Blueprint):
            raise TypeError('instance + blueprint: keep them apart')
        return Instance(float(self) + float(o))


def half_rule(t):
    """Share of all directions within angle t of a given one (step 9)."""
    use('HALF_RULE')
    return sin(t / 2) ** 2

def angle_of_share(s):
    """The way back from a share to an angle (step 9)."""
    use('HALF_RULE')
    return 2 * acos(sqrt(1 - s))

# k: equal among three -> equal among two (step 13)
K = Blueprint((1 - sqrt(2 / 3)) / 2)

def s_open(n):
    """Not cohering of n strokes that all agree: (1 - sqrt(n/(n+2)))/2 (step 29). s(4) = k."""
    use('NOT_COHERING')
    return Blueprint((1 - sqrt(n / (n + 2))) / 2)

def not_cohering_by_chance(steps=4000, top=14.0):
    """Not cohering of many strokes joined with nothing deciding how each sits (step 29): 0.2411481. COMPUTED (10 Dec).
    For n strokes whose directions sum to a length R, the share that does not cohere is (1 - R/sqrt(2n + R^2))/2.
    All agreeing, R = n: that is s_open(n). Joined by chance and many, the three parts of the sum are independent and
    alike, so R^2 = (n/3) x^2 with x the length of three unit-spread parts, and R/sqrt(2n + R^2) = x/sqrt(6 + x^2)
    whatever n is. Averaged over x (density sqrt(2/pi) x^2 exp(-x^2/2)): along 0.5177038, not cohering 0.2411481.
    Simpson's rule; nothing is put in. The record rebuilt the number this way on 6 Dec (H6 3.10).
    STILL OPEN IN THE RECORD (log step 327): this calculation gives each joined stroke a direction of its own."""
    from math import exp
    use('NOT_COHERING')
    f = lambda x: x / sqrt(6 + x * x) * sqrt(2 / pi) * x * x * exp(-x * x / 2)
    h = top / steps
    along = (f(0.0) + f(top) + sum((4 if i % 2 else 2) * f(i * h) for i in range(1, steps))) * h / 3
    return (1 - along) / 2

S_CHANCE = Blueprint(not_cohering_by_chance())


def the_act(tol=1e-18, max_iter=10000):
    """The constant's loop, in the order of the act (step 24). Returns instance-side values.
    k = c + E (step 21); tension (c/4pi)^2 (step 22); pull = k/(1 + (2/3)/(1 + E)); E = tension/(1 + pull)."""
    use('LEVELS'); use('TENSION'); use('P17_ACT'); use('GRAVITY_PART')
    k = float(K)
    c, E = 0.0917, 0.0
    for _ in range(max_iter):
        pull = k / (1 + (2 / 3) / (1 + E))
        E_new = (c / (4 * pi)) ** 2 / (1 + pull)
        c_new = k - E_new
        if abs(c_new - c) < tol and abs(E_new - E) < tol:
            c, E = c_new, E_new
            break
        c, E = c_new, E_new
    tension = (c / (4 * pi)) ** 2
    return {
        'c': Instance(c), 'E': Instance(E), 'pull': pull, 'tension': Instance(tension),
        'gravity_part': Instance(E * pull), 'light': Instance(1 - k),
        'inv_alpha': 4 * pi / c,
    }

ACT = the_act()
C, E, PULL = ACT['c'], ACT['E'], ACT['pull']
EPS = E / (float(K) - float(s_open(5)))            # step 37: the rate of one more joined (0.35225 %)
EPS2 = (float(K) ** 2 - C ** 2) / (float(K) ** 2 - float(K) * float(s_open(5)))   # 7 Dec: the atom layer's creation

def rate_joined(n):
    """The rate of one more joined at n strokes: E / (s(n) - s(n + 1)). EPS is this at four strokes (k = s(4)).
    At one stroke, s(1) is the lone turn, 0.211325, and the rate is 0.0778 % (10 Dec)."""
    use('NOT_COHERING')
    return float(E) / (float(s_open(n)) - float(s_open(n + 1)))

# limits (blueprint)
LADDER_END = Blueprint(1 / float(K) - 1)          # 9.899 depths (step 13a)
TURN = Blueprint(2 * (1 / float(K) - 1))          # 19.798 places, two per depth in 720 deg (16:30)
LAST_KIND = Blueprint((1 / float(K)) ** 2)        # 118.788 (step 37g, k of k); with c: 1/c^2 = 118.92 (C7)
ARCH_MIDDLE = Blueprint((1 / (2 * float(K))) ** 2)  # 29.697: the middle place, half the last place, squared

def arch(kind):
    """THE ARCH OVER THE KINDS (record, 8 Dec; in the mass since 10 Dec).
    Kinds are places squared: kind x sits at place sqrt(x) of a ladder whose last place is 1/k, so the last kind is
    (1/k)^2 = 118.79. Light follows a true sine over that ladder, sin(pi sqrt(x) k): full at the middle place 1/(2k)
    (kind 29.7), nothing at the last. Nothing but k goes in.
    The rising side is not read from the sine: up to the middle the joins are counted as they hold, and the count is
    what rises. Past the middle the same joins let go sin(pi sqrt(x) k) of what they hold. So this returns 1 up to the
    middle and the sine past it; it has no step anywhere."""
    use('K_OF_K'); use('KIND_WEIGHT')
    return 1.0 if kind <= float(ARCH_MIDDLE) else sin(pi * sqrt(kind) * float(K))
STACK_PER_TURN = 2 * pi / acos(-2 / 3)            # 2.7312 nodes per full turn (step 37 stack; S)
NEIGHBOURS_STACK = 12                              # step 268, forced by touching (S, exact)
NEIGHBOURS_SHEET = 6                               # step 253 (S)

def range_at(d):
    """M2: the front at depth d has range 1/(d + 1)."""
    use('M2_RANGE')
    return Blueprint(1 / (d + 1))

def funnel(r):
    """M4: child gets r/(1 + r), the parent keeps r^2/(1 + r)."""
    use('M4_FUNNEL')
    return Blueprint(r / (1 + r)), Blueprint(r * r / (1 + r))

def remaining_gradient(D):
    """What a break D deep still has at its front: 1/(D + 2) (ledger; 18:45)."""
    use('LEDGER')
    return Blueprint(1 / (D + 2))
