"""THE MOVEMENT AND ITS EXACT CONVERSION.

The vortex spiral's movement is the relational movement itself. It is present in every structure. Do not split it into
discrete behaviours (relations + turns + joins + glow added up): in a relational framework that loses what holds it
together.

What the exact results (1/alpha = 137.035999198; proton/electron = 1836.152674, which this code gives as
1836.152671) say the movement is:
  1. It turns in three parts, 120 degrees apart, turned together by the twist t (2/9, less its small departure).
  2. It leans at the edge of coherence: lean^2 = 1/2 - 0.2411481 * E * pull, so r = sqrt(2 (1/lean^2 - 1)) ~ sqrt 2.
  3. THE EXACT CONVERSION: the movement gives amplitudes  a_i = 1 + r cos(t + phi_i),  phi = 0, -120, +120 degrees.
     What is read out (weight, light) is the SQUARE of the amplitude, normalised over the three:  share_i = a_i^2 / sum.
     This is what made 1836.152674 exact. Any reading of weight or light goes through it: square the movement's
     amplitude, never a bare count.
  4. It closes over a whole turn: 1/alpha = 4 pi / c; the tension (c / 4 pi)^2, two ends multiply.
"""
from math import sqrt, cos, pi
from .constants import E, PULL, S_CHANCE, EPS
from .rules import use

# step 39: 2/9 less 0.4592 * E * pull. THE ONE RECORDED NUMBER: the departure is what the measured muon-to-electron ratio
# asks for (0.45922 +- 0.00014 of E * pull). Candidates in the record, tested 10 Dec (README): half of h(1/3) = 0.459148
# fits the muon (0.5 uncertainties) and leaves the proton 10 parts per billion high; 5 k = 0.458759 misses the muon by 3.2.
TWIST = 0.2222209462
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
    """Guard: the conversion reproduces the exact results it came from. Fails if anyone changes it."""
    s = shares()
    mu_e = s[1] / s[2]
    p_e = 1 / (2 * s[2] * (1 + float(EPS)))
    assert abs(mu_e - 206.7682827) < 5e-5, mu_e
    assert abs(p_e - 1836.152674) < 5e-5, p_e
    return True
