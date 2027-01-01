"""A practice stage for whole AIs (.per): a plain economy with the real costs, ages, buildings and training times of DE, on which a script must live for an hour.

    python3 scripts/ai_stage.py file.per

It is not the game. No map, no fighting, one rough gathering speed for all. It answers only this: does the script grow, house its people, reach its ages, raise its army and march,
and which of its rules never have their turn. Costs and times: knowledge/game/data.json; where and when a thing is made: knowledge/units/objects.csv, knowledge/technologies/technologies.csv."""
import csv, functools, json, re, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent; sys.path[:0] = [str(ROOT / 'scripts')]
import check_per as P, run_per
# line: the first unit of it, by its id in the game
LINES = {'villager': 83, 'militiaman-line': 74, 'spearman-line': 93, 'archer-line': 4, 'skirmisher-line': 7, 'scout-cavalry-line': 448, 'knight-line': 38, 'camel-line': 329, 'battering-ram-line': 35, 'mangonel-line': 280, 'scorpion-line': 279,
         'cavalry-archer-line': 39, 'monk': 125, 'trebuchet': 331, 'battle-elephant-line': 1132, 'steppe-lancer-line': 1370, 'eagle-warrior-line': 751, 'hand-cannoneer': 5, 'bombard-cannon-line': 36, 'petard': 440, 'longbowman-line': 8}
BUILDINGS = {'house': 70, 'mill': 68, 'lumber-camp': 562, 'mining-camp': 584, 'barracks': 12, 'archery-range': 87, 'stable': 101, 'blacksmith': 103, 'market': 84, 'siege-workshop': 49, 'monastery': 104, 'university': 209, 'castle': 82, 'town-center': 109, 'farm': 50, 'watch-tower': 79, 'wonder': 276}
NEEDS = {'archery-range': 'barracks', 'stable': 'barracks', 'market': 'mill', 'farm': 'mill', 'siege-workshop': 'blacksmith'}
AGES = {'feudal-age': 1, 'castle-age': 2, 'imperial-age': 3}
AFTER = {'ri-heavy-plow': 'ri-horse-collar', 'ri-crop-rotation': 'ri-heavy-plow', 'ri-bow-saw': 'ri-double-bit-axe', 'ri-two-man-saw': 'ri-bow-saw', 'ri-hand-cart': 'ri-wheel-barrow', 'ri-gold-shaft-mining': 'ri-gold-mining', 'ri-long-swordsman': 'ri-man-at-arms', 'ri-two-handed-swordsman': 'ri-long-swordsman', 'ri-champion': 'ri-two-handed-swordsman',
         'ri-halberdier': 'ri-pikeman', 'ri-arbalest': 'ri-crossbow', 'ri-paladin': 'ri-cavalier', 'ri-hussar': 'ri-light-cavalry', 'ri-siege-ram': 'ri-capped-ram', 'ri-siege-onager': 'ri-onager', 'ri-bodkin-arrow': 'ri-fletching', 'ri-bracer': 'ri-bodkin-arrow', 'ri-iron-casting': 'ri-forging', 'ri-blast-furnace': 'ri-iron-casting', 'ri-chain-mail': 'ri-scale-mail', 'ri-plate-mail': 'ri-chain-mail',
         'ri-chain-barding': 'ri-scale-barding', 'ri-plate-barding': 'ri-chain-barding', 'ri-leather-archer-armor': 'ri-padded-archer-armor', 'ri-ring-archer-armor': 'ri-leather-archer-armor', 'ri-keep': 'ri-guard-tower'}


@functools.cache
def book():
    """name -> (kind, where it is made, age 0 to 3, cost, seconds)"""
    data = json.loads((ROOT / 'knowledge/game/data.json').read_text(encoding='utf-8'))['data']; read = lambda f: [r for r in csv.DictReader((ROOT / f).open(encoding='utf-8')) if r['game_mode'] == 'standard' and 'DE' in r['versions']]
    where = {int(r['id']): (r['building'].split('/')[0].strip().lower().replace(' ', '-'), int(r['age'][0]) - 1 if r['age'][:1].isdigit() else 0) for r in read('knowledge/units/objects.csv')}
    bill = lambda x: {k.lower(): v for k, v in x['Cost'].items()}; out = {}
    for n, i in LINES.items(): u = data['units'][str({35: 1258}.get(i, i))]; out[n] = ('unit', 'town-center' if n == 'villager' else where[i][0], where[i][1], bill(u), u['TrainTime'])
    out['my-unique-unit-line'] = ('unit', 'castle', *out['longbowman-line'][2:])
    for n, i in BUILDINGS.items(): b = data['buildings'][str(i)]; out[n] = ('building', '', where[i][1], bill(b), b['TrainTime'])
    upgrades = {str(x['ID']): x for x in data['unit_upgrades'].values()}; names = {}; [names.setdefault(v['tech'][0], []).append(n) for n, v in P.words().items() if 'tech' in v]
    for r in read('knowledge/technologies/technologies.csv'):
        t = data['techs'].get(r['id']) or upgrades.get(r['id'])
        if t and r['age'][:1].isdigit():
          for name in names.get(r['id'], []): out[name] = ('tech', 'castle' if r['ai_name'] in ('ri-hoardings',) else r['building'].split('/')[0].strip().lower().replace(' ', '-'), int(r['age'][0]) - 1, bill(t), t['ResearchTime'])
    return out


class Stage:
    """The world an AI lives in. enemy: what it meets, {'types': lines seen from minute 12, 'raid': (from, to) seconds, 'strong': soldiers at the end}"""
    def __init__(self, enemy=None, drain=.12):
        self.enemy = {'types': [], 'buildings': [], 'raid': (0, 0), 'strong': 60} | (enemy or {}); self.t = 0; self.have = {'food': 200, 'wood': 200, 'gold': 100, 'stone': 200}; self.units = {'villager': 3, 'scout-cavalry-line': 1}; self.built = {'town-center': 1}; self.techs = set(); self.age = 0
        self.work = []; self.sn = {}; self.nature = 2400; self.fired = set(); self.diary = []; self.war = 0; self.drain = drain; self.camp = {}; self.age_since = 0; self.fallen = False; self.lost = {}; self.idle_farms = 0; self.stuck = 0
    soldiers = property(lambda s: sum(n for u, n in s.units.items() if u not in ('villager',)))
    people = property(lambda s: int(sum(s.units.values()) + sum(k == 'unit' for _, k, *_ in s.work)))
    def count(self, n, total=False): return int((self.units if n in self.units or n in LINES or n == 'my-unique-unit-line' else self.built).get(n, 0)) + (sum(x[2] == n for x in self.work) if total else 0)
    def room(self): return min(200, 5 * (self.built.get('house', 0) + self.built.get('town-center', 0)) + 20 * self.built.get('castle', 0))
    def pays(self, n): return all(self.have[k] >= v for k, v in book()[n][3].items())
    def can(self, n):
        if n not in book(): return False
        kind, where, age, _, _ = book()[n]
        if age > self.age or not self.pays(n): return False
        if kind == 'building': return self.built.get(NEEDS.get(n), 1) > 0 and sum(x[2] == n for x in self.work) < 1 and (n != 'wonder' or self.age == 3)
        if self.built.get(where, 0) <= sum(x[3] == where and x[1] != 'building' for x in self.work): return False
        if kind == 'unit': return self.people < self.room()
        if n in AGES:
            early = [b for b in BUILDINGS if book()[b][2] == AGES[n] - 1 and b not in ('house', 'farm', 'town-center', 'watch-tower') and self.built.get(b)]
            if AGES[n] != self.age + 1 or (len(early) < 2 and not (n == 'imperial-age' and self.built.get('castle'))): return False
        return n not in self.techs and AFTER.get(n, n) in self.techs | {n} and not any(x[2] == n for x in self.work)
    def begin(self, n):
        if not self.can(n): self.stuck += 1; return
        kind, where, _, cost, time = book()[n]
        for k, v in cost.items(): self.have[k] -= v
        self.work.append((self.t + time / (1.5 if kind == 'building' else 1), kind, n, where))
    def act(self, x, num, goals):
        h = x[0]
        if h in ('train', 'build', 'build-forward', 'research'): self.begin(x[1])
        elif h == 'set-strategic-number': self.sn[x[1]] = num(x[2])
        elif h == 'up-modify-sn' and x[2] in ('g:=', 'c:='): self.sn[x[1]] = goals.get(num(x[3]), -1) if x[2][0] == 'g' else num(x[3])
        elif h == 'up-find-player': goals[num(x[3])] = 2
        elif h == 'attack-now': self.war = self.t + 200; self.diary.append((self.t, 'march', self.soldiers))
        elif h == 'up-retreat-now': self.war = 0; self.diary.append((self.t, 'retreat', self.soldiers))
        elif h == 'sell-commodity': self.have[x[1]] -= 100; self.have['gold'] += 70
        elif h == 'buy-commodity': self.have[x[1]] += 100; self.have['gold'] -= 130
        elif h == 'resign': self.fallen = True
    def __call__(self, t):
        dt, self.t = t - self.t, t; v = self.units.get('villager', 0); share = lambda k: self.sn.get(f'sn-{k}-gatherer-percentage', 0) / 100
        ready = [x for x in self.work if x[0] <= t]; self.work = [x for x in self.work if x[0] > t]
        for _, kind, n, _ in ready:
            if kind == 'unit': self.units[n] = self.units.get(n, 0) + 1
            elif kind == 'building': self.built[n] = self.built.get(n, 0) + 1; self.camp[n] = t
            else: self.techs.add(n)
            if n in AGES: self.age = AGES[n]; self.age_since = t; self.diary.append((t, n, v))
        for k in ('food', 'wood', 'gold', 'stone'):
            hands = share(k) * v
            if k == 'food':
                if self.nature > 0: self.nature -= hands * .34 * dt; self.idle_farms = max(0, self.built.get('farm', 0))
                else: self.idle_farms = max(0, self.built.get('farm', 0) - round(hands)); hands = min(hands, self.built.get('farm', 0))
            elif k != 'wood' and not self.built.get('mining-camp'): hands *= .2
            self.have[k] += hands * .34 * dt
        if t < self.war:
            for u in self.units:
                if u != 'villager': self.units[u] = max(0, self.units[u] - self.drain * dt * self.units[u] / max(1, self.soldiers))
        return self
    def __getitem__(self, key):
        w = key.split(); h = w[0]; foe = min(self.enemy['strong'], max(0, (self.t - 500) / 30))
        if h in ('can-train', 'can-build', 'can-research'): return self.can(w[1])
        if h in ('can-sell-commodity', 'can-buy-commodity'): return bool(self.built.get('market')) and (self.have[w[1]] >= 100 if 'sell' in h else self.have['gold'] >= 130)
        if h.endswith('-amount'): return int(self.have[h[:-7]])
        if h in ('unit-type-count', 'building-type-count'): return self.count(w[1].replace('tower-class', 'watch-tower'))
        if h in ('unit-type-count-total', 'building-type-count-total'): return self.count(w[1].replace('tower-class', 'watch-tower'), True)
        if h == 'up-pending-objects': return sum(x[2] == w[2] for x in self.work)
        if h == 'strategic-number': return self.sn.get(w[1], 0)
        if h == 'resource-found': return self.t > 40
        if h == 'dropsite-min-distance': n = 'lumber-camp' if w[1] == 'wood' else 'mining-camp'; return 255 if self.t <= 40 else 9 if n not in self.camp else 3 + int((self.t - self.camp[n]) / 240)
        if h in ('research-completed', 'research-available'): return (w[1] in self.techs) == (h[9] == 'c')
        if h == 'players-unit-type-count': return 6 if w[2] in self.enemy['types'] and self.t > 720 else 0
        if h == 'players-building-type-count': return 1 if w[2] in self.enemy['buildings'] and self.t > 1000 else 0
        facts = {'current-age': self.age, 'current-age-time': int(self.t - self.age_since), 'population': self.people, 'military-population': int(self.soldiers), 'civilian-population': self.count('villager'), 'soldier-count': int(self.soldiers), 'housing-headroom': self.room() - self.people, 'population-headroom': 200 - self.room(),
                 'idle-farm-count': self.idle_farms, 'sheep-and-forage-too-far': self.nature < 700, 'town-under-attack': self.enemy['raid'][0] <= self.t < self.enemy['raid'][1], 'players-military-population': int(foe), 'player-in-game': True, 'up-enemy-units-in-town': 5 if self.enemy['raid'][0] <= self.t < self.enemy['raid'][1] else 0, 'difficulty': self.enemy.get('difficulty', 1)}
        if h not in facts: raise KeyError(f'the stage knows no `{key}`')
        return facts[h]
    def __contains__(self, key): return True


def rehearse(code, minutes=60, enemy=None, step=3):
    stage = Stage(enemy); stage.goals, stage.done = run_per.play(code, range(0, minutes * 60, step), stage); return stage
def rules(code): return [x for x in P.tree(code)[0] if x[0] == 'defrule']
def told(s):
    when = lambda t: f'{t // 60}:{t % 60:02}'
    return '\n'.join([f'{when(t)}  {what} ({n:.0f} {"villagers" if "age" in what else "soldiers"})' for t, what, n in s.diary] + [f'At the end: {s.people} people, ' + ', '.join(f'{n:.0f} {u}' for u, n in s.units.items() if n >= 1), 'Buildings: ' + ', '.join(f'{n} {b}' for b, n in s.built.items()), f'{len(s.techs)} technologies, left over: ' + ', '.join(f'{v:.0f} {k}' for k, v in s.have.items())])


if __name__ == '__main__':
    code = Path(sys.argv[1]).read_text(encoding='utf-8'); s = rehearse(code); print(told(s)); every = rules(code)
    for i in sorted(set(range(len(every))) - s.fired): print('never had its turn:', ' '.join(map(str, every[i][1:4])))
