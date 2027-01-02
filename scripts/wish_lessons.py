"""Several wishes in a row about one map: change it, soften the change, take it back, mend what the asker broke, and hand it over whole.
Writes next_class/wishes_v1.jsonl and its _sources.csv.   python3 scripts/wish_lessons.py

Two kinds. The Rubicon, by hand: every change is made in the files themselves and checked. Real maps of other authors: the changes come from tune_lessons.py, which proves each one.
At every moment the program holds the map as it stands, so the last answer is the true sum of all wishes."""
import collections, csv, json, random, re, sys
from concurrent.futures import ProcessPoolExecutor
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import check_rms, tune_lessons as T
L, S, V, bare, get, put = T.L, T.S, T.V, T.bare, T.get, T.put
COMMON = ROOT / 'next_class/projects/rubicon/out/Rubicon/resources/_common'
FILES = {'Rubicon.rms': 'random-map-scripts', 'river.xs': 'xs', 'rubicon.xs': 'xs'}
def rubicon(): return {n: (COMMON / f / n).read_text(encoding='utf-8').rstrip('\n') for n, f in FILES.items()}
def fence(t, k='rms'): return f'```{k}\n{t}\n```'
def block(t, head, n=0): return [m[0] for m in re.finditer(r'create_\w+[^{}\n]*\{[^{}]*\}', t) if m[0].startswith(head + ' ')][n]


def ill(bad, good):
    """The Map Doctor finds in `bad` what he does not find in `good`"""
    count = lambda t: collections.Counter((f.kind, re.sub(r'\d+', '', f.what)) for f in T.D.examine(t) if f.kind != T.D.UNKNOWN); return bool(count(bad) - count(good)) or len(check_rms.check(bad)) > len(check_rms.check(good))


class Talk:
    """A conversation about the Rubicon, with its files as they stand"""
    def __init__(s, *names): s.now = rubicon(); s.was = []; s.names = names; s.turns = []; s.touched = []
    def change(s, name, old, new):
        assert s.now[name].count(old) == 1, (name, old); s.was.append(dict(s.now)); s.now[name] = s.now[name].replace(old, new); s.touched += [name] * (name not in s.touched); assert check_rms.check(s.now['Rubicon.rms']) == []
    def say(s, q, a):
        if not s.turns: q += ''.join(f'\n\n`{n}`:\n\n{fence(rubicon()[n], n.split(".")[1])}' for n in s.names)
        s.turns += [q, a]
    def swap(s, q, name, old, new, before, after=''):
        """One thing goes out, another comes in"""
        s.change(name, old, new); k = name.split('.')[1]; s.say(q, f'{before}\n\nIn `{name}` this goes out:\n\n{fence(old, k)}\n\nand this comes in:\n\n{fence(new, k)}' + (f'\n\n{after}' if after else ''))
    def add(s, q, head, new, before, after='', n=0):
        old = block(s.now['Rubicon.rms'], head, n); s.change('Rubicon.rms', old, old + '\n' + new); s.say(q, f'{before}\n\n{fence(new)}' + (f'\n\n{after}' if after else ''))
    def whole(s, q, a): s.say(q, a + ''.join(f'\n\n`{n}`:\n\n{fence(s.now[n], n.split(".")[1])}' for n in s.touched) + '\n\nI have read it, not played it.'); return s.turns


WOLVES = 'create_object WOLF {\n  number_of_objects 2\n  number_of_groups 4\n  set_scaling_to_map_size\n  set_loose_grouping\n  set_gaia_object_only\n  min_distance_to_players 30\n  temp_min_distance_group_placement 15\n}'
FISH = 'create_object SHORE_FISH {\n  number_of_objects 12\n  set_gaia_object_only\n  temp_min_distance_group_placement 6\n}'
CHARIOTS = 'create_object BOAR {\n  number_of_objects 1\n  number_of_groups 3\n  set_scaling_to_map_size\n  set_gaia_object_only\n  min_distance_to_players 28\n  temp_min_distance_group_placement 15\n}'
AFTER_DEER = 'Put this after the last block, `create_object DEER`:'
RIVER4 = ('  terrain_size GRASS 4 0\n  terrain_size PINE_FOREST 4 0\n  terrain_size FOREST 4 0', '  terrain_size BEACH 2 0')
def wide(bank): return RIVER4[0].replace(' 4 0', f' {bank} 0')


def by_hand():
    out = []
    # 1 wolves, too much gold, the gold is gone
    t = Talk('Rubicon.rms'); g = block(t.now['Rubicon.rms'], 'create_object GOLD'); g10, g8 = g.replace('objects 7', 'objects 10'), g.replace('objects 7', 'objects 8')
    t.add('This is my map. Gaul feels too tame: put some wolves into it.', 'create_object DEER', WOLVES, AFTER_DEER, 'They come in pairs, never nearer than 30 tiles to a town at the start. The four packs are for a map of 100 by 100 tiles and grow with it. If Gaul becomes too wild, lower `number_of_groups`.')
    t.swap('Good. And more gold for every player at home.', 'Rubicon.rms', g, g10, 'Ten piles instead of seven. Of the two gold blocks this is the one with `set_place_for_every_player`; the other lies out in the field.')
    t.swap('That is far too much gold.', 'Rubicon.rms', g10, g8, 'Then eight, one more than there was at first.')
    bad = g8.replace('min_distance_to_players 11', 'min_distance_to_players 16'); assert ill(t.now['Rubicon.rms'].replace(g8, bad), t.now['Rubicon.rms']); far = bad.replace('max_distance_to_players 14', 'max_distance_to_players 19')
    t.swap(f'I moved it a little farther away myself, and now there is no gold at home at all!\n\n{fence(bad)}', 'Rubicon.rms', g8, far, 'You raised the least distance to 16, but the greatest is still 14. Between them lies no ring, so nothing is placed, and the game does not complain. Move both.', 'If you have your own version in the file, take that one out instead.')
    out.append(('wolves, gold, a fault', t.whole('Perfect. The whole map, please.', 'The Rubicon, with wolves, and with eight gold piles for each player between 16 and 19 tiles from the town:')))
    # 2 a wider river: two files must agree
    t = Talk('Rubicon.rms', 'river.xs')
    t.change('Rubicon.rms', RIVER4[0], wide(7)); t.change('Rubicon.rms', RIVER4[1], '  terrain_size BEACH 4 0'); b = '  terrain_size WATER 2 0'; t.change('river.xs', 'const int BANK = 7; ', 'const int BANK = 9; ')
    t.say('These are the map and the script that knows where the river is. Caesar would laugh at this brook. Make the river about twice as wide.', f'This needs both files, for the script must know where the bank begins.\n\n**In `Rubicon.rms`**, the first connection, which makes the bank. Its three lines become:\n\n{fence(wide(7))}\n\nThe second, which puts the water inside it:\n\n{fence("  terrain_size BEACH 4 0")}\n\n**In `river.xs`:**\n\n{fence("const int BANK = 9;", "xs")}\n\nThe number is the reach to each side of the middle: 4 gives water about nine tiles wide. `BANK` must stay larger than the reach of the sand, now 7. If it stayed 7, a soldier on the edge of the sand could be counted as across.')
    t.swap('Too wide. Something in the middle.', 'Rubicon.rms', wide(7), wide(5), 'Water of three to each side, and sand of five.', f'And in the second connection:\n\n{fence("  terrain_size BEACH 3 0")}\n\n`BANK` may stay 9. It is larger than 5, so a crossing now counts a few steps beyond the sand.')
    t.now['Rubicon.rms'] = t.now['Rubicon.rms'].replace('  terrain_size BEACH 4 0', '  terrain_size BEACH 3 0'); f = 'create_connect_land_zones 11 21 {\n  replace_terrain WATER SHALLOW\n  terrain_size WATER 2 0\n}\n'
    t.change('Rubicon.rms', f, ''); t.say('Nice. Now close the ford in the middle.', f'Take out this one connection:\n\n{fence(f.strip())}\n\nThe two small lands with the zones 11 and 21 may stay. Without the connection they are only grass. The fords in the west and in the east remain, so both sides can still reach each other.')
    t.say('Will the message about crossing still work, or does the script need to know about the ford?', 'It will work. `river.xs` does not know the fords at all: it asks only whether a soldier stands north or south of the water, and how far from its middle. However he came over, by ford or by ship, he has crossed.')
    out.append(('a wider river', t.whole('Both files whole, please.', 'The river is three tiles wide to each side of its middle, and the middle ford is closed:')))
    # 3 the river vanishes
    t = Talk('Rubicon.rms'); t.add('Please put fish into the river of this map.', 'create_object DEER', FISH, AFTER_DEER, 'Twelve of them, at least six tiles apart. They need water by themselves, so the block names no terrain.')
    r = block(t.now['Rubicon.rms'], 'create_object RELIC'); t.swap('And seven relics.', 'Rubicon.rms', r, r.replace('objects 5', 'objects 7'), 'Seven instead of five.', 'They keep 18 tiles from each other and 25 from the towns. On the smallest map, count them once: what finds no room is left out.')
    t.say('I tidied up and took out the line `accumulate_connections`, it did nothing. Now the river is gone and so are the fish!', 'That line did a great deal. In Definitive Edition each connection sees the ground as it was before all connections. The first lays the sand, and the second turns sand into water. Without the line the second finds no sand, so there is no water, and the fish have nowhere to swim.\n\nPut it back as the first line of its section:\n\n```rms\n<CONNECTION_GENERATION>\naccumulate_connections\n```')
    t.say('ah ok. so what have i changed now compared to the beginning?', 'Two things:\n\n- new: twelve shore fish, after the deer;\n- `create_object RELIC`: `number_of_objects` from 5 to 7.\n\n`accumulate_connections` is back where it was, so that is no change.')
    t.touched = ['Rubicon.rms']; out.append(('fish, relics, a fault', t.whole('Then give me the finished map.', 'With the fish, seven relics, and the line that carries the river:')))
    # 4 the legion: the script only
    t = Talk('rubicon.xs', 'river.xs')
    t.swap('In my Rubicon map five soldiers count as a crossing. That is a patrol, not a legion. Make it ten.', 'river.xs', 'const int LEGION = 5; ', 'const int LEGION = 10; ', 'One number, in the file that both the map and the computer opponent include.', 'The message at the start says ten by itself, because it reads `LEGION`. Put the new file into the `xs` folder of the mod, and Senatus will count to ten as well.')
    t.swap('And pay them better.', 'rubicon.xs', 'const int LEGION_PAY = 300; ', 'const int LEGION_PAY = 500; ', '500 gold instead of 300. The number is my choice. It is paid once for each player.')
    t.say('Could the script also tell Senatus directly who crossed? Then he would not have to look himself.', 'No. Every computer opponent runs its XS apart from the map, with its own variables. What `rubicon.xs` writes, Senatus never sees, and no error would tell you. That is why he includes `river.xs` and looks for himself. Leave it so.')
    t.swap('Fine. 500 is too much after all, put it back.', 'rubicon.xs', 'const int LEGION_PAY = 500; ', 'const int LEGION_PAY = 300; ', 'Back to 300, as it was. The ten soldiers stay.')
    t.touched = ['river.xs']; out.append(('the legion', t.whole('Give me what has changed in the end.', 'Only one file differs from what you sent, for the pay is again what it was:')))
    # 5 woods, boars, the hook
    t = Talk('Rubicon.rms'); w = block(t.now['Rubicon.rms'], 'create_terrain FOREST'); w2, w3 = w.replace('percent 8', 'percent 14'), w.replace('percent 8', 'percent 11')
    t.swap('More forest in this map, please, it looks bare.', 'Rubicon.rms', w, w2, 'The leafy wood rises from 8 to 14 percent of the map. The number is my choice; the pines stay at 5.')
    t.swap('Now I can hardly walk. A bit less.', 'Rubicon.rms', w2, w3, 'Then 11, in the middle.', 'If it is still too narrow for an army, lower `number_of_clumps` too: the same trees in fewer woods leave wider ways between them.')
    t.add('Good. A few extra boars out in the wild.', 'create_object DEER', CHARIOTS, AFTER_DEER, 'They stand alone, at least 28 tiles from every town. The two boars that each player has at home are another block, and untouched.')
    t.say('I put quotation marks around the script name so it looks cleaner: `#includeXS "rubicon.xs"`. Since then nobody is told who crosses.', 'The marks are the fault. `#includeXS` takes the name bare:\n\n```rms\n#includeXS rubicon.xs\n```\n\nIn an `.xs` file it is the other way round: there `include "river.xs";` needs the marks.')
    out.append(('woods, boars, a fault', t.whole('Thanks! All of it in one piece?', 'With 11 percent leafy wood, wild boars, and the script hooked in again:')))
    # 6 undo, recap, a brace
    t = Talk('Rubicon.rms'); s0 = block(t.now['Rubicon.rms'], 'create_object STONE'); s1 = s0.replace('objects 5', 'objects 4'); f0 = block(t.now['Rubicon.rms'], 'create_object GOLD', 1); f1 = f0.replace('groups 6', 'groups 3')
    t.swap('Here is my map. Less stone for everyone, I do not want castles so early.', 'Rubicon.rms', s0, s1, 'Four piles instead of five for each player.')
    t.swap('And halve the gold out in the field.', 'Rubicon.rms', f0, f1, 'Three groups of four instead of six. `set_scaling_to_map_size` still makes them more on a larger map.')
    t.swap('Hmm, put the stone back the way it was. Keep the gold.', 'Rubicon.rms', s1, s0, 'The stone as it was at first, five piles:')
    t.add('Now wolves.', 'create_object DEER', WOLVES, AFTER_DEER, 'Pairs, at least 30 tiles from the towns.')
    brk = WOLVES[:-2]; assert ill(t.now['Rubicon.rms'].replace(WOLVES, brk), t.now['Rubicon.rms']); t.say(f'The map will not load any more. I typed this:\n\n{fence(brk)}', f'The closing brace is missing under the last line. Without it the block never ends. Here it is whole:\n\n{fence(WOLVES)}')
    out.append(('stone, gold, wolves, a brace', t.whole('It works! Everything together now, please.', 'The gold in the field halved, wolves in the wild, and the stone as you first had it:')))
    return [(k, 'Rubicon', x) for k, x in out]


# ---- real maps ----
def differ(old, new):
    """What is no longer the same, line by line"""
    a, b = ([re.sub(r'\s+', ' ', l).strip(' {') for l in bare(t).split('\n') if l.strip(' {')] for t in (old, new)); gone = list((collections.Counter(a) - collections.Counter(b)).elements()); come = list((collections.Counter(b) - collections.Counter(a)).elements()); out = []
    for x in gone: y = next((v for v in come if v.split()[0] == x.split()[0]), None); come.remove(y) if y else None; out.append(f'`{x}` became `{y}`' if y else f'`{x}` is gone')
    return ', '.join(out + [f'`{y}` is new' for y in come])
def swap(old, new): return f'This goes out:\n\n{fence(old)}\n\nand this comes in:\n\n{fence(new)}'
STOCK = [T.MINE, ' The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.', ' I moved both numbers: if the least were greater than the most, nothing would be placed at all.']
SPOILS = [('the brace', 'The map will not load any more. This is what I typed:', lambda t: t[:t.rindex('}')].rstrip() if '}' in t else None, lambda o, n: 'The closing brace is missing at the end, so the block never closes.'),
          ('a letter', 'I typed it in by hand, and now something is wrong:', lambda t: re.sub(r'\b(number_of_\w+?)s\b', r'\1', t, count=1), lambda o, n: f'One letter is missing: `{re.search(r"number_of_[a-z_]+", bare(n))[0]}` should be `{re.search(r"number_of_[a-z_]+", bare(o))[0]}`. The game does not know the shorter word.'),
          ('a gap', 'It does not do what you said. I have this now:', lambda t: re.sub(r'\b(set_tight|set_loose|min_distance|land|set_gaia)_', r'\1 ', t, count=1), lambda o, n: f'An underscore is missing: `{re.search(r"(set_tight|set_loose|min_distance|land|set_gaia) [a-z_]+", bare(n))[0]}` must be one word, `{re.search(r"(set_tight|set_loose|min_distance|land|set_gaia) [a-z_]+", bare(n))[0].replace(" ", "_", 1)}`.')]
NEXT = ['', 'Good. ', 'Next: ', 'Nice. ', 'And another thing. ', 'Thank you. ', 'ok. ']
LAST = ['Now the whole map, please.', 'That is all. Give me the complete file.', 'Done! Can I have all of it in one piece?', 'Put it all together for me.', 'whole file pls', 'Then hand me the finished map.', 'I am content. The whole script, please.']
BACK = ['Hmm, take the first change back.', 'I liked {o} better as it was. Undo that one only.', 'Put {o} back the way it was, and keep the rest.', 'No, {o} should be as in my own map again.']
SOFT = ['That is too much of a change. Something in between.', 'Half of that would do.', 'Not quite so far, please.', 'You went too far there. Meet me in the middle.']
ASK = ['What have we changed so far?', 'Remind me: what is different from my first version?', 'wait, list what you changed until now', 'Before we go on: which changes are in it now?']


def talks(task): return [g for g in (talk(task, n) for n in range(3)) if g]
def talk(task, seed=0):
    """One conversation about one real map, or None"""
    try: found = T.tunings(task)
    except (IndexError, ValueError, KeyError): return None
    rng = random.Random(f'wishes{seed}' + task[0]); rng.shuffle(found); took = []; many = rng.choice([2, 3, 3, 4])
    for g in found:
        e = g[3]
        if g[2].count('\n'.join(g[2].split('\n')[e[0] - 1:e[1]])) == 1 and all(e[1] < h[3][0] or h[3][1] < e[0] for h in took) and g[0] not in [h[0] for h in took]: took.append(g)
        if len(took) == many: break
    if len(took) < 2: return None
    name, start = took[0][1:3]; now = start; lines = start.split('\n'); turns = []; kinds = []; at = {}; done = []
    def step(old, new):
        nonlocal now
        if now.count(old) != 1: raise ValueError('not there once')
        after = now.replace(old, new)
        if V.worse(after, start): raise ValueError('worse')
        now = after
    said = set()
    def once(told):
        """A general remark is made once in a conversation"""
        for x in STOCK:
            if x in told: told = told.replace(x, '') if x in said else told; said.add(x)
        return told
    plan = rng.sample(['soft', 'back', 'broken', 'ask'], rng.choice([1, 2, 2]))
    try:
        for i, (kind, _, _, e) in enumerate(took):
            first = '\n'.join(lines[e[0] - 1:e[1]]); new = e[2]; wish, told = T.exact_or_not(e, rng); told = once(told); step(first, new); at[i] = [first, new]; kinds.append(kind)
            turns += [(wish + f'\n\n{fence(start)}') if not i else rng.choice(NEXT) + wish, f'{told}\n\n{swap(first, new)}']
            a, n = e[6]; was = get(first, a) if re.fullmatch(r'\w+', a) else None
            if 'soft' in plan and isinstance(n, int) and was is not None and get(new, a) == n and abs(n - was) > 1 and not kind.endswith('nearer or farther') and kind != 'cliffs':
                plan.remove('soft'); m = (n + was) // 2; mid = put(new, a, m); step(new, mid); at[i][1] = mid; kinds.append('softened'); turns += [rng.choice(SOFT), f'Then {m}. That lies between {was}, which you had, and {n}.\n\n{swap(new, mid)}']
            elif 'broken' in plan and i:
                good = at[i][1]; ways = [w for w in SPOILS if w[2](good) not in (None, good) and ill(now.replace(good, w[2](good)), now)]
                if ways: plan.remove('broken'); what, cry, spoil, why = rng.choice(ways); bad = spoil(good); kinds.append('mended: ' + what); turns += [f'{cry}\n\n{fence(bad)}', f'{why(good, bad)} So it should stand:\n\n{fence(good)}']
            if i and 'ask' in plan and (i == len(took) - 1 or rng.random() < .5): plan.remove('ask'); kinds.append('asked'); turns += [rng.choice(ASK), 'These, compared with the map you sent:\n\n' + '\n'.join(f'- {T.called(took[k][3])}: {differ(*v)}' for k, v in at.items())]
        if 'back' in plan: o = T.called(took[0][3]); o = o if o[0] == '`' else 'the cliffs'; first, new = at.pop(0); step(new, first); kinds.append('taken back'); turns += [rng.choice(BACK).format(o=o), f'As it was, and the rest stays:\n\n{swap(new, first)}']
    except ValueError: return None
    if not at: return None
    turns += [rng.choice(LAST), fence(now) + '\n\nIn it, compared with the map you sent:\n\n' + '\n'.join(f'- {T.called(took[k][3])}: {differ(*v)}' for k, v in at.items()) + '\n\nI have read it, not played it.']
    return kinds, name, turns, start, now


def real():
    teach, _, _, families = S.halls(); hidden = L.paper_shapes(); short = [x for x in teach if len(x[1]) < 13500]; rng = random.Random(77); out = []; used = collections.Counter(); seen = collections.defaultdict(set)
    with ProcessPoolExecutor(4) as pool: got = [g for gs in pool.map(talks, short, chunksize=4) for g in gs]
    rng.shuffle(got); got.sort(key=lambda g: -len(set(k.split(':')[0] for k in g[0]) & {'softened', 'mended', 'taken back', 'asked'}))
    for g in got:
        sign = frozenset(re.findall(r'and this comes in:\n\n(.*?\n```)', '\n'.join(g[2][1::2]), re.S))
        if used[families[g[1]]] >= 3 or len(sign & seen[families[g[1]]]) > 1 or sum(map(len, g[2])) > 30000 or S.shapes('\n'.join(g[2])) & hidden: continue
        used[families[g[1]]] += 1; seen[families[g[1]]] |= sign; out.append(g)
    return out


if __name__ == '__main__':
    rows = [(', '.join(k), n, t) for k, n, t, *_ in real()] + by_hand(); random.Random(5).shuffle(rows); turn = lambda i, x: {'role': 'model' if i % 2 else 'user', 'parts': [{'text': x}]}
    (ROOT / 'next_class/wishes_v1.jsonl').write_text(''.join(json.dumps({'contents': [turn(i, x) for i, x in enumerate(t)]}, ensure_ascii=False) + '\n' for *_, t in rows), encoding='utf-8')
    with (ROOT / 'next_class/wishes_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'steps', 'map']); w.writerows([i, k, n] for i, (k, n, _) in enumerate(rows, 1))
    print(len(rows), 'conversations,', sum(len(t) // 2 for *_, t in rows), 'answers; the longest', max(sum(map(len, t)) for *_, t in rows), 'characters'); print(collections.Counter(x for k, *_ in rows for x in k.split(', ')).most_common())
