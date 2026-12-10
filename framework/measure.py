"""The measured side, in the framework's terms.

The yardstick is the act: one act makes the same amount each time. Read from events, that amount is 939.56542194 MeV = 1.00866491606 u (CODATA 2022, R4897; physics
calls it the neutron's mass; here it is the act's amount, not a property of an object).

An atom of weight number W is W acts. What stays is its measured mass M (everything the acts left in place, the
instantiations included). The light is the rest:  light = W x act - M.
No hydrogen, no electron subtracted, no per-act split assumed. Shares are of W acts.
"""
from math import sqrt

ACT_U = 1.00866491606          # u
_E = None


def E():
    global _E
    if _E is None:
        from .constants import E as e
        _E = float(e)
    return _E


def mass(symbol, W):
    import periodictable as pt
    return getattr(pt, symbol)[W].mass


def light(symbol, W):
    """Light of an atom, in u: W acts less what stays."""
    return W * ACT_U - mass(symbol, W)


def light_share(symbol, W):
    """Light as a share of the W acts."""
    return light(symbol, W) / (W * ACT_U)


def light_E(symbol, W):
    """Light as a share of W acts, in units of E."""
    return light_share(symbol, W) / E()


H_U = 1.00782503223          # u: the act alone at depth 1


def light_vs_hydrogen(symbol, W):
    """Light against W acts alone (W hydrogens), in u. The two yardsticks differ by exactly the act alone's own
    light per node: act - m(H) = 16.50 E of an act."""
    return W * H_U - mass(symbol, W)


def check_no_hydrogen():
    import inspect, sys
    src = inspect.getsource(sys.modules[__name__])
    body = src.split('H_U = ')[0]               # the act yardstick part only
    for bad in ('pt.H[', "'H'", 'H-1', 'mH', 'm(H'):
        assert bad not in body.replace("physics calls", ""), f'hydrogen in the yardstick: {bad}'
    assert 'electron' not in body.split('"""', 2)[2], 'no electron subtracted in the code'
    return True


def lack_against_breaks(symbol, W, x, electron_share):
    """Weight an atom lacks against W breaks alone (hydrogen units), with the one-instantiation part taken out:
    1 - m / (W m_H) - (W - x)/W x electron_share."""
    return 1 - mass(symbol, W) / (W * H_U) - (W - x) / W * electron_share


ME_U = 0.000548579909065           # electron mass, u (CODATA 2022)


def mass_in_electrons(symbol, W):
    return mass(symbol, W) / ME_U


def lasting_forms(xmax=30):
    """The lasting forms of the table: [(name, x, W)] with W >= 2x. That leaves out H-1 (the unit) and He-3."""
    import csv, os
    here = os.path.dirname(os.path.abspath(__file__))
    out = []
    for r in csv.DictReader(open(os.path.join(here, '..', 'data',
                                              'stability_order.csv'), encoding='utf-8')):
        if r['status'].startswith('stable'):
            x, W = int(r['kind']), int(r['weight'])
            if x <= xmax and W >= 2 * x:
                out.append((r['atom'], x, W))
    return sorted(out, key=lambda t: (t[1], t[2]))
