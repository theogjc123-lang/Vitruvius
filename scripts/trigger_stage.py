"""Plays the triggers of a scenario without the game.   from trigger_stage import Stage
The clockwork is real: order, looping, timers, variables, AND/OR, areas, who owns what. Nobody walks or fights by himself: the test moves units and kills them, and plays the player.
Rules from the UGC guide on triggers: all triggers from top to bottom once a second; a trigger that does not loop switches itself off; `A B OR C D` means A and (B or C) and D; AND binds more tightly.
What it does not know, it refuses, so that nothing passes unseen."""
from AoE2ScenarioParser.datasets.buildings import BuildingInfo
from AoE2ScenarioParser.datasets.conditions import ConditionId as C
from AoE2ScenarioParser.datasets.effects import EffectId as E
BUILDINGS = {b.ID for b in BuildingInfo}; CIVILIANS = {83, 293}
COMPARE = [lambda a, b: a == b, lambda a, b: a < b, lambda a, b: a > b, lambda a, b: a <= b, lambda a, b: a >= b]
COUNT = [None, lambda a, b: b, lambda a, b: a + b, lambda a, b: a - b, lambda a, b: a * b, lambda a, b: int(a / b)]
SILENT = {E.PLAY_SOUND, E.CHANGE_VIEW, E.CHANGE_COLOR_MOOD, E.CHANGE_OBJECT_NAME, E.CHANGE_OBJECT_STANCE, E.CHANGE_PLAYER_NAME, E.CHANGE_OBJECT_DESCRIPTION, E.ENABLE_DISABLE_OBJECT, E.ENABLE_DISABLE_TECHNOLOGY, E.SET_PLAYER_VISIBILITY, E.DISABLE_OBJECT_DELETION, E.MODIFY_ATTRIBUTE, E.CHANGE_OBJECT_CAPTION}
ORDERS = {E.ATTACK_MOVE, E.TASK_OBJECT, E.PATROL}
def given(v): return v not in (None, -1, [], '')


class Unit:
    def __init__(s, ref, owner, const, x, y): s.ref, s.owner, s.const, s.x, s.y, s.hp, s.alive = ref, int(owner), int(const), x, y, 100, True
    @property
    def type(s): return 2 if s.const in BUILDINGS else 3 if s.const in CIVILIANS else 4


class Stage:
    def __init__(s, scenario, store=None, difficulty=2, dice=lambda: 0):
        s.dice = dice          # answers the condition Chance with a number from 0 to 99
        s.triggers = scenario.trigger_manager.triggers; s.now = 0; s.log = []; s.V = {}; s.names = {v.name: v.variable_id for v in scenario.trigger_manager.variables}; s.winner = s.loser = None; s.store = store if store is not None else {}; s.difficulty = difficulty
        s.on = {t.trigger_id: bool(t.enabled) for t in s.triggers}; s.since = {t.trigger_id: 0 for t in s.triggers}; s.fired = {}
        s.units = [Unit(u.reference_id, u.player, u.unit_const, u.x, u.y) for us in scenario.unit_manager.units for u in us]; s.next = 10 ** 6; s.decisions = {}; s.asked = []; s.timers = {}; s.researched = set(); s.locked = set(); s.stances = {}
        P = scenario.player_manager.players; s.goods = {(int(p.player_id), k): v for p in P[1:] for k, v in ((0, p.food), (1, p.wood), (2, p.stone), (3, p.gold))}; s.defeated = set()

    def __getitem__(s, name): return s.V.get(s.names[name], 0)
    def unit(s, ref): return next(u for u in s.units if u.ref == ref)
    def of(s, player, const=None): return [u for u in s.units if u.alive and u.owner == int(player) and (const is None or u.const == int(const))]
    def said(s, words): return [t for t, _, x in s.log if words in str(x)]
    def kill(s, *units):
        for u in units: u.alive = False

    def pick(s, c, what='object_list'):
        """The living units that the filters of a condition or an effect leave"""
        refs = getattr(c, 'selected_object_ids', None)
        if given(refs): return [u for u in s.units if u.alive and u.ref in (refs if isinstance(refs, list) else [refs])]
        out = [u for u in s.units if u.alive and (not given(c.source_player) or u.owner == c.source_player)]
        if given(getattr(c, what)): out = [u for u in out if u.const == getattr(c, what)]
        elif given(c.object_type): out = [u for u in out if u.type == c.object_type]
        if given(getattr(c, 'object_group', None)): raise NotImplementedError('object_group')
        if given(c.area_x1): out = [u for u in out if c.area_x1 <= u.x < c.area_x2 + 1 and c.area_y1 <= u.y < c.area_y2 + 1]
        most = getattr(c, 'max_units_affected', None); return out[:most] if given(most) and most else out

    def true(s, c, t):
        k = c.condition_type; q = c.quantity
        if k == C.TIMER: r = s.now - s.since[t.trigger_id] >= c.timer
        elif k == C.VARIABLE_VALUE: r = COMPARE[c.comparison](s.V.get(c.variable, 0), q)
        elif k == C.COMPARE_VARIABLES: r = COMPARE[c.comparison](s.V.get(c.variable, 0), s.V.get(c.variable2, 0))
        elif k in (C.OBJECTS_IN_AREA, C.OWN_OBJECTS): r = len(s.pick(c)) >= q
        elif k == C.OWN_FEWER_OBJECTS: r = len(s.pick(c)) <= q
        elif k == C.DESTROY_OBJECT: r = not s.unit(c.unit_object).alive
        elif k == C.BRING_OBJECT_TO_AREA: u = s.unit(c.unit_object); r = u.alive and c.area_x1 <= u.x < c.area_x2 + 1 and c.area_y1 <= u.y < c.area_y2 + 1
        elif k == C.BRING_OBJECT_TO_OBJECT: a, b = s.unit(c.unit_object), s.unit(c.next_object); r = a.alive and b.alive and max(abs(a.x - b.x), abs(a.y - b.y)) < 2
        elif k == C.CAPTURE_OBJECT: u = s.unit(c.unit_object); r = u.alive and u.owner == c.source_player
        elif k == C.OBJECT_HP: r = COMPARE[c.comparison](s.unit(c.unit_object).hp, q)
        elif k == C.ACCUMULATE_ATTRIBUTE: r = s.goods.get((c.source_player, c.attribute), 0) >= q
        elif k == C.RESEARCH_TECHNOLOGY: r = (c.source_player, c.technology) in s.researched
        elif k == C.DECISION_TRIGGERED: r = s.decisions.get(c.decision_id) == c.decision_option
        elif k == C.DISPLAY_TIMER_TRIGGERED: r = c.timer_id in s.timers and s.now >= s.timers[c.timer_id]
        elif k == C.TRIGGER_ACTIVE: r = s.on[c.trigger_id]
        elif k == C.DIFFICULTY_LEVEL: r = s.difficulty == q
        elif k == C.CHANCE: r = s.dice() < q
        elif k == C.PLAYER_DEFEATED: r = c.source_player in s.defeated
        else: raise NotImplementedError(C(k).name)
        return not r if getattr(c, 'inverted', None) in (1, True) else r

    def ready(s, t):
        """All groups must hold. Within a group: OR of ANDs."""
        groups = []; join = None
        for c in t.conditions:
            if c.condition_type in (C.OR, C.AND): join = c.condition_type; continue
            v = s.true(c, t)
            if join == C.OR: groups[-1].append([v])
            elif join == C.AND: groups[-1][-1].append(v)
            else: groups.append([[v]])
            join = None
        return all(any(all(a) for a in g) for g in groups)

    def act(s, e, t):
        k = e.effect_type; told = lambda x: s.log.append((s.now, t.name, x))
        if k == E.CHANGE_VARIABLE: s.V[e.variable] = COUNT[e.operation](s.V.get(e.variable, 0), e.quantity)
        elif k == E.ACTIVATE_TRIGGER:
            if not s.on[e.trigger_id]: s.on[e.trigger_id] = True; s.since[e.trigger_id] = s.now
        elif k == E.DEACTIVATE_TRIGGER: s.on[e.trigger_id] = False
        elif k in (E.SEND_CHAT, E.DISPLAY_INSTRUCTIONS): told(e.message)
        elif k == E.CREATE_OBJECT: s.next += 1; s.units.append(Unit(s.next, e.source_player, e.object_list_unit_id, e.location_x + .5, e.location_y + .5)); told(f'create {e.object_list_unit_id}')
        elif k in (E.KILL_OBJECT, E.REMOVE_OBJECT): hit = s.pick(e, 'object_list_unit_id'); s.kill(*hit); told(f'gone {len(hit)}')
        elif k == E.CHANGE_OWNERSHIP:
            for u in s.pick(e, 'object_list_unit_id'): u.owner = int(e.target_player)
        elif k == E.TELEPORT_OBJECT:
            for u in s.pick(e, 'object_list_unit_id'): u.x, u.y = e.location_x + .5, e.location_y + .5
        elif k in (E.DAMAGE_OBJECT, E.HEAL_OBJECT):
            for u in s.pick(e, 'object_list_unit_id'): u.hp += e.quantity * (1 if k == E.HEAL_OBJECT else -1); u.alive = u.hp > 0
        elif k in ORDERS: hit = s.pick(e, 'object_list_unit_id'); told(f'order {len(hit)}')
        elif k == E.DECLARE_VICTORY:
            if s.winner is None and s.loser is None: s.winner, s.loser = (e.source_player, None) if e.enabled else (None, e.source_player); told('the end')
        elif k == E.MODIFY_RESOURCE: key = (e.source_player, e.tribute_list); s.goods[key] = COUNT[e.operation](s.goods.get(key, 0), e.quantity)
        elif k == E.TRIBUTE: s.goods[e.source_player, e.tribute_list] = s.goods.get((e.source_player, e.tribute_list), 0) - e.quantity; s.goods[e.target_player, e.tribute_list] = s.goods.get((e.target_player, e.tribute_list), 0) + e.quantity
        elif k == E.RESEARCH_TECHNOLOGY: s.researched.add((e.source_player, e.technology))
        elif k in (E.LOCK_GATE, E.UNLOCK_GATE): (s.locked.update if k == E.LOCK_GATE else s.locked.difference_update)(e.selected_object_ids); told('gate')
        elif k == E.CREATE_DECISION: s.asked.append((s.now, e.decision_id, e.message)); told(e.message)
        elif k == E.DISPLAY_TIMER: s.timers[e.timer] = s.now + e.display_time * {0: 5, 1: 60, 2: 1, 3: 1}[e.time_unit]
        elif k == E.CLEAR_TIMER: s.timers.pop(e.timer, None)
        elif k == E.STORE_KEY_VALUE: s.store[e.message] = s.V.get(e.variable, 0)
        elif k == E.LOAD_KEY_VALUE: s.V[e.variable] = s.store.get(e.message, e.quantity)
        elif k == E.CHANGE_DIPLOMACY: s.stances[e.source_player, e.target_player] = e.diplomacy
        elif k == E.COUNT_UNITS_INTO_VARIABLE: s.V[e.variable2] = len([u for u in s.units if u.alive and u.owner == e.source_player and (not given(e.object_list_unit_id) or u.const == e.object_list_unit_id) and (not given(e.area_x1) or e.area_x1 <= u.x < e.area_x2 + 1 and e.area_y1 <= u.y < e.area_y2 + 1)])
        elif k in SILENT: told(E(k).name.lower())
        else: raise NotImplementedError(E(k).name)

    def second(s, n=1, each=lambda s: None):
        for _ in range(n):
            s.now += 1; each(s)
            for t in s.triggers:
                if not s.on[t.trigger_id] or not s.ready(t): continue
                if t.looping: s.since[t.trigger_id] = s.now
                else: s.on[t.trigger_id] = False
                s.fired.setdefault(t.name, []).append(s.now)
                for e in t.effects: s.act(e, t)
            if s.winner is not None or s.loser is not None: break
        return s
