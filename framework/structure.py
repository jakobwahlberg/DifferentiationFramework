"""Nodes, protons, joints and configurations, the twelve events, and the thread.

THE THREAD. Nothing is lost anywhere: every event, every twist, every move of tension is written to one
append-only Thread, and to the TurnLedger of each tether it passes through. Nothing is ever removed: a node that
is cut off goes with its orphan, keeps its ledger and gets a 'cut' entry; an act leaves its node (M3).
`verify()` checks that every node is traced to the whole (or to the cut that made it an orphan), that every act
put its twist on the node and on the instance, and that every join recorded its twist split and its relaxation.

What the classes enforce besides:
- Blueprint and instance apart (a Node has no weight, energy or light; a Proton has no range).
- Only the deepest node that currently coheres acts (front loaded).
- No count tied to depth (7 Dec 01:00).
- Every event a run uses is logged with what of it was carried.
- No rule hangs on a name: relations are read from the structure (shared origin, bearing, cut).
"""
from enum import Enum
from math import pi
from .rules import use
from .constants import K, C, E, PULL, Blueprint, Instance, funnel, remaining_gradient, range_at
from .aspects import Direction, Tether, Whole


class Event(Enum):
    LANDS = 1; NEW_ON_WHOLE = 2; COHERES = 3; ACTUALISES = 4; CONSTELLATION = 5; LAST_DEPTH = 6
    JOINS = 7; JOINS_A_JOINER = 8; BASE_LEAVES = 9; JOINT_LETS_GO = 10; ORPHAN_JOINS = 11; JOINERS_BEAR = 12

CARRIES = ('direction', 'range_as_alignment', 'tension', 'relaxation_deeper_counts_more',
           'twist_split', 'act_energy_light_gravity', 'exact_shares')


class Thread:
    """Append-only record of everything that happens. Never edited, never shortened. Its history is an immutable
    chain, so a branch copied from it shares everything before the branch point and adds only its own entries."""
    def __init__(self):
        self._head = None          # (entry, previous head) or None
        self._n = 0
        self._next_id = 1
        self.uses = {}
    def __deepcopy__(self, memo):
        t = Thread.__new__(Thread)
        t._head, t._n, t._next_id = self._head, self._n, self._next_id
        t.uses = {k: set(v) for k, v in self.uses.items()}
        memo[id(self)] = t
        return t
    def new_id(self):
        i = self._next_id; self._next_id += 1; return i
    def write(self, kind, **data):
        self._n += 1
        self._head = ((self._n, kind, data), self._head)
    def record(self, ev, *carried):
        for c in carried:
            if c not in CARRIES:
                raise ValueError(f'unknown carried aspect {c}')
        self.uses.setdefault(ev, set()).update(carried)
        self.write('event', event=ev.name, carried=sorted(carried))
    def entries(self, kind=None):
        out, h = [], self._head
        while h is not None:
            e, h = h
            if kind is None or e[1] == kind:
                out.append(e)
        out.reverse()
        return out
    def count(self, kind):
        n, h = 0, self._head
        while h is not None:
            e, h = h
            n += e[1] == kind
        return n
    def report(self):
        lines = []
        for ev in Event:
            if ev in self.uses:
                got = self.uses[ev]
                lines.append(f'{ev.value:>2} {ev.name:<15} used; carried: {", ".join(sorted(got)) or "nothing"}')
                if got and got <= {'exact_shares'}:
                    lines.append("   ! carries only counts/shares: a counting scheme with the framework's names on it")
            else:
                lines.append(f'{ev.value:>2} {ev.name:<15} NOT USED')
        return chr(10).join(lines)
    def unused(self):
        return [ev for ev in Event if ev not in self.uses]

EventLog = Thread   # older name


class Node:
    """The neutron: structure. Depth, reach, direction, phase, tether (with its turn ledger). No weight, energy, light."""
    __slots__ = ('id', 'depth', 'reach', 'kept', 'parent', 'children', 'structure', 'acts', 'coheres',
                 'direction', 'tether', 'phase', 'cut')
    def __init__(self, thread, depth, reach, parent, structure, direction, phase=0.0):
        self.id = thread.new_id()
        self.depth, self.reach, self.parent, self.structure = depth, Blueprint(reach), parent, structure
        self.kept = Blueprint(0.0)
        self.children, self.acts, self.coheres, self.cut = [], 0, True, False
        self.direction, self.phase = direction, phase
        self.tether = Tether(self, parent)
        thread.write('node', node=self.id, depth=depth, reach=float(reach),
                     parent=parent.id if isinstance(parent, Node) else 'whole', phase=phase)
    def __getattr__(self, name):
        if name in ('weight', 'energy', 'light', 'mass'):
            raise AttributeError(f'a node has no {name}: it is a blueprint (P16). Read it from a Proton.')
        raise AttributeError(name)
    def lineage(self):
        out, n = [], self.parent
        while isinstance(n, Node):
            out.append(n); n = n.parent
        return out


class Proton:
    """The actualised part of a neutron. Made in the act; does not stay. Carries the energy and the
    instance's end of the twist; light (1 - k) at the colour of the act's depth. The node stays (M3)."""
    def __init__(self, thread, node, gravity_side):
        use('P17_ACT'); use('M3_NODE_STAYS'); use('TENSION')
        self.id = thread.new_id()
        self.node, self.depth = node, node.depth
        self.energy = Instance(E)
        self.twist_end = Instance(C / (4 * pi))          # each end holds c/4 pi (step 22)
        self.gravity_part = Instance(E * PULL)
        self.gravity_side = gravity_side                 # 'instance' (7 Dec 22:30; 10 Dec: energy = gravity) or 'structure' (P17, 6 Dec wording): choice C5
        self.light = Instance(1 - float(K))
        self.colour_depth = node.depth
        # Weight: the number of nodes involved in actualizing the front: the front and the nodes it
        # hangs from, down to the base it is counted from.
        self.weight = 1 + len(node.lineage())
        thread.write('proton', proton=self.id, node=node.id, depth=node.depth, weight=self.weight, energy=float(E),
                     twist_end=float(self.twist_end), gravity_side=gravity_side)
    @property
    def reach(self):
        raise AttributeError('an instance has no range: nothing can cohere with it (M3)')

Act = Proton   # older name


class Joint:
    """Ties a joiner to the node it landed on. Holds while what it carries is under the reach it hangs from."""
    def __init__(self, thread, host, joiner, D, u, shared_origin):
        self.id = thread.new_id()
        self.host, self.joiner, self.D, self.u = host, joiner, D, Blueprint(u)
        self.d = host.depth
        self.shared_origin = shared_origin
        self.carried = Blueprint(u)
        self.held_end = Instance(0.0)
        self.open = True
        thread.write('joint', joint=self.id, host=host.id, d=self.d, D=D, u=float(u), shared_origin=shared_origin)
    def breaking_point(self):
        use('JOINT'); use('STEP400')
        return self.host.reach
    def holds(self):
        return float(self.carried) < float(self.breaking_point())
    def lets_go_share(self):
        use('EXACT_SHARES'); use('ANY_JOINT_RESOLVES')
        return Blueprint(1 / (self.d + 1))


class Configuration:
    """A break and what it has built. W = node count (neutrons); x = protons (acts).
    Relations are read from the structure, not from a name."""
    def __init__(self, thread=None, own_gradient=0.5, direction=None, origin=None, choices=None):
        use('M2_RANGE'); use('LEDGER')
        self.choices = dict(choices or {})        # undecided points, stated by the run; never defaulted
        self.thread = thread or Thread()
        self.log = self.thread
        self.id = self.thread.new_id()
        self.nodes, self.joints, self.protons = [], [], []
        self.base_bears, self.cut_off = True, False
        self.origin = origin or object()
        self.gradient = Blueprint(own_gradient)
        self.direction = direction or Direction(0, 0, 1)
        self.thread.write('configuration', configuration=self.id, gradient=float(own_gradient))
        self.thread.record(Event.NEW_ON_WHOLE, 'direction', 'exact_shares')
        self.nodes.append(Node(self.thread, 1, own_gradient, Whole, self, self.direction))
        self.own = {self.nodes[0].id}             # nodes made by this break's own cohering (its first break's ladder)

    def need(self, name, options):
        """An undecided point. The run must have stated it; it is never filled in here."""
        if name not in self.choices:
            raise LookupError(f'undecided point "{name}": the run must state one of {options} (and compute every one)')
        v = self.choices[name]
        if v not in options:
            raise ValueError(f'"{name}" = {v!r} is not one of the ways on record {options}')
        self.thread.write('choice', configuration=self.id, name=name, value=v)
        return v

    @property
    def W(self):
        """Weight: The atom itself doesn't have any more weight than the protons involved constructing it. The atom is
        just a configuration of protons. The sum of its protons' weights."""
        return sum(p.weight for p in self.protons)
    @property
    def nodes_count(self): return len(self.nodes)
    @property
    def x(self):
        use('X_IS_COUNT'); return len(self.protons)

    def front(self):
        use('FRONT_ONLY')
        live = [n for n in self.nodes if n.coheres and not n.cut]
        return max(live, key=lambda n: n.depth) if live else None
    def live_front(self):
        """The front, if it can still act. The first break's gradient finishes at its last depth, counted from the base
        (the primordial gradient finishes at 9 actualisation depths, 7 Dec 17:32): when the front, whoever's node it
        is, passes 1/k - 1 from the base, the base leaves (behaviour). A front whose own reach is below k cannot act."""
        f = self.front()
        if f is not None and self.base_bears and float(range_at(f.depth)) < float(K):
            use('LADDER_END'); use('MAX_DEPTH_9')
            self.thread.record(Event.LAST_DEPTH, 'range_as_alignment')
            self.base_leaves()
            f = self.front()
        if f is None or float(f.reach) < float(K):
            use('LADDER_END')
            self.thread.record(Event.LAST_DEPTH, 'range_as_alignment')
            return None
        return f

    def carry_up(self, node, amount, way, event):
        """A tension gradient propagates up the hierarchy of each affected structure (1 Dec). Two forms on record
        (aspects.Relaxation.SPREAD_WAYS): way 0 = one step per level (kept x/(1+x), passed on); way 1 = evenly over
        the links. Every link's share goes on its ledger and on the thread; what reaches the whole is written too."""
        use('JOIN_RULE')
        line = [node] + node.lineage()
        left = float(amount)
        for n in line:
            if way == 0:
                r = float(n.reach)
                kept = left * r / (1 + r)
                left -= kept
            else:
                kept = float(amount) / len(line)
            n.tether.turns.put(event, kept, f'carried up from node {node.id}')
            self.thread.write('carry', node=n.id, amount=kept, from_node=node.id, event=event, way=way)
        self.thread.write('carry_to_whole', amount=left if way == 0 else 0.0, from_node=node.id, event=event)
        return left

    def cohere_at_front(self, share, azimuth=0.0):
        """Event 3: an attempt inside the front's range: a new node one deeper, standing where the attempt pointed
        (a direction with a spread); range r/(1 + r); phase carries on from its parent."""
        f = self.live_front()
        if f is None:
            return None
        if not float(share) < float(f.reach):
            raise ValueError('cohering needs the attempt inside the range')
        child_r, kept = funnel(float(f.reach))
        f.kept = kept
        n = Node(self.thread, f.depth + 1, child_r, f, self, Direction.from_share(f.direction, share, azimuth), f.phase)
        f.children.append(n); self.nodes.append(n)
        if f.id in self.own:
            self.own.add(n.id)
        self.thread.record(Event.COHERES, 'range_as_alignment', 'exact_shares', 'direction')
        return n

    def actualise_at_front(self, share=None, gravity_side='instance'):
        """Event 4: an attempt outside the front's range: the act. Twist on the instance and on the node (P17): the
        instance's end leaves with the proton; the node's end goes on its tether's ledger. The node stays."""
        f = self.live_front()
        if f is None:
            return None
        if share is not None and float(share) < float(f.reach):
            raise ValueError('acting needs the attempt outside the range')
        p = Proton(self.thread, f, gravity_side)
        f.acts += 1
        f.tether.turns.put('act', float(p.twist_end), f'node end of the twist of proton {p.id}')
        self.thread.write('twist', node=f.id, proton=p.id, node_end=float(p.twist_end), instance_end=float(p.twist_end))
        self.protons.append(p)
        self.thread.record(Event.ACTUALISES, 'act_energy_light_gravity', 'range_as_alignment', 'exact_shares',
                           'direction', 'tension')
        return p

    def join(self, other, at_node, u, D, spread_way=0, gravity_side='instance'):
        """Event 7 (8 if at_node is in a joiner, 11 if `other` was cut off): `other` arrives pointing any way with
        disagreement u. Inside the range it meets, it joins; the connection is the act (one, once): a proton, with the
        twist split (joiner's end leaves; host's end held on the host's tether while it bears). Depth-weighted
        relaxation: the host moves u*D/(d + D), carried up its lineage link by link; with no shared origin nothing
        relaxes (P14). The joiner's phase carries on from the host node's (2 Dec, R5)."""
        use('ANY_DEPTH'); use('OWN_DEPTH'); use('JOINER_REGULAR'); use('M1_DRAW'); use('ONE_JOIN_ONE_ACT')
        r = float(at_node.reach)
        if not float(u) < r:
            self.thread.write('no_join', host=at_node.id, u=float(u), reach=r)
            self.thread.record(Event.ACTUALISES, 'direction', 'range_as_alignment', 'act_energy_light_gravity')
            return None
        # Shared origin: every regular break comes from the whole, as the base does; an orphan was cut off, and a
        # joined orphan connects only through actualisation (P14; HOLDING 3B and 3E, M reading of which shares origin).
        shared = not other.cut_off
        j = Joint(self.thread, at_node, other, D, u, shared)
        d = at_node.depth
        p = Proton(self.thread, at_node, gravity_side)
        self.protons.append(p)
        use('TWIST_SPLIT')
        total = 2 * float(p.twist_end)
        leaves = total * d / (d + D) if d + D else total
        held = total - leaves
        j.held_end = Instance(held)
        at_node.tether.turns.put('join_held', held, f'host end of joint {j.id}')
        self.thread.write('twist_split', joint=j.id, leaves=leaves, held=held, proton=p.id)
        if shared:
            host_move = float(u) * D / (d + D) if d + D else 0.0
            j.carried = Blueprint(host_move)
            self.carry_up(at_node, host_move, spread_way, f'relax joint {j.id}')
            self.thread.write('relax', joint=j.id, host_move=host_move, joiner_move=float(u) - host_move)
        else:
            use('P14_JOINING')
            self.thread.write('relax', joint=j.id, host_move=0.0, joiner_move=0.0, note='no shared origin: nothing relaxes')
        # M6: it joins as a child of the node it landed on, so its depths are counted on from there (depth piles up by
        # joining); its phase carries on through the tether (2 Dec R5). Its reach once joined is C11: stated by the run.
        way = self.need('reach_joined', ('range_at_depth', 'gradient_brought'))
        for n in other.nodes:
            n.structure = self
            n.phase = at_node.phase + n.phase
            n.depth = at_node.depth + n.depth
            if way == 'range_at_depth':
                n.reach = range_at(n.depth)
        self.thread.write('joined_nodes', joint=j.id, nodes=[n.id for n in other.nodes], way=way)
        top = other.nodes[0]
        top.parent = at_node
        old = top.tether
        top.tether = Tether(top, at_node)
        top.tether.turns.entries = list(old.turns.entries)          # the ledger goes with it, nothing dropped
        self.thread.write('tether', node=top.id, to=at_node.id, joint=j.id)
        self.nodes.extend(other.nodes); self.protons.extend(other.protons)
        self.joints.append(j)
        in_joiner = any(at_node in jj.joiner.nodes for jj in self.joints if jj is not j)
        ev = Event.ORPHAN_JOINS if other.cut_off else (Event.JOINS_A_JOINER if in_joiner else Event.JOINS)
        self.thread.record(ev, 'direction', 'range_as_alignment', 'relaxation_deeper_counts_more', 'twist_split',
                           'act_energy_light_gravity', 'exact_shares', 'tension')
        return j

    def let_go(self, joint):
        """Event 10: an attempt at the joint does not cohere: it breaks; one structure becomes two. What hung from it
        keeps its nodes, kind and remaining gradient 1/(D + 2): an orphan. The host's held end comes free. Nothing is
        deleted: the nodes go with the orphan, each ledger gets a 'cut' entry."""
        use('ANY_JOINT_RESOLVES'); use('ORPHAN'); use('TWIST_SPLIT')
        joint.open = False
        orphan = joint.joiner
        orphan.cut_off = True
        orphan.gradient = remaining_gradient(joint.D)
        for n in orphan.nodes:
            if n in self.nodes:
                self.nodes.remove(n)
            n.structure = orphan
            n.tether.turns.put('cut', 0.0, f'cut at joint {joint.id}')
        moved = [p for p in self.protons if p.node in orphan.nodes]
        for p in moved:
            self.protons.remove(p)
        orphan.protons = [p for p in orphan.protons if p not in moved] + moved
        top = orphan.nodes[0]
        self.thread.write('cut', joint=joint.id, orphan=orphan.id, top=top.id, was_tethered_to=joint.host.id,
                          freed=float(joint.held_end), gradient=float(orphan.gradient))
        top.parent = Whole                    # the bearing is lost; the trace of where it hung stays on the thread
        top.tether.parent = Whole
        joint.host.tether.turns.put('freed', -float(joint.held_end), f'held end freed at cut of joint {joint.id}')
        self.thread.record(Event.JOINT_LETS_GO, 'twist_split', 'range_as_alignment', 'exact_shares', 'direction')
        return orphan

    def base_leaves(self):
        """Events 9 and 12, as behaviour. The first break's gradient is resolved at its last depth: the scaffolding
        for the joiners is dissolved; if the primordial break leaves, there is a new base. Each joiner already
        there bears what rests on it, with its remaining gradient from where it joined (19:05). The held ends of the
        twist come free at the dissolve (17:49). Joints that no longer hold let go, leaving orphans (event 10).
        Undecided, and so stated by the run: the reach a joiner has once it bears (C11)."""
        use('NEW_BASE'); use('ANY_DEPTH')
        self.base_bears = False
        self.thread.record(Event.BASE_LEAVES, 'range_as_alignment', 'twist_split', 'exact_shares')
        bearing = [j for j in self.joints if j.open and j.host.id in self.own]
        for j in bearing:
            freed = float(j.held_end)
            j.held_end = Instance(0.0)
            j.host.tether.turns.put('freed', -freed, f'dissolve: held end of joint {j.id}')
            self.thread.write('freed_at_dissolve', joint=j.id, amount=freed)
        if bearing:
            way = self.need('reach_after', ('range_at_depth', 'gradient_brought'))
            for j in bearing:
                top = j.joiner.nodes[0] if j.joiner.nodes else None
                if top is None:
                    continue
                new_reach = remaining_gradient(j.D) if way == 'gradient_brought' else Blueprint(0.5)  # depth 1 from the new base
                self.thread.write('bears', node=top.id, joint=j.id, reach_before=float(top.reach), reach=float(new_reach), way=way)
                top.reach = new_reach
                self.own |= {n.id for n in j.joiner.nodes}        # depth now counted from the new base
            self.thread.record(Event.JOINERS_BEAR, 'range_as_alignment', 'exact_shares')
        for j in list(self.joints):
            if j.open and j not in bearing and not j.holds():
                self.thread.write('no_longer_holds', joint=j.id, carried=float(j.carried), reach=float(j.host.reach))
                self.let_go(j)
        return bearing

    def constellation_acts(self, nodes, gravity_side='instance'):
        """Event 5: a constellation actualises whole, at one depth (P19): one act count. Which nodes form one is not
        stated as a rule; the caller must say."""
        use('P19_ONE_DEPTH')
        if len({n.depth for n in nodes}) != 1:
            raise ValueError('a constellation actualises at one depth')
        p = Proton(self.thread, nodes[0], gravity_side)
        for n in nodes:
            n.acts += 1
            n.tether.turns.put('act', float(p.twist_end), f'constellation act, proton {p.id}')
        self.protons.append(p)
        self.thread.write('constellation', proton=p.id, nodes=[n.id for n in nodes], depth=nodes[0].depth)
        self.thread.record(Event.CONSTELLATION, 'act_energy_light_gravity', 'exact_shares', 'tension')
        return p


def relation_of(cfg):
    """Read the configuration's relations off what the events did (aspects.Relation). Never an input."""
    out = []
    if cfg.cut_off:
        out.append(f'orphan (kept gradient {float(cfg.gradient):.4g})')
    elif cfg.base_bears:
        out.append('base intact')
    else:
        out.append('new base')
    for j in cfg.joints:
        if j.open:
            out.append(('joined orphan' if not j.shared_origin else 'joined') + f' at depth {j.d} from own depth {j.D}')
    return out


def verify(thread, configurations):
    """The thread is never lost. Returns the list of breaks in it (empty = whole)."""
    gaps = []
    node_ids = {e[2]['node'] for e in thread.entries('node')}
    for cfg in configurations:
        for n in cfg.nodes:
            if n.id not in node_ids:
                gaps.append(f'node {n.id} has no birth on the thread')
            m, seen = n, set()
            while isinstance(m, Node):
                if m.id in seen:
                    gaps.append(f'node {n.id}: tether loops'); break
                seen.add(m.id); m = m.parent
            if m is not Whole:
                gaps.append(f'node {n.id}: tether does not reach the whole')
    twisted = {t[2].get('proton') for t in thread.entries('twist') + thread.entries('twist_split')}
    for t in thread.entries('constellation'):
        twisted.add(t[2]['proton'])
    for e in thread.entries('proton'):
        if e[2]['proton'] not in twisted:
            gaps.append(f'proton {e[2]["proton"]}: no twist recorded on node and instance')
    for e in thread.entries('joint'):
        jid = e[2]['joint']
        if not any(t[2]['joint'] == jid for t in thread.entries('twist_split')):
            gaps.append(f'joint {jid}: twist split not recorded')
        if not any(t[2]['joint'] == jid for t in thread.entries('relax')):
            gaps.append(f'joint {jid}: relaxation not recorded')
    return gaps
