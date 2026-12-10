# The framework in standard terms

A reading aid for physicists. It maps the framework's words onto the nearest standard quantity, so the claims can be checked. It does not argue that the two pictures are equivalent. Numbers are what the code in `framework/` computes.

## Names that will mislead you

| In the framework | It is | It is not |
|---|---|---|
| `c` = 0.0917012 | a pure number, k less E | the speed of light |
| `k` = 0.0917517 | a pure number, (1 − √(2/3))/2 | Boltzmann's constant or a wavenumber |
| `E` = 5.0473 × 10⁻⁵ | a pure number, a share of one unit of mass | an energy |
| light | the mass an atom lacks against its parts (the mass defect) | photons |
| neutron | a node of the structure, before it acts | the neutron as a particle with its own mass |
| proton | a node read when the structure acts; x counts them | a separate constituent beside neutrons |
| gravity's part | the product E × pull: the remaining tension at work. It sets the small departures of the lean and the twist | a gravitational prediction |

## Dictionary

| Framework | Standard counterpart |
|---|---|
| x, the nodes read as protons | atomic number Z |
| weight number W | mass number A |
| held turns, extras, W − 2x | neutron excess N − Z |
| a stroke left alone, a half-made cut (odd x) | odd Z |
| an odd number of held turns | N − Z odd |
| the break alone, m_p + m_e = 1837.152671 m_e | the hydrogen-1 atom, 938.783 MeV |
| what leaves, as a share of W breaks alone | mass defect against A hydrogen atoms, divided by A·M(H) |
| light per node against the act (1.00866491606 u) | mass defect against A neutron masses, per nucleon |
| the layer ε₂ = 0.70430 % | 6.612 MeV per nucleon, the same for every atom |
| one join, E + E/2 | 71.07 keV per nucleon, so 71.07 keV × A for the atom |
| ε = 0.35225 %, one more joined | 3.307 MeV per unit of weight |
| the one-stroke rate, 0.0778 % | 0.730 MeV per unit of weight (deuterium) |
| the 9.899 steps a node bears, 1/k − 1 | no counterpart; it sets where a chain is cut, at calcium |
| a place, a cut with two sides | two nodes; an α-like unit is one place (He-4) |
| relations that hold | pair bonds between places, as in a cluster or liquid-drop count |
| the pairing rule (`model.holds`) | which nuclides are stable |

**Binding energy.** With d the share that leaves, the atomic mass is M = A · M(H) · (1 − d). The standard binding energy is B = Z·M(H) + N·m_n − M, so

    B = A · M(H) · d + N · (m_n − M(H)),    m_n − M(H) = 0.782 MeV.

The framework has no neutron mass. The 0.782 MeV per neutron is absorbed in d.

## The three results, in the usual notation

**Fine-structure constant.** k = (1 − √(2/3))/2 is the fraction of the sphere within the angle arccos √(2/3) = 35.26° of a given direction (a spherical cap; the "half rule" is the cap fraction sin²(θ/2)). That angle is the one between a cube's body diagonal and a face diagonal. The loop

    pull = k / (1 + (2/3)/(1 + E)),   E = (c/4π)² / (1 + pull),   c = k − E

is solved by iteration and 1/α = 4π/c = 137.035999198. 4π enters as two full turns (720°).

**Proton to electron.** The "movement" is three amplitudes aᵢ = 1 + r cos(t + 2πi/3) whose squares, normalised, are three shares. With r = √2 this is the form of the Koide relation for the charged leptons, Q = (Σm)/(Σ√m)² = 2/3, in the parametrisation where the phase is close to 2/9 (the framework's "lean" fixes r, its "twist" is the phase). The code's shares are in the ratio 1 : 206.768 : 3477.5, to be compared with m_e : m_μ : m_τ. The framework then sets

    m_p / m_e = 1 / (2 · s_e · (1 + ε)) = 1836.152673,

that is, m_e + m_μ + m_τ = 2 m_p (1 + ε) in standard words, with ε = E / (k − s(5)) and s(n) = (1 − √(n/(n + 2)))/2. The lean is r² = 2(1/L − 1) with L = ½ − 0.2411481·E·pull; the twist is 2/9 − (½ − (2/3)²k)·g/(1 + g)² with g = E·pull, which is 2/9 − 0.45922·g. The 0.2411481 is computed in the code (`constants.not_cohering_by_chance`). The twist's form is a reading adopted on 10 Dec (`movement.twist`): no measured number enters it, but it was found by trying simple expressions against the measured muon and proton ratios. With it m_μ/m_e = 206.7682826 (measured 206.7682827(46)) and m_p/m_e = 1836.152673424, inside the measured 1836.152673426(32).

**Atomic masses.** For the configuration the code builds for (Z, A):

    M(Z, A) = A · M(H) · [ 1 − ε₂ − a(Z) · E · ( 1.5 · n_cuts + Σ_rel (1 + d/(d + 1)) ) ]

- n_cuts: whole cuts (pairs of nodes) in the front part, at most 10;
- the sum runs over the relations that hold: pairs of places 1 to 3 steps apart whose earlier place is at depth d = 1 to 4 from the top of the front part, at most 12 of them;
- a(Z), the arch over the kinds: 1 up to Z = 1/(2k)² = 29.7, and sin(π √Z k) past it, falling to zero at Z = (1/k)² = 118.79. Places more than 9.899 steps behind the front add nothing of their own;
- for one stroke alone (deuterium) ε₂ is replaced by E / (s(1) − s(2));
- two readings adopted on 10 Dec with the measured masses in view, each resting on two nuclides: a nuclide of three or four whole cuts and nothing else (C-12, O-16) releases ε / A more (it closes); one whole cut with a single stroke on it (Li-6, Li-7) releases 2 (ε₂ − E / (s(1) − s(2))) / A less.

Compared with the semi-empirical mass formula: ε₂ plays the part of the volume term, the saturating count of joins that of the surface term, and the arch a(Z) stands where the Coulomb term stands: it is what lowers the binding per nucleon past iron. There is no asymmetry or pairing term, and no shell structure. On the 256 stable nuclides from C-12 to Pb-208 the typical error is 0.007 % of the mass (about 9 MeV), with 254 within 0.02 %. For scale, a textbook five-parameter formula gives 0.005 % on the same nuclides: 0.010 % from C-12 to Zn-70, where the framework gives 0.008 % (about 3 MeV), and 0.002 % from Ga to Pb, where the framework gives 0.007 %.

## Geometry behind the counts

- Places stack as touching spheres, each new one on the last three: the Boerdijk–Coxeter helix (tetrahelix), turning arccos(−2/3) = 131.81° per step, with 3n − 6 contacts among n spheres.
- A relation over m steps holds while 1/(m + 1) exceeds (1 − 1/√3)/2 = 0.2113, so over 1 to 3 steps.
- 7.356° is the gap left when five regular tetrahedra share an edge, 360° − 5·arccos(1/3).

## Residuals, in standard words

- The leftover scatter along an isotope chain is the odd–even staggering of the neutron separation energy (pairing). The framework has a pairing rule for which forms last, but not in the mass.
- C-12 and O-16 are more bound than the bare count gives, by about ε each. They are the 3α and 4α nuclei. `pylons.closes` reads this as the structure closing; with it they come within 0.004 %.
- Li-6, Li-7, Be-9, B-10, B-11 are less bound than the bare count gives. In standard terms they are weakly bound cluster nuclei (α + d, α + t, 2α + n). The lone-stroke reading brings Li-6 and Li-7 within 0.016 %; Be-9, B-10 and B-11 stay 0.05 to 0.10 % off and are open.
- Past calcium every N = Z nuclide is unstable; in the framework a structure with a cut-off part needs at least two joins to last.
- The measured light per unit against the depth of the act is the binding energy per nucleon curve, peaking at iron and nickel. The fall past the peak is carried by the arch: 8.70 MeV per nucleon calculated at Fe-56 (8.79 measured), 7.93 at Pb-208 (7.87 measured). From Z = 51 on the calculated masses run about 0.006 to 0.009 % light.

## What is and is not claimed

- No measured mass is a numeric input to the atoms. The electron mass in u converts units, and the comparisons use measured masses.
- No measured number enters the lepton and proton relations any more, but the small departure of the phase from 2/9 has a form that was found by trying, not derived, and several rules were settled by comparing readings with measured masses. The README lists them.
- The mass formula was worked out on Z ≤ 30. Run unchanged on Ga to Pb it first overbound every nuclide, by up to 0.17 % at Pb-208. The arch a(Z) was then put in (it was already in the author's record, with its end at (1/k)²), and where it applies was chosen with those 190 nuclides in view. There is still no Coulomb term as such.
- The framework as coded has no dynamics: no forces, no time evolution, no cross sections, lifetimes, spins or charges. It gives three kinds of number: 1/α, m_p/m_e and atomic masses, plus a rule for which nuclides are stable.
