"""Whole AIs (.per) from a plan: one clean file, in a fixed order, every order asked for with its can- first. build(plan) gives [(part title, code)], text(plan) the file.
The plans are written by hand in course_words.py. Strategic numbers and habits: scripts/ai_facts.txt (AI Reference); the order of the parts follows BearTheGreat's Training AIs, the code is ours."""
import re
AGE = ['dark-age', 'feudal-age', 'castle-age', 'imperial-age']
BIG = ['feudal', 'castle', 'imperial']
HOME = {'militiaman-line': 'barracks', 'spearman-line': 'barracks', 'eagle-warrior-line': 'barracks', 'archer-line': 'archery-range', 'skirmisher-line': 'archery-range', 'cavalry-archer-line': 'archery-range', 'hand-cannoneer': 'archery-range', 'scout-cavalry-line': 'stable', 'knight-line': 'stable', 'camel-line': 'stable',
        'battle-elephant-line': 'stable', 'steppe-lancer-line': 'stable', 'battering-ram-line': 'siege-workshop', 'mangonel-line': 'siege-workshop', 'scorpion-line': 'siege-workshop', 'monk': 'monastery', 'my-unique-unit-line': 'castle', 'trebuchet': 'castle', 'petard': 'castle', 'bombard-cannon-line': 'siege-workshop'}
def rule(when, then): return '(defrule\n' + '\n'.join('\t' + w for w in when) + '\n=>\n' + '\n'.join('\t' + t for t in then) + '\n)'
def sn(**k): return [f'(set-strategic-number sn-{a.replace("_", "-")} {b})' for a, b in k.items()]
def either(xs): return xs[0] if len(xs) == 1 else f'(or {xs[0]} {either(xs[1:])})' if len(xs) == 2 else f'(or\n\t\t{xs[0]}\n\t\t' + either(xs[1:]).replace('\n', '\n\t') + '\n\t)'
def at(age): return '(current-age == dark-age)' if age == 0 else f'(current-age >= {AGE[age]})'
def only(age): return f'(current-age == {AGE[age]})' if age < 3 else '(current-age >= imperial-age)'


def build(p):
    """A plan: name, motto; hands (villagers wanted before each age, and the last limit); gather {age: (food, wood, gold, stone)}; put [(building, age, how many)]; army [(unit, age, limit)]; techs [(tech, age)];
    march (soldiers, first second, seconds between, soldiers left when they turn home) or None; says {greet, march, home, feudal, castle, imperial, yield}; and wishes: counter, market, centers, towers, wonder, forward, last (the last age he wants), wait (soldiers he wants before he saves for the next age, by age; after eight minutes he goes on without them, or a raider who keeps losing men would wait forever)"""
    last = p.get('last', 3); march = p.get('march'); says = p['says']; parts = []; goals = ['gl-saving'] + (['gl-foe', 'gl-marching'] if march else []); timers = ['t-march'] if march else []
    C = [f'(defconst {g} {101 + i})' for i, g in enumerate(goals)] + [f'(defconst {t} {i + 1})' for i, t in enumerate(timers)]
    names = [(f'hands-{"dark feudal castle imperial".split()[i]}', h, t) for i, (h, t) in enumerate(zip(p['hands'], ['villagers before he saves for the Feudal Age', 'villagers before he saves for the Castle Age', 'villagers before he saves for the Imperial Age', 'the most villagers he ever wants']))]
    if last < 3: names[last] = (names[last][0], names[last][1], 'the most villagers he ever wants')
    names = names[:last + 1]
    if march: names += [('host', march[0], 'soldiers he wants before he marches'), ('first-march', march[1], 'seconds before the first march'), ('next-march', march[2], 'seconds between two marches'), ('too-few', march[3], 'with fewer soldiers than this he turns home')]
    parts.append(('names', 'Every name and number. Change them here and nowhere else.', '\n'.join(C) + '\n' + '\n'.join(f'(defconst {n} {v})'.ljust(32) + f'; {t}' for n, v, t in names)))
    first = [rule(['(true)'], ['(set-strategic-number sn-do-not-scale-for-difficulty-level 1)'] + sn(cap_civilian_builders=200, cap_civilian_explorers=0, percent_civilian_explorers=0, initial_exploration_required=0, total_number_explorers=1, number_explore_groups=1, enable_boar_hunting=1, minimum_number_hunters=2, maximum_town_size=p.get('town', 24), camp_max_distance=30, mill_max_distance=25) + ['(disable-self)']),
             rule(['(true)'], sn(maximum_food_drop_distance=20, maximum_wood_drop_distance=20, maximum_gold_drop_distance=20, maximum_stone_drop_distance=20, maximum_hunt_drop_distance=30, dropsite_separation_distance=3, percent_enemy_sighted_response=100, enemy_sighted_response_distance=p.get('watch', 30), number_attack_groups=0) + ['(disable-self)']),
             rule(['(true)'], (['(set-goal gl-marching 0)', '(enable-timer t-march first-march)'] if march else []) + [f'(chat-to-all "{says["greet"]}")', '(disable-self)'])]
    parts.append(('start', 'Said once, in the first moment.', '\n'.join(first)))
    eco = []
    for a in range(last + 1):
        f = p['gather'].get(a)
        if f: assert sum(f) == 100, (p['name'], f); eco.append(rule([only(a) if a < last else at(a) if a else '(true)'], sn(food_gatherer_percentage=f[0], wood_gatherer_percentage=f[1], gold_gatherer_percentage=f[2], stone_gatherer_percentage=f[3])))
    parts.append(('gatherers', 'Who gathers what. The four numbers of a rule make 100.', '\n'.join(eco)))
    grow = [rule([only(a) if a < last else at(a) if a else '(true)', f'(unit-type-count-total villager < {names[a][0]})', '(can-train villager)'], ['(train villager)']) for a in range(last + 1)]
    grow.append(rule(['(housing-headroom < 5)', '(population-headroom > 0)', '(can-build house)'], ['(build house)'])); grow.append(rule(['(building-type-count-total town-center < 1)', '(can-build town-center)'], ['(build town-center)']))
    parts.append(('growth', 'Villagers and roofs come before everything else.', '\n'.join(grow)))
    wait = p.get('wait', {}); ages = [rule(['(true)'], ['(set-goal gl-saving 0)'])]
    ages += [rule([only(a), f'(unit-type-count villager >= {names[a][0]})'] + ([f'(or (military-population >= {wait[a]}) (current-age-time > 480))'] if a in wait else []) + ['(not (town-under-attack))'], ['(set-goal gl-saving 1)']) for a in range(last)]
    for a in range(last): ages.append(rule([f'(unit-type-count villager >= {names[a][0]})'] + ([f'(or (military-population >= {wait[a]}) (current-age-time > 480))'] if a in wait else []) + [f'(can-research {BIG[a]}-age)'], [f'(research {BIG[a]}-age)', f'(chat-to-allies "{says[BIG[a]]}")']))
    parts.append(('ages', 'One step at a time. While gl-saving is 1, soldiers and lesser things wait.', '\n'.join(ages)) if last else ('ages', 'He stays in this age, so nothing is ever saved.', ages[0]))
    put = [rule(['(building-type-count-total lumber-camp < 1)', '(resource-found wood)', '(can-build lumber-camp)'], ['(build lumber-camp)']), rule(['(building-type-count-total mill < 1)', '(unit-type-count-total villager >= 8)', '(can-build mill)'], ['(build mill)']),
           rule([at(1) if p['gather'][0][2] == 0 else '(unit-type-count-total villager >= 12)', '(building-type-count-total mining-camp < 1)', '(resource-found gold)', '(can-build mining-camp)'], ['(build mining-camp)']), rule(['(building-type-count-total lumber-camp < 4)', '(dropsite-min-distance wood > 5)', '(dropsite-min-distance wood < 200)', '(can-build lumber-camp)'], ['(build lumber-camp)'])]
    if last: put.append(rule([at(1), '(building-type-count-total mining-camp < 4)', '(dropsite-min-distance gold > 5)', '(dropsite-min-distance gold < 200)', '(can-build mining-camp)'], ['(build mining-camp)']))
    parts.append(('camps', 'The first of each at once, and new ones when the walk grows long. 255 would mean: none to be found.', '\n'.join(put)))
    farms = p.get('farms', (8, 16, 30, 40)); f = [rule(([at(a)] if a else ['(sheep-and-forage-too-far)']) + [f'(building-type-count-total farm < {farms[a]})', '(idle-farm-count < 1)', '(can-build farm)'], ['(build farm)']) for a in range(last + 1)]
    parts.append(('farms', 'A few at a time, never while one lies idle.', '\n'.join(f)))
    b = []
    for n, a, c, *more in p['put']: b.append(rule([at(a)] * (a > 0) + list(more) + ['(unit-type-count-total villager >= 18)'] * (a == 0 and not more) + [f'(building-type-count-total {n} < {c})', f'(can-build {n})'], [f'(build {n})']))
    if p.get('centers'): b.append(rule([at(2), f'(building-type-count-total town-center < {p["centers"]})', '(stone-amount >= 100)', '(can-build town-center)'], ['(build town-center)']))
    if p.get('towers'): b.append(rule([at(1), f'(building-type-count-total tower-class < {p["towers"]})', '(can-build watch-tower)'], ['(build watch-tower)']))
    if p.get('forward'): b.append(rule([at(p['forward'][1]), '(goal gl-marching 1)', f'(building-type-count-total {p["forward"][0]} < {p["forward"][2]})', f'(can-build {p["forward"][0]})'], [f'(build-forward {p["forward"][0]})']))
    if p.get('wonder'): b.append(rule([at(3), '(building-type-count-total wonder < 1)', '(can-build wonder)'], ['(build wonder)', f'(chat-to-all "{says["wonder"]}")']))
    parts.append(('buildings', 'Each building asks for its age, its limit and its price.', '\n'.join(b)))
    free = either(['(goal gl-saving 0)', '(town-under-attack)']); s = []
    for n, a, c in p['army']: s.append(rule([at(a)] * (a > 0) + ([free] if last else []) + ['(building-type-count barracks >= 1)'] * 0 + [f'(unit-type-count-total {n} < {c})', f'(can-train {n})'], [f'(train {n})']))
    if p.get('counter'):
        horse, bows = (either([f'(players-unit-type-count any-enemy {l} > 2)' for l in ls]) for ls in (['scout-cavalry-line', 'knight-line', 'camel-line'], ['archer-line', 'cavalry-archer-line']))
        s += [rule([at(1), horse, f'(unit-type-count-total spearman-line < {p["counter"]})', '(can-train spearman-line)'], ['(train spearman-line)']), rule([at(1), bows, f'(unit-type-count-total skirmisher-line < {p["counter"]})', '(can-train skirmisher-line)'], ['(train skirmisher-line)'])]
    if s: parts.append(('army', 'Soldiers, the most wanted first.' + (' While he saves they wait, unless the town is under attack.' if last else ''), '\n'.join(s)))
    t = [rule([at(a)] * (a > 0) + (['(unit-type-count-total villager >= hands-dark)'] if n == 'ri-loom' else ['(goal gl-saving 0)'] if last else []) + [f'(can-research {n})'], [f'(research {n})']) for n, a in p['techs']]
    parts.append(('learning', 'Better tools and arms, when nothing larger is being saved for.', '\n'.join(t)))
    if p.get('market'): parts.append(('market', 'The market turns what is too much into what is missing.', '\n'.join([rule([f'({k}-amount > {p["market"]})', '(gold-amount < 400)', f'(can-sell-commodity {k})'], [f'(sell-commodity {k})']) for k in ('wood', 'food')] + [rule(['(gold-amount > 1500)', '(food-amount < 300)', '(can-buy-commodity food)'], ['(buy-commodity food)'])])))
    if march: parts.append(('war', 'One enemy at a time, the nearest first. He goes with enough men, and comes home with too few.', '\n'.join([rule(['(strategic-number sn-target-player-number < 1)'], ['(up-find-player enemy find-closest gl-foe)', '(up-modify-sn sn-target-player-number g:= gl-foe)']), rule(['(strategic-number sn-target-player-number >= 1)', '(not (player-in-game target-player))'], ['(set-strategic-number sn-target-player-number 0)']),
        rule(['(timer-triggered t-march)', '(military-population >= host)', '(strategic-number sn-target-player-number >= 1)', '(not (town-under-attack))'], sn(percent_attack_soldiers=p.get('share', 90)) + ['(attack-now)', '(set-goal gl-marching 1)', '(enable-timer t-march next-march)', f'(chat-to-allies "{says["march"]}")']),
        rule(['(goal gl-marching 1)', '(military-population < too-few)'], ['(up-reset-attack-now)', '(up-retreat-now)', '(set-goal gl-marching 0)', f'(chat-to-allies "{says["home"]}")'])])))
    parts.append(('the end', 'With no home and no hands left, he yields.', rule(['(building-type-count-total town-center == 0)', '(civilian-population == 0)', '(military-population < 3)', '(game-time > 60)'], [f'(chat-to-all "{says["yield"]}")', '(resign)', '(disable-self)'])))
    return parts


LINE = '; ' + '-' * 60
def join(parts, p): return f'; {p["name"]}: {p["motto"]}\n; Vitruvio Factum\n\n' + '\n\n'.join(f'{LINE}\n; {i}. {t.capitalize()}. {say}\n{LINE}\n{c}' for i, (t, say, c) in enumerate(parts, 1)) + '\n'
def text(p): return join(build(p), p)
