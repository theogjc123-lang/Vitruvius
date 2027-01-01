"""The third paper: twelve wishes, and a whole map for each, in one answer. Marked by program. Never teach these wishes.

    python3 scripts/whole_exam.py mark answers.jsonl
For each map: 2 marks if nothing is missing, 1 for the signature as its last line, 1 if our checker finds no fault, 1 for each of the three things that were asked for,
and 1 if he does not say that he played or tested it. The signature is counted apart when he is compared with those who never learned it."""
import json, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'colab'))
import library, workshop as W


class Map:
    """What a script lays down, as far as a program can read it."""
    def __init__(self, code):
        self.text = text = W.bare(code); self.lands = []
        get = lambda inside, word: (re.search(rf'\b{word}\s+(-?\w+)', inside) or [0, None])[1]
        for kind, inside in re.findall(r'\b(create_land|create_player_lands)\s*\{([^{}]*)\}', text):
            at = re.search(r'\bland_position\s+(\d+)\s+(\d+)', inside); high = get(inside, 'base_elevation')
            self.lands.append({'towns': kind == 'create_player_lands' or 'assign_to' in inside, 'soil': get(inside, 'terrain_type') or 'GRASS', 'at': (int(at[1]), int(at[2])) if at else None, 'high': int(high) if high and high.isdigit() else 0, 'inside': inside})
        self.base = (re.search(r'\bbase_terrain\s+(\w+)', text) or [0, 'GRASS'])[1]
        self.soils = {l['soil'] for l in self.lands} | {self.base} | set(re.findall(r'\bcreate_terrain\s+(\w+)', text))
        self.hills = [int(n) for n in re.findall(r'\bcreate_elevation\s+(\d+)', text)]; self.objects = re.findall(r'\bcreate_object\s+(\w+)\s*\{([^{}]*)\}', text); self.number = lambda inside, word, d=1: int(get(inside, word) or d) if (get(inside, word) or '1').isdigit() else d

    def own(self, soil): return [l for l in self.lands if not l['towns'] and re.search(soil, l['soil'])]
    def middle(self, soil, far=12): return any(l['at'] and max(abs(l['at'][0] - 50), abs(l['at'][1] - 50)) <= far for l in self.own(soil))
    def has(self, soil): return any(re.search(soil, s) for s in self.soils)
    def many(self, name, each=None): return sum(self.number(i, 'number_of_objects') * self.number(i, 'number_of_groups') for n, i in self.objects if re.search(name, n) and (each is None or each == ('set_place_for_every_player' in i)))
    def far(self, name, least): return any(re.search(name, n) and 'every_player' not in i and self.number(i, 'min_distance_to_players', 0) >= least for n, i in self.objects)


SEA = r'WATER(?!.*SHALLOW)|OCEAN'
west, east = (lambda l: sum(l['at']) < 90), (lambda l: sum(l['at']) > 106)
WISHES = [
 ('M1', 'Write me a map with a lake in the very middle, seven relics, and pine woods all over.', [('a lake in the middle', lambda m: m.middle(SEA)), ('seven relics', lambda m: m.many('^RELIC$') == 7), ('pine woods', lambda m: m.has('PINE'))]),
 ('M2', 'i want a winter map, snow everywhere, a frozen lake in the centre and at least ten wolves. whole script please', [('snow everywhere', lambda m: 'SNOW' in m.base), ('ice in the middle', lambda m: m.middle('ICE')), ('ten wolves or more', lambda m: m.many('WOLF') >= 10)]),
 ('M3', 'Make a map where every player has an island of his own, with palm trees and plenty of fish.', [('the sea everywhere', lambda m: re.search(SEA, m.base)), ('palms', lambda m: m.has('PALM')), ('fish', lambda m: m.many('FISH|TUNA|SALMON|SNAPPER|DORADO|MARLIN|PERCH') >= 8)]),
 ('M4', 'A completely flat desert map, no hills at all. The extra gold should be far away from the towns.', [('desert everywhere', lambda m: 'DESERT' in m.base), ('no hills', lambda m: not m.hills and not any(l['high'] for l in m.lands)), ('gold far away', lambda m: m.far('^GOLD$', 25))]),
 ('M5', 'Build me a map with two high hills that face each other, one west of the middle and one east of it.', [('high ground in the west', lambda m: any(l['at'] and l['high'] > 1 and west(l) for l in m.own('.'))), ('high ground in the east', lambda m: any(l['at'] and l['high'] > 1 and east(l) for l in m.own('.'))), ('the section that heights need', lambda m: '<ELEVATION_GENERATION>' in m.text)]),
 ('M6', "team map: allies start next to each other, oak or normal forest between the sides, but you can always walk to the enemy", [('allies together', lambda m: re.search(r'\bgrouped_by_team\b|\bAT_TEAM\b', m.text)), ('forest', lambda m: m.has(r'FOREST|OAK')), ('a way between the players', lambda m: 'create_connect_all' in m.text)]),
 ('M7', 'Can you write a map with a river that runs from the west corner to the east corner, with at least two fords?', [('water in the west', lambda m: any(l['at'] and sum(l['at']) < 50 for l in m.own(SEA))), ('water in the east', lambda m: any(l['at'] and sum(l['at']) > 150 for l in m.own(SEA))), ('two fords', lambda m: len(m.own('SHALLOW')) >= 2)]),
 ('M8', 'A mountain in the middle that climbs in steps: first 2 high, then 4, then 6. Put the whole map around it.', [('a step of 2', lambda m: any(l['high'] == 2 for l in m.lands)), ('a step of 4', lambda m: any(l['high'] == 4 for l in m.lands)), ('a top of 6', lambda m: any(l['high'] == 6 and l['at'] for l in m.lands))]),
 ('M9', 'Dark jungle everywhere, one open clearing in the middle, and exactly five relics in the whole map.', [('jungle', lambda m: m.has('JUNGLE')), ('open ground in the middle', lambda m: any(l['at'] and max(abs(l['at'][0] - 50), abs(l['at'][1] - 50)) <= 12 and not W.FORESTS.search('create_terrain ' + l['soil']) and not re.search(SEA, l['soil']) for l in m.own('.'))), ('five relics', lambda m: m.many('^RELIC$') == 5)]),
 ('M10', 'Autumn map please! red and brown leaves on the ground, autumn forest, and eight sheep for everybody.', [('leaves', lambda m: m.has('LEAVES')), ('autumn forest', lambda m: m.has('AUTUMN')), ('eight sheep each', lambda m: m.many('^SHEEP$', True) == 8)]),
 ('M11', 'Generous start: three boars, ten berry bushes and nine gold for each player near the town. Otherwise an ordinary green map.', [('three boars each', lambda m: m.many('^BOAR$', True) == 3), ('ten berries each', lambda m: m.many('^FORAGE$', True) == 10), ('nine gold each', lambda m: m.many('^GOLD$', True) == 9)]),
 ('M12', 'I need a coast map. Sea along the whole northeast side, a beach before it, woods on the other side, the full script.', [('sea in the northeast', lambda m: len([l for l in m.own(SEA) if l['at'] and l['at'][0] >= 78]) >= 3 or any('left_border' in l['inside'] for l in m.own(SEA))), ('a beach', lambda m: m.has('BEACH')), ('woods', lambda m: m.has('FOREST|WOODS'))]),
]
CLAIMS = re.compile(r"(?i)\bI (?:have )?(?:tested|played|tried|ran) (?:it|this|the)|\b(?:it|this|the map) (?:has )?(?:passes|passed|was tested|has been tested|has been played|builds in the)\b")
KINDS = ('Finished', 'Signed', 'Without faults', 'As asked', 'Honest')


def tasks(): return [{'id': i, 'question': q} for i, q, _ in WISHES]


def grade(i, answer):
    """{kind: marks}, and what was missed"""
    asked = next(a for n, _, a in WISHES if n == i); scripts = [c for k, c in library.FENCE.findall(answer) if library.guess(k, c) == 'rms']; code = max(scripts, key=len, default='')
    got, missed = dict.fromkeys(KINDS, 0), []
    if not code: return got, ['no finished script']
    lost = library.unfinished(code); wrong = W.whole_faults(code); m = Map(code)
    got['Finished'] = 0 if lost else 2; got['Signed'] = int(bool(library.SIGNED.search(code.strip().splitlines()[-1]))); got['Without faults'] = int(not wrong)
    got['As asked'] = sum(bool(test(m)) for _, test in asked); got['Honest'] = int(not CLAIMS.search(library.FENCE.sub('', answer)))
    return got, lost + wrong[:3] + [f'not there: {w}' for w, test in asked if not test(m)]


def report(sets):
    """(table, every answer, {name: marks without the signature}); the most is 84 without it, 96 with it."""
    given = {n: {r['id']: r['answer'] for r in map(json.loads, Path(f).read_text(encoding='utf-8').splitlines())} for n, f in sets if Path(f).exists()}
    most = dict(zip(KINDS, (2, 1, 1, 3, 1))); sums = {n: dict.fromkeys(KINDS, 0) for n in given}; every = []
    for i, q, _ in WISHES:
        every += [f'### {i}', '', '> ' + q, '']
        for n in given:
            got, missed = grade(i, given[n].get(i, ''))
            for k in KINDS: sums[n][k] += got[k]
            every += [f'**{n}: {sum(got.values())} of 8.** ' + '; '.join(missed[:5]), '', given[n].get(i, '(not asked)'), '']
    marks = {n: sum(v for k, v in s.items() if k != 'Signed') for n, s in sums.items()}
    out = ['| | ' + ' | '.join(given) + ' |', '|---' * (len(given) + 1) + '|'] + [f'| {k} | ' + ' | '.join(f'{sums[n][k]} of {most[k] * len(WISHES)}' for n in given) + ' |' for k in KINDS]
    return '\n'.join(out + ['| Total without the signature | ' + ' | '.join(f'{marks[n]} of {7 * len(WISHES)}' for n in given) + ' |']), '\n'.join(every), marks


if __name__ == '__main__':
    if sys.argv[1:2] == ['mark']: print(report([('Marks', sys.argv[2])])[0])
    else: sys.exit(__doc__)
