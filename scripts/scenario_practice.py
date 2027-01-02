"""More on scenarios: reading triggers, more recipes, painting maps and setting up players with Python.
Writes next_class/scenario_practice_v1.jsonl and its _sources.csv. Run with the Python that has AoE2ScenarioParser: python3 scripts/scenario_practice.py
Every answer is proved: triggers are played on trigger_stage.py, maps and players are written, read back and measured."""
import collections, csv, json, random
from concurrent.futures import ProcessPoolExecutor
from scenario_lessons import ROOT, SOLDIER, Stage, TL, UnitInfo, BuildingInfo, OtherInfo, TechInfo, box, built, editor, imports, many, ok, plural
H = imports; PY = 'With AoE2ScenarioParser; `scenario` is the file you have opened, and you save it under a new name.'
W = {1: 'once', 2: 'twice', 3: 'three times'}
times = lambda n: W.get(n, f'{n} times')
def clock(s): m, r = divmod(s, 60); return f'{s} seconds' if s < 60 else f'{s} seconds, that is {m} minute{"s" if m > 1 else ""}' + (f' and {r} second{"s" if r > 1 else ""}' if r else '')


# ---- reading: what will happen? ----
SAY = ['The gate opens.', 'The bells ring.', 'Smoke over the hills!', 'The king is awake.', 'A rider comes from the north.', 'The bridge is down.', 'The harvest is in.', 'They have crossed the river.']
def chain(r):
    a, b, c = (r.choice([10, 15, 20, 30, 45, 60, 75, 90, 120]) for _ in '123'); x = r.choice(SAY)
    code = H('PlayerId') + f'first = tm.add_trigger("First")\nsecond = tm.add_trigger("Second", enabled=False)\nthird = tm.add_trigger("Third", enabled=False)\n\nfirst.new_condition.timer(timer={a})\nfirst.new_effect.activate_trigger(trigger_id=second.trigger_id)\n\nsecond.new_condition.timer(timer={b})\nsecond.new_effect.activate_trigger(trigger_id=third.trigger_id)\n\nthird.new_condition.timer(timer={c})\nthird.new_effect.send_chat(source_player=PlayerId.ONE, message="{x}")\n'
    def prove(sc): ok(Stage(sc).second(a + b + c + 30).said(x) == [a + b + c])
    return f'When does the message "{x}" appear?', code, f'After {clock(a + b + c)}.\n\nEach timer begins when its trigger is switched on. "First" is done after {a} seconds and wakes "Second", which waits {b} more; then "Third" waits {c}: {a} + {b} + {c} = {a + b + c}.', prove
def asleep(r):
    a, b = r.choice([10, 20, 30, 60]), r.choice([5, 15, 40, 90]); x, y = r.sample(SAY, 2); wake = r.random() < .5
    code = H('PlayerId') + f'early = tm.add_trigger("Early")\nlate = tm.add_trigger("Late", enabled=False)\n\nearly.new_condition.timer(timer={a})\nearly.new_effect.send_chat(source_player=PlayerId.ONE, message="{x}")\n' + ('early.new_effect.activate_trigger(trigger_id=late.trigger_id)\n' if wake else 'early.new_effect.activate_trigger(trigger_id=early.trigger_id)\n' if r.random() < .5 else '') + f'\nlate.new_condition.timer(timer={b})\nlate.new_effect.send_chat(source_player=PlayerId.ONE, message="{y}")\n'
    def prove(sc): g = Stage(sc).second(300); ok(g.said(y) == ([a + b] if wake else []))
    return f'Will "{y}" ever appear, and when?', code, (f'Yes, after {clock(a + b)}. "Late" begins switched off; "Early" wakes it after {a} seconds, and only then do its own {b} seconds begin.' if wake else 'No, never. "Late" begins switched off, and no trigger switches it on. A sleeping trigger does not count, and its timer stands still. Add to "Early" the effect `Activate Trigger` for "Late".'), prove
def tally(r):
    s, k, n = r.choice([5, 10, 15, 20, 30]), r.choice([1, 2, 3, 5]), r.choice([10, 12, 15, 20, 25, 30]); above = r.random() < .5; runs = -(-n // k); t = s * runs; done = t if above else t + 1
    A = f'pay = tm.add_trigger("Pay", looping=True)\npay.new_condition.timer(timer={s})\npay.new_effect.change_variable(variable=points, operation=Operation.ADD, quantity={k})\n'; B = f'end = tm.add_trigger("End")\nend.new_condition.variable_value(variable=points, comparison=Comparison.LARGER_OR_EQUAL, quantity={n})\nend.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)\n'
    code = H('Comparison', 'Operation', 'PlayerId') + 'points = tm.add_variable("POINTS").variable_id\n\n' + (A + '\n' + B if above else B + '\n' + A)
    def prove(sc): g = Stage(sc).second(t + 9); ok(g.winner == 1, g.now == done)
    return 'When does the game end?', code, f'After {clock(done)}.\n\n"Pay" adds {k} every {s} seconds. To reach {n} it must run {runs} times' + (f', for {runs - 1} times give only {k * (runs - 1)}' if k > 1 else '') + f': {runs} x {s} = {t}. ' + ('"End" stands below "Pay" and sees the new number in the same second.' if above else f'"End" stands **above** "Pay", so in second {t} it has already looked, and sees the new number one second later.'), prove
def stop(r):
    s, k = r.choice([10, 15, 20, 30, 45, 60]), r.randint(2, 7); exact = r.random() < .5; t = s * k + (0 if exact else r.choice([3, 5, 7])); above = r.random() < .5; n = k if not exact or above else k - 1
    A = f'wave = tm.add_trigger("Wave", looping=True)\nwave.new_condition.timer(timer={s})\nwave.new_effect.create_object(object_list_unit_id=UnitInfo.SPEARMAN.ID, source_player=PlayerId.TWO, location_x=50, location_y=50)\n'; B = f'halt = tm.add_trigger("Halt")\nhalt.new_condition.timer(timer={t})\n'
    code = H('PlayerId', 'UnitInfo') + (A + '\n' + B if above else B + '\n' + A) + '\nhalt.new_effect.deactivate_trigger(trigger_id=wave.trigger_id)\n'
    def prove(sc): ok(len(Stage(sc).second(t + 5 * s).of(2)) == n)
    return 'How many spearmen appear in all?', code, f'{n}.\n\n"Wave" runs every {s} seconds until "Halt" switches it off after {t}. ' + (f'In second {t} both want to run. ' + ('"Wave" stands above, so its last spearman still comes.' if above else '"Halt" stands above and is quicker, so the last one does not come.') + ' If you do not want to think about such things, let "Halt" come a few seconds later.' if exact else f'That leaves room for {n}: the last one comes at {n * s} seconds.'), prove
LAND = [('a knight', 'KNIGHT'), ('an archer', 'ARCHER'), ('a monk', 'MONK'), ('a king', 'KING')]
def logic(r):
    form = r.choice(['ab', 'a|b', 'a|b c', 'a b|c', 'a|b&c', 'a&b|c']); T = [r.random() < .5 for _ in 'abc']; L = r.sample(LAND, 3); n = 2 if 'c' not in form else 3; there = [l[0] for l, t in zip(L[:n], T) if t]; a, b, c = T
    value = {'ab': a and b, 'a|b': a or b, 'a|b c': (a or b) and c, 'a b|c': a and (b or c), 'a|b&c': a or b and c, 'a&b|c': a and b or c}[form]; N = [l[0].split()[1] for l in L]
    line = lambda l: f'gate.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.{l[1]}.ID, quantity=1, area_x1=30, area_y1=30, area_x2=40, area_y2=40)\n'
    code = H('PlayerId', 'UnitInfo') + 'gate = tm.add_trigger("Gate")\n'; prev = ''
    for ch in form:
        if ch in 'abc': code += line(L['abc'.index(ch)])
        elif ch != ' ': code += 'gate.new_condition.' + ('or_' if ch == '|' else 'and_') + '()\n'
    code += 'gate.new_effect.send_chat(source_player=PlayerId.ONE, message="The gate opens.")\n'
    rule = {'ab': f'{N[0]} and {N[1]}', 'a|b': f'{N[0]} or {N[1]}', 'a|b c': f'({N[0]} or {N[1]}), and in any case the {N[2]}', 'a b|c': f'the {N[0]} in any case, and ({N[1]} or {N[2]})', 'a|b&c': f'{N[0]}, or ({N[1]} and {N[2]}) together', 'a&b|c': f'({N[0]} and {N[1]}) together, or {N[2]}'}[form]
    why = {'ab': 'Without `Or` every condition must be true.', 'a|b': 'The `Or` joins the two: one is enough.', 'a|b c': 'The `Or` joins only its two neighbours. What stands without a joint must always be true.', 'a b|c': 'The `Or` joins only its two neighbours. What stands without a joint must always be true.', 'a|b&c': '`And` binds more tightly than `Or`.', 'a&b|c': '`And` binds more tightly than `Or`.'}[form]
    before = ''.join(f'scenario.unit_manager.add_unit(PlayerId.ONE, UnitInfo.{l[1]}.ID, 35.5, 35.5)\n' for l, t in zip(L[:n], T) if t)
    def prove(sc): ok(bool(Stage(sc).second(3).fired) == value)
    who = 'Nobody stands' if not there else ' and '.join(there).capitalize() + (' stand' if len(there) > 1 else ' stands'); return f'{who} in the area{", nobody else" if there else ""}. Does the gate open?', code, f'{"Yes" if value else "No"}. The trigger asks for: {rule}. {why}', prove, before
def order(r):
    k, t = r.choice([2, 3, 4, 5, 10]), r.choice([10, 20, 30, 60]); first = r.random() < .5; x, y = ('ADD', 'MULTIPLY') if first else ('MULTIPLY', 'ADD'); start = r.choice([0, 1, 4, 6]); f = lambda v, o: v + k if o == 'ADD' else v * 2; want = f(f(start, x), y)
    code = H('Operation') + f'power = tm.add_variable("POWER").variable_id\n\nbegin = tm.add_trigger("Begin")\nbegin.new_effect.change_variable(variable=power, operation=Operation.SET, quantity={start})\n\ngrow = tm.add_trigger("Grow")\ngrow.new_condition.timer(timer={t})\n' + ''.join(f'grow.new_effect.change_variable(variable=power, operation=Operation.{o}, quantity={k if o == "ADD" else 2})\n' for o in (x, y))
    def prove(sc): ok(Stage(sc).second(t + 5)['POWER'] == want)
    return f'What is POWER after {t + 5} seconds?', code, f'{want}. The effects of a trigger run one after the other, from the top: {start}, then {f(start, x)}, then {want}. In the other order it would be {f(f(start, y), x)}.', prove
READ = [chain, asleep, tally, stop, logic, order]


# ---- more recipes: (question, code, lead, note, prove, before) ----
def lives(r):
    n, (x, y), u = r.choice([2, 3, 5]), r.choice([(10, 10), (20, 60), (60, 20)]), r.choice(['KNIGHT', 'CENTURION', 'SCOUT_CAVALRY']); N = u.lower().replace('_', ' ')
    code = H('Comparison', 'Operation', 'PlayerId', 'UnitInfo') + f'lives = tm.add_variable("LIVES").variable_id\n\nbegin = tm.add_trigger("Begin")\nbegin.new_effect.change_variable(variable=lives, operation=Operation.SET, quantity={n})\n\nagain = tm.add_trigger("He returns", looping=True, short_description="Lives: <LIVES>", display_on_screen=True)\nagain.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=UnitInfo.{u}.ID, quantity=0)\nagain.new_condition.variable_value(variable=lives, comparison=Comparison.LARGER, quantity=1)\nagain.new_effect.change_variable(variable=lives, operation=Operation.SUBTRACT, quantity=1)\nagain.new_effect.create_object(object_list_unit_id=UnitInfo.{u}.ID, source_player=PlayerId.ONE, location_x={x}, location_y={y})\n\nover = tm.add_trigger("Over")\nover.new_condition.variable_value(variable=lives, comparison=Comparison.EQUAL, quantity=1)\nover.new_condition.own_fewer_objects(source_player=PlayerId.ONE, object_list=UnitInfo.{u}.ID, quantity=0)\nover.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=False)\n'
    def prove(sc):
        g = Stage(sc)
        for i in range(n): ok(g.loser is None, len(g.second(4).of(1, UnitInfo[u].ID)) == 1); g.kill(*g.of(1))
        g.second(3); ok(g.loser == 1)
    return f'My hero (a {N}) should have {n} lives. When he dies he comes back at the camp, and after the last one it is over.', code, 'The hero who returns is a new unit, so do not watch the old one with `Destroy Object`. Ask instead whether the player has such a unit at all.', f'He must be the only {N} of the player, or his death goes unnoticed.', prove, f'scenario.unit_manager.add_unit(PlayerId.ONE, UnitInfo.{u}.ID, 40.5, 40.5)\n'
def coin(r):
    p = r.choice([25, 50, 60, 75]); a, b = r.sample(['Merchants bring you 200 gold.', 'A storm sinks the grain ships.', 'The oracle smiles.', 'The oracle is silent.', 'Envoys arrive with gifts.'], 2)
    code = H('PlayerId') + f'left = tm.add_trigger("Left")\nright = tm.add_trigger("Right")\n\nleft.new_condition.chance(quantity={p})\nleft.new_effect.deactivate_trigger(trigger_id=right.trigger_id)\nleft.new_effect.send_chat(source_player=PlayerId.ONE, message="{a}")\n\nright.new_effect.deactivate_trigger(trigger_id=left.trigger_id)\nright.new_effect.send_chat(source_player=PlayerId.ONE, message="{b}")\n'
    def prove(sc): x = Stage(sc, dice=lambda: p - 1).second(30); y = Stage(sc, dice=iter([p] + [0] * 99).__next__).second(30); ok(x.said(a) == [1], not x.said(b), y.said(b) == [1], not y.said(a))
    return f'With a chance of {p} percent "{a}" should appear, otherwise "{b}", and only one of them.', code, 'Two triggers, and whichever runs first switches the other off.', '"Left" rolls once. If it fails, "Right" comes in the same second and stops it from rolling again. Without that, "Left" would roll every second and come true sooner or later. "Left" must therefore stand above "Right".', prove, ''
def quests(r):
    P = r.sample([(12, 12), (68, 12), (12, 68), (68, 68), (40, 70)], 3); N = r.sample(['the mill', 'the ford', 'the shrine', 'the quarry', 'the watchtower', 'the harbour'], 3)
    code = H('PlayerId') + 'places = [\n' + ''.join(f'    ("{n}", {x}, {y}),\n' for n, (x, y) in zip(N, P)) + ']\nbefore = None\nfor name, x, y in places:\n    quest = tm.add_trigger(f"Go to {name}", description=f"Go to {name}.", short_description=f"Go to {name}.", enabled=before is None,\n                           display_as_objective=True, display_on_screen=True)\n    quest.new_condition.objects_in_area(source_player=PlayerId.ONE, quantity=1, area_x1=x - 3, area_y1=y - 3, area_x2=x + 3, area_y2=y + 3)\n    if before:\n        before.new_effect.activate_trigger(trigger_id=quest.trigger_id)\n    before = quest\nbefore.new_effect.declare_victory(source_player=PlayerId.ONE, enabled=True)\n'
    def prove(sc):
        g = Stage(sc).second(3); m = g.of(1)[0]
        for i in (2, 1, 0, 1, 2): m.x, m.y = P[i][0] + .5, P[i][1] + .5; g.second(3); ok((g.winner == 1) == (i == 2 and len(g.fired) == 3))
        ok([k[6:] for k in g.fired] == N)
    return f'Three objectives one after the other: first {N[0]}, then {N[1]}, then {N[2]}. The next one should appear only when the one before is done.', code, 'Only the first is switched on. Each one wakes the next, and the last ends the game.', 'A trigger that is switched off shows no objective. That is why the player does not learn too early where he must go.', prove, 'scenario.unit_manager.add_unit(PlayerId.ONE, UnitInfo.SCOUT_CAVALRY.ID, 40.5, 40.5)\n'
def income(r):
    g_, s, (x, y), k = r.choice([20, 30, 50, 100]), r.choice([10, 20, 30, 60]), r.choice([(20, 20), (60, 60), (40, 20)]), r.choice([('gold mine', 'GOLD_STORAGE', 'gold'), ('mill', 'FOOD_STORAGE', 'food'), ('sawmill', 'WOOD_STORAGE', 'wood')]); A = TL.Attribute[k[1]]
    code = H('Attribute', 'ObjectType', 'Operation', 'PlayerId') + f'place = dict({box(x, y, 4)})\nfor player, other in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):\n    pay = tm.add_trigger(f"Income {{player.name}}", looping=True)\n    pay.new_condition.timer(timer={s})\n    pay.new_condition.objects_in_area(source_player=player, object_type=ObjectType.MILITARY, quantity=1, **place)\n    pay.new_condition.objects_in_area(source_player=other, object_type=ObjectType.MILITARY, quantity=1, inverted=True, **place)\n    pay.new_effect.modify_resource(source_player=player, tribute_list=Attribute.{k[1]}, operation=Operation.ADD, quantity={g_})\n'
    def prove(sc):
        g = Stage(sc); g.goods = {(1, A): 0, (2, A): 0}; a, b = g.of(1)[0], g.of(2)[0]; a.x, a.y = x + .5, y + .5; g.second(3 * s); ok(g.goods[1, A] == 3 * g_, g.goods[2, A] == 0); b.x, b.y = x + 1.5, y + .5; g.second(3 * s); ok(g.goods[1, A] == 3 * g_, g.goods[2, A] == 0)
    return f'Whoever holds the old {k[0]} should get {g_} {k[2]} every {s} seconds. If both players have soldiers there, nobody gets anything.', code, 'The same trigger for both players, each with the other as his rival.', f'The timer does not begin anew when the place is taken. Whoever arrives after the {s} seconds are over is paid at once. If that troubles you, count the seconds in a variable.', prove, 'scenario.unit_manager.add_unit(PlayerId.ONE, UnitInfo.SPEARMAN.ID, 5.5, 5.5)\nscenario.unit_manager.add_unit(PlayerId.TWO, UnitInfo.SPEARMAN.ID, 75.5, 75.5)\n'
def boss(r):
    a, b = r.choice([(150, 75), (100, 50), (80, 30), (120, 40)]); u, n = r.choice(SOLDIER), r.choice([3, 4, 6])
    code = H('Comparison', 'PlayerId', 'UnitInfo') + f'boss = next(u for u in scenario.unit_manager.get_player_units(PlayerId.TWO) if u.unit_const == UnitInfo.KNIGHT.ID)\n\nfor limit, words in (({a}, "You are stronger than you look."), ({b}, "To me, my guards! All of you!")):\n    phase = tm.add_trigger(f"Below {{limit}}")\n    phase.new_condition.object_hp(unit_object=boss.reference_id, comparison=Comparison.LESS, quantity=limit)\n    phase.new_effect.send_chat(source_player=PlayerId.ONE, message=words)\n    for i in range({n}):\n        phase.new_effect.create_object(object_list_unit_id=UnitInfo.{u}.ID, source_player=PlayerId.TWO, location_x=48 + i, location_y=36)\n'
    def prove(sc):
        g = Stage(sc); c = lambda: len(g.of(2)) - 1; q = g.of(2)[0]; q.hp = 999; ok(len(g.second(3).of(2)) == 1); q.hp = a - 1; g.second(5); ok(c() == n); q.hp = b - 1; g.second(5); ok(c() == 2 * n)
    return f'My boss should call {n} {plural(u)} when he falls below {a} hit points, and {n} more below {b}.', code, 'Two triggers that watch his hit points. They do not loop, so each help comes once.', f'He needs more than {a} hit points at the start, or the first help stands there at once. Give them to him with `Change Object HP`, or take a hero.', prove, 'scenario.unit_manager.add_unit(PlayerId.TWO, UnitInfo.KNIGHT.ID, 50.5, 40.5)\n'
def race(r):
    n, (x, y), q = r.choice([2, 3, 4, 6, 8]), r.choice([(40, 40), (70, 40), (40, 70)]), r.choice([1, 2, 3])
    code = H('PlayerId') + f'for player in PlayerId.all(exclude_gaia=True)[:{n}]:\n    win = tm.add_trigger(f"Player {{player}} arrives")\n    win.new_condition.objects_in_area(source_player=player, quantity=1, {box(x, y, q)})\n    win.new_effect.declare_victory(source_player=player, enabled=True)\n'
    def prove(sc):
        ok(len(sc.trigger_manager.triggers) == n)
        for p in range(1, n + 1): g = Stage(sc).second(2); u = g.of(p)[0]; u.x, u.y = x + .5, y + .5; g.second(2); ok(g.winner == p)
    return f'{n} players, and whoever first reaches the temple wins. Do I need {n} triggers?', code, f'Yes, one for each player, but you need not write them {times(n)}: a loop does it.', 'If two arrive in the same second, the one with the lower number wins, because his trigger stands higher in the list. All others lose only if the winner has no allies among them; set the teams as you want them.', prove, f'scenario.player_manager.active_players = {n}\nfor p in range(1, {n} + 1): scenario.unit_manager.add_unit(p, UnitInfo.SCOUT_CAVALRY.ID, 5.5, 5.5 + p)\n'
def traitor(r):
    t, name = r.choice([180, 240, 300, 480, 600]), r.choice(['Segestes', 'the duke', 'the prefect', 'your brother'])
    code = H('DiplomacyState', 'PlayerId', 'ObjectType') + f'betray = tm.add_trigger("Betrayal")\nbetray.new_condition.timer(timer={t})\nfor a, b in ((PlayerId.ONE, PlayerId.THREE), (PlayerId.THREE, PlayerId.ONE)):\n    betray.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ENEMY)\nfor a, b in ((PlayerId.TWO, PlayerId.THREE), (PlayerId.THREE, PlayerId.TWO)):\n    betray.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ALLY)\nbetray.new_effect.attack_move(source_player=PlayerId.THREE, object_type=ObjectType.MILITARY, location_x=40, location_y=40)\nbetray.new_effect.send_chat(source_player=PlayerId.ONE, message="Gold weighs more than oaths.")\n'
    def prove(sc): g = Stage(sc).second(t - 1); ok(not g.stances); g.second(); ok(g.stances == {(1, 3): 3, (3, 1): 3, (2, 3): 0, (3, 2): 0})
    return f'After {t} seconds my ally, player 3 ({name}), should betray me and go over to player 2.', code, 'Four changes of stance, for each friendship and each enmity has two directions. Then he attacks.', 'A betrayal hurts only if the ally was worth something before. Let him send the player help once, and give a small sign that an attentive player may notice.', prove, 'scenario.player_manager.active_players = 3\nscenario.unit_manager.add_unit(PlayerId.THREE, UnitInfo.SPEARMAN.ID, 60.5, 40.5)\n'
def door(r):
    (x, y), u = r.choice([(20, 60), (60, 20), (15, 15)]), r.choice([('monk', 'MONK'), ('king', 'KING'), ('scout', 'SCOUT_CAVALRY')])
    code = H('BuildingInfo', 'PlayerId', 'UnitInfo') + f'secret = tm.add_trigger("Secret door")\nsecret.new_condition.objects_in_area(source_player=PlayerId.ONE, object_list=UnitInfo.{u[1]}.ID, quantity=1, {box(x, y, 1)})\nsecret.new_effect.remove_object(source_player=PlayerId.TWO, object_list_unit_id=BuildingInfo.STONE_WALL.ID,\n                                area_x1=39, area_y1=40, area_x2=41, area_y2=40)\nsecret.new_effect.change_view(source_player=PlayerId.ONE, location_x=40, location_y=40, scroll=True, quantity=2)\nsecret.new_effect.send_chat(source_player=PlayerId.ONE, message="Stone grinds on stone.")\n'
    def prove(sc): g = Stage(sc).second(3); w = BuildingInfo.STONE_WALL.ID; ok(len(g.of(2, w)) == 21); m = g.of(1)[0]; m.x, m.y = x + .5, y + .5; g.second(3); ok(len(g.of(2, w)) == 18, not [q for q in g.of(2, w) if 39 <= q.x < 42])
    return f'When my {u[0]} stands on the old stone, a hidden door should open in the wall of player 2.', code, 'The door is a piece of wall three tiles wide that vanishes. `Remove Object` does it without rubble and noise of battle.', 'The area of the effect must cover exactly these three tiles. Mark the stone with something the player can see, a statue or a torch.', prove, f'for i in range(21): scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.STONE_WALL.ID, 30.5 + i, 40.5)\nscenario.unit_manager.add_unit(PlayerId.ONE, UnitInfo.{u[1]}.ID, 5.5, 5.5)\n'
def temple(r):
    h, s, (x, y) = r.choice([2, 5, 10, 15]), r.choice([2, 5, 10]), r.choice([(30, 30), (50, 50), (40, 20)])
    code = H('ObjectType', 'PlayerId') + f'heal = tm.add_trigger("Healing spring", looping=True)\nheal.new_condition.timer(timer={s})\nheal.new_effect.heal_object(source_player=PlayerId.ONE, object_type=ObjectType.MILITARY, quantity={h}, {box(x, y, 3)})\n'
    def prove(sc): g = Stage(sc); a, b = g.of(1); a.x, a.y, a.hp, b.hp = x + .5, y + .5, 10, 10; g.second(4 * s); ok(a.hp == 10 + 4 * h, b.hp == 10)
    return f'Soldiers of player 1 at the spring should be healed by {h} hit points every {s} seconds.', code, 'One looping trigger whose effect reaches only the area around the spring.', 'For a hero who heals everywhere this would be the long way round: change his regeneration rate with `Modify Attribute` instead.', prove, 'for i in (1, 2): scenario.unit_manager.add_unit(PlayerId.ONE, UnitInfo.SPEARMAN.ID, 5.5, 5.5 + i)\n'
def taxes(r):
    (k, v), n, s = r.choice([('GOLD_STORAGE', 'gold'), ('FOOD_STORAGE', 'food'), ('WOOD_STORAGE', 'wood')]), r.choice([50, 100, 150, 200]), r.choice([60, 90, 120, 180]); A = TL.Attribute[k]
    code = H('Attribute', 'DiplomacyState', 'PlayerId') + f'due = tm.add_trigger("Tax day", looping=True)\nwar = tm.add_trigger("He cannot pay", enabled=False)\npay = tm.add_trigger("He pays", enabled=False)\n\ndue.new_condition.timer(timer={s})\ndue.new_effect.activate_trigger(trigger_id=war.trigger_id)\ndue.new_effect.activate_trigger(trigger_id=pay.trigger_id)\n\nwar.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.{k}, quantity={n}, inverted=True)\nwar.new_effect.deactivate_trigger(trigger_id=pay.trigger_id)\nwar.new_effect.deactivate_trigger(trigger_id=due.trigger_id)\nfor a, b in ((PlayerId.ONE, PlayerId.TWO), (PlayerId.TWO, PlayerId.ONE)):\n    war.new_effect.change_diplomacy(source_player=a, target_player=b, diplomacy=DiplomacyState.ENEMY)\n\npay.new_condition.accumulate_attribute(source_player=PlayerId.ONE, attribute=Attribute.{k}, quantity={n})\npay.new_effect.deactivate_trigger(trigger_id=war.trigger_id)\npay.new_effect.tribute(source_player=PlayerId.ONE, target_player=PlayerId.TWO, tribute_list=Attribute.{k}, quantity={n})\n'
    def prove(sc):
        g = Stage(sc); g.goods = {(1, A): 2 * n + 10, (2, A): 0}; g.second(2 * s + 5); ok(g.goods[1, A] == 10, g.goods[2, A] == 2 * n, not g.stances); g.second(s); ok(g.stances == {(1, 2): 3, (2, 1): 3}, g.goods[1, A] == 10); g.goods[1, A] = 999; g.second(2 * s); ok(g.goods[1, A] == 999)
    return f'Every {s} seconds the player must pay {n} {v} to player 2. If he cannot, there is war.', code, 'The first trigger is only a clock. On tax day it wakes the other two: one brings the war, the other pays, and whichever acts puts the other to sleep.', 'Do not put the timer into the two triggers themselves. A timer that has run out stays run out until its trigger acts. So "He cannot pay" would strike one second after the player has given his last coin.', prove, ''
MORE = [lives, coin, quests, income, boss, race, traitor, door, temple, taxes]


# ---- maps with Python: (question, code, answer, prove) ----
WATER = ('WATER_SHALLOW', 'WATER_MEDIUM', 'WATER_DEEP'); M = 'from AoE2ScenarioParser.datasets.terrains import TerrainId\n\nmm = scenario.map_manager\n'
def T(name): from AoE2ScenarioParser.datasets.terrains import TerrainId; return int(TerrainId[name])
def reach(sc, a, b, closed=()):
    """Can one walk from a to b? Water, forest and the units in `closed` are in the way."""
    m = sc.map_manager; n = m.map_size; no = {T(w) for w in WATER} | {i for i in map(int, __import__('AoE2ScenarioParser.datasets.terrains', fromlist=['x']).TerrainId) if 'FOREST' in __import__('AoE2ScenarioParser.datasets.terrains', fromlist=['x']).TerrainId(i).name}; shut = {(int(u.x), int(u.y)) for us in sc.unit_manager.units for u in us if u.unit_const in closed}; seen = {a}; todo = [a]
    while todo:
        x, y = todo.pop()
        for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if p not in seen and 0 <= p[0] < n and 0 <= p[1] < n and m.get_tile(*p).terrain_id not in no and p not in shut: seen.add(p); todo.append(p)
    return b in seen
def count(sc, name): return sum(t.terrain_id == T(name) for t in sc.map_manager.terrain)
def river(r):
    w, n, f = r.choice([4, 5, 6, 8]), r.choice([120, 144, 168]), r.choice([1, 2, 3]); fords = [n * (i + 1) // (f + 1) for i in range(f)]
    code = f'import math\n{M}mm.map_size = {n}\nfords = {fords}\nfor tile in mm.terrain:\n    middle = {n // 2} + 5 * math.sin(tile.x / 12)                 # the river winds a little\n    far = abs(tile.y - middle)\n    if far <= {w / 2:g}:\n        ford = any(abs(tile.x - x) <= 3 for x in fords)\n        tile.terrain_id = TerrainId.SHALLOWS if ford else TerrainId.WATER_SHALLOW\n    elif far <= {w / 2 + 1.5:g}:\n        tile.terrain_id = TerrainId.BEACH\n'
    def prove(sc):
        ok(reach(sc, (5, 5), (5, n - 5)))
        for t in sc.map_manager.terrain:
            if t.terrain_id == T('SHALLOWS'): t.terrain_id = T('WATER_SHALLOW')
        ok(not reach(sc, (5, 5), (5, n - 5)))
    return f'Python script for a winding river through the middle of my scenario map ({n} tiles), with {f} ford{"s" if f > 1 else ""} please.', code, f'The river runs across the whole map, and one can cross it only at {"the ford" if f == 1 else f"the {f} fords"}. `SHALLOWS` is the water through which soldiers can walk.', prove
def lake(r):
    n, R, (x, y) = r.choice([80, 100, 120]), r.choice([8, 10, 14, 18]), r.choice([(40, 40), (45, 35)]); fish = r.choice([4, 6, 8])
    code = f'import math\nfrom AoE2ScenarioParser.datasets.other import OtherInfo\nfrom AoE2ScenarioParser.datasets.players import PlayerId\n{M}for tile in mm.terrain:\n    far = math.hypot(tile.x - {x}, tile.y - {y})\n    if far <= {R}:\n        tile.terrain_id = TerrainId.WATER_SHALLOW\n    elif far <= {R + 1.5}:\n        tile.terrain_id = TerrainId.BEACH\n\nfor i in range({fish}):\n    angle = 2 * math.pi * i / {fish}\n    fish_x, fish_y = {x} + {R // 2} * math.cos(angle), {y} + {R // 2} * math.sin(angle)\n    scenario.unit_manager.add_unit(PlayerId.GAIA, OtherInfo.FISH_PERCH.ID, int(fish_x) + .5, int(fish_y) + .5)\n'
    def prove(sc): F = [u for u in sc.unit_manager.units[0] if u.unit_const == OtherInfo.FISH_PERCH.ID]; ok(len(F) == fish, all(sc.map_manager.get_tile(int(u.x), int(u.y)).terrain_id == T('WATER_SHALLOW') for u in F), abs(count(sc, 'WATER_SHALLOW') - 3.1416 * R * R) < 40)
    return f'I need a round lake at {x}, {y}, {2 * R} tiles across, with a beach and {fish} shoals of fish. With AoE2ScenarioParser.', code, f'Every tile asks how far it is from the middle: up to {R} it is water, a little farther it is beach. The fish stand in a ring halfway to the shore, all of them in the water.', prove, f'scenario.map_manager.map_size = {n}\n'
def border(r):
    n, d, t = r.choice([80, 100, 120, 144]), r.choice([3, 4, 5, 6]), r.choice([('FOREST_PINE', 'pine'), ('FOREST_OAK', 'oak'), ('FOREST_JUNGLE', 'jungle'), ('FOREST_BIRCH', 'birch')])
    code = f'{M}last = mm.map_size - 1\nfor tile in mm.terrain:\n    edge = min(tile.x, tile.y, last - tile.x, last - tile.y)      # how far to the nearest edge\n    if edge < {d}:\n        tile.terrain_id = TerrainId.{t[0]}\n'
    def prove(sc): ok(count(sc, t[0]) == n * n - (n - 2 * d) ** 2)
    return f'How do I put a belt of {t[1]} forest, {d} tiles wide, around my whole scenario map with Python?', code, f'`edge` is the distance to the nearest edge of the map, and whatever is closer than {d} becomes forest. The terrain alone does not plant trees: open the file in the editor once and look whether you want trees standing on it. If so, add them as units in the same loop.', prove, f'scenario.map_manager.map_size = {n}\n'
def hill(r):
    n, h, (x, y), R = r.choice([80, 100, 120]), r.choice([2, 3, 4, 5]), r.choice([(40, 40), (30, 50), (50, 30)]), r.choice([3, 4, 5, 6])
    code = f'mm = scenario.map_manager\nmm.set_elevation({h}, {x - R}, {y - R}, {x + R}, {y + R})\n'
    def prove(sc): m = sc.map_manager; ok(m.get_tile(x, y).elevation == h, all(abs(t.elevation - m.get_tile(a, b).elevation) <= 1 for t in m.terrain for a, b in ((t.x + 1, t.y), (t.x, t.y + 1)) if a < n and b < n))
    return f'How do I raise a hill of height {h} at {x}, {y} with Python? Flat on top.', code, f'The square you name becomes the flat top, {2 * R + 1} tiles on each side, and `set_elevation` builds the slopes around it, one step at a time. Do not set `tile.elevation` by hand for this: that changes one tile and leaves its neighbours as they were, with steps higher than any slope.', prove, f'scenario.map_manager.map_size = {n}\n'
def road(r):
    n = r.choice([80, 100, 120]); a, b = r.choice([((10, 10), (70, 65)), ((10, 60), (70, 15)), ((15, 40), (65, 50))]); k = r.choice([('ROAD', 'paved'), ('ROAD_BROKEN', 'old, broken'), ('DIRT_1', 'dirt')])
    code = f'{M}(x1, y1), (x2, y2) = {a}, {b}\nsteps = max(abs(x2 - x1), abs(y2 - y1))\nfor i in range(steps + 1):\n    x = round(x1 + (x2 - x1) * i / steps)\n    y = round(y1 + (y2 - y1) * i / steps)\n    for dx, dy in ((0, 0), (1, 0), (0, 1), (1, 1)):                # two tiles wide\n        mm.get_tile(x + dx, y + dy).terrain_id = TerrainId.{k[0]}\n'
    def prove(sc):
        on = {(t.x, t.y) for t in sc.map_manager.terrain if t.terrain_id == T(k[0])}; seen = {a}; todo = [a]
        while todo:
            x, y = todo.pop()
            for p in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
                if p in on and p not in seen: seen.add(p); todo.append(p)
        ok(b in seen, seen == on)
    return f'Draw a {k[1]} road from {a[0]}, {a[1]} to {b[0]}, {b[1]} on my scenario map, two tiles wide. Python.', code, 'The script walks from one end to the other in steps of at most one tile, so the road has no gaps.', prove, f'scenario.map_manager.map_size = {n}\n'
def fort(r):
    (x, y), R, g = r.choice([(40, 40), (30, 50), (50, 30)]), r.choice([8, 10, 12, 15]), r.choice([1, 2]); w = r.choice([('STONE_WALL', 'stone wall'), ('PALISADE_WALL', 'palisade')])
    code = f'from AoE2ScenarioParser.datasets.buildings import BuildingInfo\nfrom AoE2ScenarioParser.datasets.players import PlayerId\n\nx, y, r, half = {x}, {y}, {R}, {g}\nring = {{(x + i, y + side) for i in range(-r, r + 1) for side in (-r, r)}} | {{(x + side, y + i) for i in range(-r, r + 1) for side in (-r, r)}}\nopening = {{(x + i, y - r) for i in range(-half, half + 1)}}\nfor tile_x, tile_y in sorted(ring - opening):\n    scenario.unit_manager.add_unit(PlayerId.TWO, BuildingInfo.{w[0]}.ID, tile_x + .5, tile_y + .5)\n'
    def prove(sc):
        W_ = {BuildingInfo[w[0]].ID}; L = [(u.x, u.y) for u in sc.unit_manager.units[2] if u.unit_const in W_]; ok(len(L) == len(set(L)) == 8 * R - (2 * g + 1), reach(sc, (1, 1), (x, y), W_)); [sc.unit_manager.add_unit(2, min(W_), x + i + .5, y - R + .5) for i in range(-g, g + 1)]; ok(not reach(sc, (1, 1), (x, y), W_))
    return f'A square {w[1]} around {x}, {y}, {R} tiles from the middle to each side, for player 2, with an opening of {2 * g + 1} tiles.', code, f'The corners belong to two sides, but a set keeps each tile only once, so no wall stands inside another. The opening is the only way in. Put the gate there in the editor, where you can see which way it turns.', prove
def grove(r):
    n, k, p = r.choice([80, 100, 120]), r.choice([40, 60, 90]), r.choice(['TREE_OAK', 'TREE_A']); s = r.randint(1, 99)
    code = f'import random\nfrom AoE2ScenarioParser.datasets.other import OtherInfo\nfrom AoE2ScenarioParser.datasets.players import PlayerId\n\nmm, um = scenario.map_manager, scenario.unit_manager\nmm.map_size = {n}\ndice = random.Random({s})\ntaken = {{(int(u.x), int(u.y)) for units in um.units for u in units}}\nfree = [(x, y) for x in range(2, {n - 2}) for y in range(2, {n - 2})\n        if (x, y) not in taken and max(abs(x - {n // 2}), abs(y - {n // 2})) > 12]\nfor x, y in dice.sample(free, {k}):\n    um.add_unit(PlayerId.GAIA, OtherInfo.{p}.ID, x + .5, y + .5)\n'
    def prove(sc): L = [(u.x, u.y) for u in sc.unit_manager.units[0]]; ok(len(L) == len(set(L)) == k, all(max(abs(int(a) - n // 2), abs(int(b) - n // 2)) > 12 for a, b in L))
    return f'Scatter {k} single trees over my {n} x {n} scenario, but keep the middle free for the town, and not on top of each other.', code, f'First the script lists all free tiles, then it draws {k} different ones, so no two trees can share a tile. The number in `random.Random({s})` decides the draw: the same number gives the same wood each time, another number another wood.', prove
def island(r):
    n, k = r.choice([120, 144, 168]), r.choice([2, 3, 4]); R = r.choice([16, 18, 20]); C = {2: [(1, 1), (3, 3)], 3: [(1, 1), (3, 1), (2, 3)], 4: [(1, 1), (3, 1), (1, 3), (3, 3)]}[k]; C = [(a * n // 4, b * n // 4) for a, b in C]
    code = f'import math\n{M}mm.map_size = {n}\nislands = {C}\nfor tile in mm.terrain:\n    far = min(math.hypot(tile.x - x, tile.y - y) for x, y in islands)\n    if far <= {R}:\n        tile.terrain_id = TerrainId.GRASS_1\n    elif far <= {R + 2}:\n        tile.terrain_id = TerrainId.BEACH\n    elif far <= {R + 8}:\n        tile.terrain_id = TerrainId.WATER_SHALLOW\n    else:\n        tile.terrain_id = TerrainId.WATER_DEEP\n'
    def prove(sc): ok(all(not reach(sc, C[0], c) for c in C[1:]), all(sc.map_manager.get_tile(*c).terrain_id == T('GRASS_1') for c in C), count(sc, 'WATER_DEEP') > 0)
    return f'{k} round islands for a naval scenario, {n} tiles, one for each player. With Python.', code, f'Each tile asks for the nearest island: land, then beach, then shallow water, then deep. No island touches another, so the players need ships.', prove
MAPS = [river, lake, border, hill, road, fort, grove, island]


# ---- players ----
CIVS = ['ROMANS', 'GOTHS', 'HUNS', 'BYZANTINES', 'PERSIANS', 'VIKINGS', 'FRANKS', 'CELTS', 'MONGOLS', 'BRITONS']; cap = lambda s: s.replace('_', ' ').capitalize()
def civs(r):
    a, b = r.sample(CIVS, 2); age = r.choice(['DARK_AGE', 'FEUDAL_AGE', 'CASTLE_AGE', 'IMPERIAL_AGE']); f = [r.choice([100, 200, 500, 800, 1000, 2000]) for _ in range(4)]
    code = f'from AoE2ScenarioParser.datasets.object_support import Civilization, StartingAge\nfrom AoE2ScenarioParser.datasets.players import PlayerId\n\nplayers = scenario.player_manager.players\nfor number, civilization in ((PlayerId.ONE, Civilization.{a}), (PlayerId.TWO, Civilization.{b})):\n    player = players[number]\n    player.civilization = civilization\n    player.lock_civ = True\n    player.starting_age = StartingAge.{age}\n    player.food, player.wood, player.gold, player.stone = {", ".join(map(str, f))}\n'
    def prove(sc): P = sc.player_manager.players; ok([P[1].civilization.name, P[2].civilization.name] == [a, b], all([p.food, p.wood, p.gold, p.stone] == f and p.starting_age.name == age for p in P[1:3]))
    return f'Scenario: player 1 {cap(a)}, player 2 {cap(b)}, both start in the {age.replace("_", " ").title()} with {f[0]} food, {f[1]} wood, {f[2]} gold and {f[3]} stone. Python code?', code, 'With `lock_civ` nobody can choose another people before the game begins.', prove
def teams(r):
    k = r.choice([2, 3, 4]); code = f'from AoE2ScenarioParser.datasets.trigger_lists import DiplomacyState\n\npm = scenario.player_manager\npm.active_players = {2 * k}\nteams = {[list(range(1, k + 1)), list(range(k + 1, 2 * k + 1))]}\nfor team in teams:\n    for player in team:\n        for other in range(1, {2 * k + 1}):\n            if other != player:\n                stance = DiplomacyState.ALLY if other in team else DiplomacyState.ENEMY\n                pm.players[player].set_player_diplomacy(other, stance)\n'
    def prove(sc): P = sc.player_manager.players; ok(all(P[a].diplomacy[b - 1] == (0 if (a <= k) == (b <= k) else 3) for a in range(1, 2 * k + 1) for b in range(1, 2 * k + 1) if a != b), sc.player_manager.active_players == 2 * k)
    return f'How do I set up {k} against {k} in a scenario with Python? Players {"1 and 2" if k == 2 else f"1 to {k}"} are allies, and so are {"3 and 4" if k == 2 else f"{k + 1} to {2 * k}"}.', code, 'Each player has his own list of stances, so every friendship must be written down twice, once on each side. The loop takes care of that.', prove
def forbid(r):
    U = r.sample([('KNIGHT', 'knights'), ('MANGONEL', 'mangonels'), ('MONK', 'monks'), ('ARCHER', 'archers'), ('BATTERING_RAM', 'battering rams')], 2); b = r.choice([('CASTLE', 'castles'), ('SIEGE_WORKSHOP', 'siege workshops'), ('STONE_WALL', 'stone walls')]); p = r.choice([1, 2])
    code = f'from AoE2ScenarioParser.datasets.buildings import BuildingInfo\nfrom AoE2ScenarioParser.datasets.units import UnitInfo\n\nplayer = scenario.player_manager.players[{p}]\nplayer.disabled_units = [UnitInfo.{U[0][0]}.ID, UnitInfo.{U[1][0]}.ID]\nplayer.disabled_buildings = [BuildingInfo.{b[0]}.ID]\n'
    def prove(sc): P = sc.player_manager.players[p]; ok(sorted(P.disabled_units) == sorted(UnitInfo[u[0]].ID for u in U), P.disabled_buildings == [BuildingInfo[b[0]].ID])
    return f'Player {p} must not be able to train {U[0][1]} and {U[1][1]}, and not build {b[1]}.', code, f'This is the list "Disable Objects" of the editor. It holds from the beginning. If you want to allow something later as a reward, use the effect `Enable/Disable Object` in a trigger.', prove
def texts(r):
    w = r.choice([('Hold the bridge until the sun is high.', 'The bridge fell behind you, and Rome stands.', 'They are across the river.'), ('Bring the king home.', 'The king is home.', 'There is no king any more.'), ('Find out who opened the gate.', 'Now you know, and wish you did not.', 'The traitor got away.')])
    code = f'messages = scenario.message_manager\nmessages.instructions = "{w[0]}"\nmessages.victory = "{w[1]}"\nmessages.loss = "{w[2]}"\nmessages.hints = "Look at the map before you march."\n'
    def prove(sc): m = sc.message_manager; ok((m.instructions, m.victory, m.loss) == w)
    return f'Where do I write the texts with Python: the task "{w[0]}", the words after a victory and after a defeat?', code, 'These are the fields of the Messages tab. The objectives that are ticked off during the game are something else: they come from triggers with "Display as objective".', prove
def camera(r):
    x, y, c = r.randint(15, 65), r.randint(15, 65), r.choice([50, 75, 100, 200])
    code = f'player = scenario.player_manager.players[1]\nplayer.initial_camera_x, player.initial_camera_y = {x}, {y}\nplayer.population_cap = {c}\n'
    def prove(sc): p = sc.player_manager.players[1]; ok((p.initial_camera_x, p.initial_camera_y, p.population_cap) == (x, y, c))
    return f'My scenario should begin with the camera at {x}, {y} and a population limit of {c} for player 1.', code, 'Point the camera at what matters in the first ten seconds, not at the middle of the map.', prove
PEOPLE = [civs, teams, forbid, texts, camera]


def make(job):
    kind, name, n = job; out = []; f = globals()[name]; rng = random.Random('practice' + name); seen = set()
    for _ in range(400):
        x = f(rng); q, code = x[0], x[1]
        if code in seen or q in [o[0] for o in out]:
            if kind != 'reading' or code in seen: continue
        seen.add(code)
        if kind == 'reading':
            sc = built(code, x[4] if len(x) > 4 else ''); x[3](sc); show = f'```python\n{code.strip()}\n```' if len(out) % 2 else editor(sc); out.append((f'{q}\n\n{show}' if rng.random() < .6 else f'{show}\n\n{q}', x[2]))
        elif kind == 'recipe':
            sc = built(code, x[5]); x[4](sc); out.append((q + ('' if len(out) % 2 == 0 else rng.choice([' In Python, please.', ' I work with AoE2ScenarioParser.'])), f'{x[2]}\n\n{editor(sc)}\n\n{x[3]}' if len(out) % 2 == 0 else f'{x[2]}\n\n```python\n{code.strip()}\n```\n\n{x[3]}'))
        else: sc = built(code, x[4] if len(x) > 4 else ''); x[3](sc); out.append((q, f'```python\n{code.strip()}\n```\n\n{x[2]} {PY}'))
        if len(out) == n: break
    return [(q, a, f'{kind}: {name}') for q, a in out]
JOBS = [('reading', f.__name__, 24) for f in READ] + [('recipe', f.__name__, 9) for f in MORE] + [('map', f.__name__, 9) for f in MAPS] + [('players', f.__name__, 9) for f in PEOPLE]


if __name__ == '__main__':
    with ProcessPoolExecutor(4) as pool: R = [x for part in pool.map(make, JOBS) for x in part]
    random.Random(5).shuffle(R); turn = lambda role, t: {'role': role, 'parts': [{'text': t}]}
    (ROOT / 'next_class/scenario_practice_v1.jsonl').write_text(''.join(json.dumps({'contents': [turn('user', q), turn('model', a)]}, ensure_ascii=False) + '\n' for q, a, _ in R), encoding='utf-8')
    with (ROOT / 'next_class/scenario_practice_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'kind', 'source']); w.writerows([i, k, 'our own; facts from ugc.aoe2.rocks and the AoE2ScenarioParser library'] for i, (_, _, k) in enumerate(R, 1))
    print(len(R), 'lessons; the longest', max(len(q) + len(a) for q, a, _ in R), 'characters', dict(collections.Counter(k for *_, k in R)))
