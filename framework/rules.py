"""Every rule the code uses is named here, with its row in RULES-COMPLETE.md.

Code that applies a rule calls `use(NAME)`. The run statement then shows which rules a run used,
which it did not, and the exact words of each, read from RULES-COMPLETE.md (never retyped here).
"""
import os, re

HERE = os.path.dirname(os.path.abspath(__file__))
TABLE = os.path.join(HERE, '..', 'RULES-COMPLETE.md')

# name -> (row in RULES-COMPLETE, short label). Labels are pointers only; the words are the row's.
RULES = {
    # mechanics
    'M1_DRAW':          ('R0923', 'M1: each attempt draws u evenly between 0 and 1'),
    'M2_RANGE':         ('R0924', 'M2: the front at depth d has range 1/(d + 1)'),
    'M3_NODE_STAYS':    ('R0925', 'M3: a failed attempt is an instance; the node stays exactly as it was'),
    'M4_FUNNEL':        ('R3397', 'M4: child gets r/(1 + r), parent keeps the rest'),
    'M5_ROUTING':       ('R2186', 'M5: a break lands by equal shares on all nodes and the whole; only the front actualises'),
    'M6_RESTART':       ('R1816', 'M6: a break at a structure with no live front starts a stroke that joins it'),
    'LEDGER':           ('R3398', 'the ledger: fronts 1/2, 1/3 ...; kept 1/6, 1/12 ... sum 1/2'),
    'LOCAL_HALF':       ('R3399', 'local and whole: locally always half; over the structure a distribution'),
    'LOCAL_HALF_A':     ('R3354', 'So for the local node it\'s always half, but for the structure it\'s a distribution'),
    'DEPTH_COUNTS_NOTHING': ('R0975', 'depth ties no count (7 Dec 01:00; RF line 73)'),
    'EXACT_SHARES':     ('R0985', 'at depth d one share of d + 1 coheres; no chance'),
    'FRONT_ONLY':       ('R0864', 'Only the deepest node actualises (2 Dec 18:21)'),
    # the act
    'P17_ACT':          ('R2661', 'P17: twist; energy in the instance, gravity in the structure, rest light'),   # 6 Dec wording; see GRAVITY_INSTANCE (7 Dec) and ENERGY_IS_GRAVITY (10 Dec)
    'P19_ONE_DEPTH':    ('R0043', 'P19: a constellation actualises whole at one depth'),
    'P21_LIMIT':        ('R3076', 'P21: must be able to actualise; cost per actualisation depth'),
    'TENSION':          ('R1541', 'step 22: tension (c/4pi)^2, two ends multiply'),
    'LEVELS':           ('R2039', 'step 24: levels 2/3, k, tension, in the order of the act'),
    'GRAVITY_PART':     ('R1872', 'step 25: gravity part = E x pull'),
    'GRAVITY_INSTANCE': ('R0404', 'gravity belongs to the instance (7 Dec 22:30)'),
    # direction
    'HALF_RULE':        ('R0954', 'step 9: share within angle t is sin^2(t/2)'),
    'THREE_DIRECTIONS': ('R1533', 'step 8: three directions; two turns return'),
    'NOT_COHERING':     ('R0611', 'step 29: (1 - along/sqrt(all))/2; s(n); 0.2411481'),
    # holding and joining
    'JOINT':            ('R1240', 'glossary Joint: holds when it coheres; breaking point = node reach'),
    'CONSTANT_STRENGTH':('R1241', 'glossary: the constant, strength of a joint at its breaking point'),
    'STEP400':          ('R1139', 'step 400: disagreement under r keeps the joint'),
    'COHERENCE_RANGE':  ('R1050', 'alignment is what keeps the hierarchy existing, it\'s coherence range'),
    'JOIN_RULE':        ('R0272', '13:40: depth-weighted mean; deeper moves less; rope; 8pi^2'),
    'P14_JOINING':      ('R1815', 'P14: joining is relaxation; no shared origin: connect only by actualisation'),
    'TWIST_SPLIT':      ('R0308', '17:49: joiner end leaves, host end held, free at dissolve'),
    'ONE_JOIN_ONE_ACT': ('R2806', 'a join is one actualisation, once (7 Dec 20:45)'),
    'OWN_DEPTH':        ('R2051', '18:45: a joiner joins from its own depth D, brings 1/(D + 2)'),
    'JOINER_REGULAR':   ('R0996', '18:44: a joiner is a regular break'),
    'ANY_DEPTH':        ('R2212', '15:08: join at any depth; base leaves -> new base'),
    'FAIL_MIDWAY':      ('R2204', '17:59: a break can resolve anywhere in a chain'),
    'ANY_JOINT_RESOLVES':('R1250', '18:12: any bearing joint can resolve; two structures'),
    'NEW_BASE':         ('R2138', '19:05: joiners become what later joiners rest on'),
    'ORPHAN':           ('R0306', '17:43: an orphan keeps what is below; remaining gradient'),
    'ORPHAN_STABILITY': ('R2142', '20:21: orphans less stable, scaling with depth'),
    'THREE_TYPES':      ('R2367', '8 Dec 07:19: primordial intact, orphans, joiners; orphan can join'),
    'NOTHING_SPECIAL':  ('R4286', '8 Dec 13:30: only breaks in different relations'),
    'EQUILIBRIUM':      ('R1626', 'the relation is always the same, equilibrium (30 Nov)'),
    'NEIGHBOURS':       ('R3229', '0.5 divided by neighbours (step 250)'),
    # limits and counts
    'LADDER_END':       ('R1245', 'step 13a: the ladder ends where reach meets k: 9.899'),
    'MAX_DEPTH_9':      ('R0078', 'We have already counted max depth to 9'),
    'TURN_720':         ('R0297', '16:30: two places per depth in 720 degrees'),
    'K_OF_K':           ('R2102', 'step 37g: a configuration within a configuration'),
    'KIND_WEIGHT':      ('R0131', 'step 37k: mass by node count through depth; light by act depth'),
    'BUBBLES_TOUCH':    ('R3233', 'Bubbles touch (step 251)'),
    'STACKED':          ('R3116', 'stacked bubbles (step 268)'),
    'ABSORBED':         ('R2268', 'It can be absorbed by other structures it can fall back to still coherent substrates'),
    'X_IS_COUNT':       ('R2816', '8 Dec 09:42: x neutrons actualised = x light and energy (CARDS line 16)'),
    # further framework lines
    'WHOLE_ACTUALISES': ('KIM7', 'when the front stops cohering, the whole structure actualises at once'),
    'PROTON_ACTUALISED':('KIM7', 'proton is an actualized neutron ... neutron is the node'),
    'NEUTRON_BLUEPRINT':('KIM7', 'neutrons are not in a atom, they are on the blueprint side'),
    'WEIGHT_ACT_DEPTH': ('KIM7', 'weight = nodes involved in actualising the front; a proton weighs its act\'s depth'),
    'TWO_PER_STEP':     ('KIM7', 'two places per depth (P4; item 68; 720 deg): two neutrons per step'),
    'COHERE_OR_NOT':    ('KIM7', 'the front coheres or not; if it coheres it propagates or joins; direction decides'),
    'PYLON_STRENGTH':   ('KIM7', 'a pylon\'s strength at step s is one share of s + 1; it adds its remaining power at the join'),
    'PER_NODE_WINDOW':  ('KIM7', 'the 9.899 is per node; more than nine steps behind the front leaves'),
    'JOINER_NEUTRONS':  ('KIM7', 'joiners also have 9.899 steps: their own neutrons count'),
    'SHARED_BELOW':     ('KIM7', 'from joint depth down they share their remaining gradient'),
    'MANY_JOINERS':     ('KIM7', 'multiple joiners at any given depth; a joint does not need to be early'),
    'ORPHAN_GOES_ON':   ('KIM7', 'orphaned past 9 steps, the structure goes on and takes joiners at any depth'),
    'MOVEMENT':         ('KIM7', 'the movement: three parts 120 deg apart, twist, lean; shares = squares of amplitudes (exact)'),
    'VOLUME_FOUR':      ('R0612', 'step 37: four make a pyramid, the least volume; volume begins at four (R0315)'),
    'LONE_TURN':        ('KIM7', 'odd x: one turn alone, 0.211325 (LOG 303) under reach 1/(d + 1) (LOG 400): x < 7.46'),
    # 10 Dec
    'ENERGY_IS_GRAVITY':('10DEC', 'author, 10 Dec 17:09: energy = gravity, the remaining tension wanting to resolve'),
    'TWO_ENDS_PRODUCT': ('10DEC', 'record, 8 Dec: the double is the cut\'s two ends and a product; never add ends'),
}

_used = []

def use(name):
    if name not in RULES:
        raise KeyError(f'rule {name} is not in the registry: add it with its row before using it')
    if name not in _used:
        _used.append(name)
    return RULES[name][0]

def used():
    return list(_used)

def reset():
    _used.clear()

_rows = None
def words(row):
    """The exact words of a row of RULES-COMPLETE.md."""
    global _rows
    if _rows is None:
        _rows = {}
        if os.path.exists(TABLE):
            for line in open(TABLE, encoding='utf-8'):
                if line.startswith('| R'):
                    c = line.strip()[1:-1].split(' | ')
                    _rows[c[0].strip()] = c
    c = _rows.get(row)
    return c[1] if c else None


# Where every registered rule lives. Each is one of:
#   ('class', where)       carried by that class code (it calls use(NAME));
#   ('superseded', by)     replaced by a later line;
#   ('missing', what)      not in any class yet: no result may claim it.
PLACEMENT = {
    'M1_DRAW':            ('superseded', 'EXACT_SHARES: no chance, no draws (configurations enumerate every case)'),
    'M3_NODE_STAYS':      ('superseded', '8 Dec: the proton is the actualised neutron; the whole acts at once'),
    'M5_ROUTING':         ('superseded', 'the whole structure actualises, not the front alone'),
    'M6_RESTART':         ('class', 'pylons.Structure.join (a break joins at any live neutron)'),
    'LOCAL_HALF':         ('class', 'pylons.Structure._put (two sides per cut)'),
    'LOCAL_HALF_A':       ('class', 'pylons.Structure._put (two sides per cut)'),
    'DEPTH_COUNTS_NOTHING': ('superseded', 'mass is node count through depth (37k)'),
    'EXACT_SHARES':       ('class', 'configurations.configurations (every case, no chance)'),
    'P21_LIMIT':          ('class', 'pylons.parts (the 9.899 window, per node)'),
    'GRAVITY_INSTANCE':   ('class', 'movement.lean_squared (the gravity part E x pull on the lean)'),
    'ENERGY_IS_GRAVITY':  ('class', 'movement.twist and movement.lean_squared (one amount, E x pull, on both angles)'),
    'TWO_ENDS_PRODUCT':   ('class', 'movement.twist (twist back through the two ends, each with the rest: (2/3)(2/3) k)'),
    'JOINT':              ('class', 'pylons.Structure.relations_held (holds while the load is under the strength)'),
    'CONSTANT_STRENGTH':  ('class', 'pylons.Structure.relations_held'),
    'STEP400':            ('class', 'pylons.Structure.relations_held'),
    'JOINER_REGULAR':     ('class', 'pylons.Pylon (one kind of break)'),
    'FAIL_MIDWAY':        ('missing', 'a break resolving anywhere in a chain: configurations cut only at the 9.899 window'),
    'ANY_JOINT_RESOLVES': ('missing', 'any bearing joint resolving into two structures: configurations cut only at the window'),
    'ORPHAN_STABILITY':   ('missing', 'orphans less stable with depth: not in which forms last'),
    'THREE_TYPES':        ('missing', 'an orphan can join: configurations never let a cut part join again'),
    'NOTHING_SPECIAL':    ('class', 'pylons.check_uniform'),
    'EQUILIBRIUM':        ('class', 'weigh.Weigher.lean_turn_of_node (the same relation at every depth)'),
    'NEIGHBOURS':         ('missing', '0.5 divided by neighbours: not in any share'),
    'MAX_DEPTH_9':        ('class', 'pylons.parts (the 9.899 window)'),
    'K_OF_K':             ('class', 'weigh.Weigher.releases (the layer, one layer out)'),
    'KIND_WEIGHT':        ('class', 'weigh.Weigher.weight_of_nodes'),
    'BUBBLES_TOUCH':      ('class', 'pylons.Structure.relations_held (each new one on the last three)'),
    'STACKED':            ('class', 'pylons.Structure.relations_held (each new one on the last three)'),
    'ABSORBED':           ('missing', 'a structure absorbed by another, falling back to coherent substrates'),
    'PROTON_ACTUALISED':  ('class', 'pylons.Structure.actualise (every neutron read as a proton)'),
    'NEUTRON_BLUEPRINT':  ('class', 'model.Neutron (no weight)'),
}
