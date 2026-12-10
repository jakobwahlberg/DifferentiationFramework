"""The last small amounts on the lean and the twist, against the muon, the proton and the tau.
Run: `python -m framework.last_amounts`.

Both angles of the movement give by amounts of the size g = E x pull, the remaining tension at work:
  lean^2 = 1/2 - S g              S = 0.2411481, computed (`constants.not_cohering_by_chance`)
  twist  = 2/9 - g/2 + (2/3)^2 k g         a reading adopted 10 Dec (`movement.twist`), nothing measured put in
The measured values are only what the results are set beside.
"""
MUON_ELECTRON = (206.7682827, 0.0000046)            # CODATA 2022
PROTON_ELECTRON = (1836.152673426, 0.000000032)     # CODATA 2022
TAU_MEV = (1776.93, 0.09)                           # Particle Data Group 2025
ELECTRON_MEV = 0.51099895069                        # CODATA 2022


def read(lean2, t):
    from .movement import radius, shares
    from .constants import EPS
    tau, mu, e = shares(radius(lean2), t)
    return mu / e, 1 / (2 * e * (1 + float(EPS))), tau / e * ELECTRON_MEV


def main():
    from . import movement as mv
    from .constants import E, PULL, S_CHANCE
    g = float(E) * PULL
    L = mv.lean_squared()
    print(f'g = E x pull = {g:.10e}    lean^2 = 1/2 - {float(S_CHANCE):.7f} g')
    print(f'{"twist":50} {"departure / g":>13}  {"muon/electron":>22}  {"proton/electron":>30}  {"tau, MeV":>9}')
    rows = [('exactly 2/9, lean exactly 1/2', 0.5, 2 / 9),
            ('exactly 2/9', L, 2 / 9),
            ('short by half of g, nothing returned', L, 2 / 9 - g / 2),
            ('computed: 2/9 - g/2 + (2/3)^2 k g      [used]', L, mv.twist()),
            ('ends read at k and c: (2/9)(k + c)     [set aside]', L, mv.twist('k_and_c')),
            ('next order, twist amount through (1 + g) twice [not used]', L, 2 / 9 - (2 / 9 - mv.twist()) / (1 + g) ** 2),
            ('what the measured muon asks (recorded until 10 Dec)', L, mv.TWIST_RECORDED)]
    for label, lean2, t in rows:
        mu, pe, tau = read(lean2, t)
        print(f'{label:50} {(2 / 9 - t) / g:13.7f}  {mu:.7f} ({(mu - MUON_ELECTRON[0]) / MUON_ELECTRON[1]:+8.2f} unc)  '
              f'{pe:.9f} ({(pe / PROTON_ELECTRON[0] - 1) * 1e9:+9.2f} ppb)  {tau:9.3f}')
    print(f'measured{"":57} {MUON_ELECTRON[0]:.7f} (+-{MUON_ELECTRON[1]:.7f})   {PROTON_ELECTRON[0]:.9f} (+-{PROTON_ELECTRON[1]:.9f})    {TAU_MEV[0]} +- {TAU_MEV[1]}')


if __name__ == '__main__':
    main()
