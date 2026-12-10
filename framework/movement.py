"""THE MOVEMENT AND ITS EXACT CONVERSION.

The vortex spiral's movement is the relational movement itself. It is present in every structure. Do not split it into
discrete behaviours (relations + turns + joins + glow added up): in a relational framework that loses what holds it
together.

What the exact results (1/alpha = 137.035999198; proton/electron = 1836.152673 with nothing measured put in,
1836.152671 with the twist taken from the measured muon) say the movement is:
  1. It turns in three parts, 120 degrees apart, turned together by the twist t (2/9, less its small departure).
  2. It leans at the edge of coherence: lean^2 = 1/2 - 0.2411481 * E * pull, so r = sqrt(2 (1/lean^2 - 1)) ~ sqrt 2.
  3. THE EXACT CONVERSION: the movement gives amplitudes  a_i = 1 + r cos(t + phi_i),  phi = 0, -120, +120 degrees.
     What is read out (weight, light) is the SQUARE of the amplitude, normalised over the three:  share_i = a_i^2 / sum.
     This is what brings proton/electron to nine digits. Any reading of weight or light goes through it: square the movement's
     amplitude, never a bare count.
  4. It closes over a whole turn: 1/alpha = 4 pi / c; the tension (c / 4 pi)^2, two ends multiply.
"""
from math import sqrt, cos, pi
from .constants import K, C, E, PULL, S_CHANCE, EPS
from .rules import use

# The twist the measured muon-to-electron ratio asks for, with the lean below (step 39): 2/9 less 0.45922 +- 0.00014 of
# E * pull. Until 10 Dec this was the one recorded number. Kept for comparison only.
TWIST_RECORDED = 0.2222209462


def twist(ends='rest'):
    """THE TWIST, COMPUTED (10 Dec): 2/9 - g/2 + (2/3)^2 k g, with g = E x pull. Nothing measured goes in.

    What it says happens (README). The act twists by 2/9, the break done to itself. The twist leaves a tension; what
    has not settled is the remaining tension, which wants to resolve: energy and gravity are that one thing (author,
    10 Dec). How strongly it is drawn is the pull, so the amount at work is g = E x pull. Resolving is relaxing, and
    relaxing is un-twisting:
      - the direction, read at one end of a tension that has two, gives up half: g / 2 ("locally always half");
      - the configuration, k, gets twist back through the cut's two ends. The double is a product, never the ends
        added (record, 8 Dec): each end falls with the rest, 2/3, so (2/3) (2/3) k g. The same count gives the twist
        itself: one end with the picked, one with the rest, 1/3 x 2/3 = 2/9;
      - the two ends live with the tension, so this is on the twist and not on the lean (tried on the lean: the muon
        misses by hundreds of uncertainties).
    The same g takes the not-cohering share off the lean (`lean_squared`).

    STANDING: A READING, NOT A DERIVATION. The expression was found on 10 Dec by trying simple ones against what the
    muon and the proton ask (0.459216 +- 0.000143 and 0.4592189 +- 0.0000001 of g; the two agree). In a family of 533
    simple expressions it stands alone; a made-up target gets a hit that close 0.4 % of the time, and the family was
    drawn up afterwards. The reading in the author's statements was put together after the number was seen.
    Result: muon/electron 0.04 uncertainties from measured; proton/electron 1836.1526728 against 1836.152673426(32),
    0.37 parts per billion apart. What is left is of the size of the next order in g (0.92 +- 0.04 of g squared).
    ends='k_and_c' reads the two ends at k and at c, (2/9)(k + c): proton 2.0 parts per billion low. Tried 10 Dec and
    set aside; printed by `python -m framework.last_amounts`."""
    use('ENERGY_IS_GRAVITY'); use('TWO_ENDS_PRODUCT'); use('LOCAL_HALF'); use('GRAVITY_PART')
    g = float(E) * PULL
    back = (2 / 3) ** 2 * float(K) if ends == 'rest' else (2 / 9) * (float(K) + float(C))
    return 2 / 9 - g / 2 + back * g


TWIST = twist()
PHASES = (0.0, -2 * pi / 3, 2 * pi / 3)


def lean_squared():
    use('JOIN_RULE')
    return 0.5 - float(S_CHANCE) * float(E) * PULL


def radius(lean2=None):
    L = lean_squared() if lean2 is None else lean2
    return sqrt(2 * (1 / L - 1))


def amplitudes(r=None, t=TWIST):
    """The movement's three amplitudes, 120 degrees apart, turned by the twist."""
    use('THREE_DIRECTIONS'); use('HALF_RULE')
    r = radius() if r is None else r
    return [1 + r * cos(t + ph) for ph in PHASES]


def shares(r=None, t=TWIST):
    """THE EXACT CONVERSION: what is read out is the square of the amplitude, normalised over the three."""
    use('MOVEMENT')
    a = amplitudes(r, t)
    sq = [x * x for x in a]
    tot = sum(sq)
    return [x / tot for x in sq]


def check_movement():
    """Guard: the conversion stays where it is, beside the measured ratios (CODATA 2022: 206.7682827(46) and
    1836.152673426(32)). Fails if anyone changes it. The measured values are only what it is set beside."""
    s = shares()
    mu_e = s[1] / s[2]
    p_e = 1 / (2 * s[2] * (1 + float(EPS)))
    assert abs(mu_e - 206.7682827) < 1e-5, mu_e
    assert abs(p_e - 1836.152673426) < 1e-5, p_e
    return True
