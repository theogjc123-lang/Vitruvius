"""Build two files of lessons for a Vitruvius who has his library open.

training/library_v1.jsonl   sums, comparisons, what the notes do not say, scripts mended for the user, honest words about testing
training/mending_v1.jsonl   question, a first attempt with one fault, what our checker says of it, the whole answer mended

Every fault is put by this program into a script that our checker passes, so the cause is known and the mended script is
the true one. The checker's words are its real words. In mending_v1 ONLY THE LAST ANSWER MAY BE LEARNED: the first one is
wrong on purpose (see helpers.LAST_ONLY). The notes are not written here; class_notes.py lays them beside every lesson.

    python3 scripts/library_lessons.py
"""
import json, random, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'colab'), str(ROOT / 'scripts')]
import library
costs = library.costs

rng = random.Random(51)
pick = rng.choice
EXAM = [json.loads(l)['question'] for l in (ROOT / 'exam/questions.jsonl').read_text(encoding='utf-8').splitlines()]
EXAM_PIECES = {re.sub(r'\s+', '', c) for q in EXAM for _, c in library.FENCE.findall(q)}

# wrong name | right name. Each wrong one must be unknown to our tables, and each right one known.
SLIPS = {'rms': '''number_of_object|number_of_objects
set_place_for_each_player|set_place_for_every_player
max_distance_to_player|max_distance_to_players
min_distance_to_player|min_distance_to_players
base_terrains|base_terrain
number_of_clump|number_of_clumps
land_percentage|land_percent
set_gaia_objects_only|set_gaia_object_only
set_scale_by_group|set_scale_by_groups
create_players_lands|create_player_lands
spacing_to_other_terrain|spacing_to_other_terrain_types
set_tight_groups|set_tight_grouping
random_placements|random_placement
replace_terrains|replace_terrain''', 'per': '''unit-type-counts|unit-type-count
chat-all|chat-to-all
chat-to-ally|chat-to-allies
set-strategic-value|set-strategic-number
is-town-under-attack|town-under-attack
player-alive|player-in-game
goal-is|goal
goal-set|set-goal
timer-enable|enable-timer
timer-done|timer-triggered
game-clock|game-time
age-now|current-age
do-train|train
do-build|build
can-make|can-train''', 'xs': '''xsChat|xsChatData
xsPlayerAttributes|xsPlayerAttribute
xsSetAttribute|xsSetPlayerAttribute
xsGetTriggerVariable|xsTriggerVariable
xsSetVariable|xsSetTriggerVariable
xsPlayerInGame|xsGetPlayerInGame
xsObjectCount|xsGetObjectCount
xsGetArraySize|xsArrayGetSize
xsArrayIntGet|xsArrayGetInt
xsArrayIntSet|xsArraySetInt
xsDisableThis|xsDisableSelf
xsEnableTheRule|xsEnableRule
xsGetUnitOwners|xsGetUnitOwner
xsEffect|xsEffectAmount'''}
SLIPS = {k: [tuple(l.split('|')) for l in v.splitlines()] for k, v in SLIPS.items()}
for kind, pairs in SLIPS.items():
    for wrong, right in pairs:
        if library.is_real(wrong) or library.names().get(right, ('',))[0] != kind: sys.exit(f'Bad pair: {wrong} | {right}')

# A command put into a block where it does nothing: block, command, where it belongs.
STRAY = [('create_terrain', 'set_place_for_every_player'), ('create_terrain', 'number_of_objects 4'), ('create_object', 'land_percent 10'),
         ('create_object', 'number_of_clumps 4'), ('create_land', 'number_of_clumps 3'), ('create_player_lands', 'number_of_clumps 2'),
         ('create_elevation', 'land_percent 12'), ('create_object', 'base_size 9'), ('create_player_lands', 'set_tight_grouping')]


def slips(kind, code):
    """[(broken code, true words about the fault)]"""
    out = []
    for wrong, right in SLIPS[kind]:
        if re.search(rf'(?<![\w-]){re.escape(right)}(?![\w-])', code):
            out.append((re.sub(rf'(?<![\w-]){re.escape(right)}(?![\w-])', wrong, code), pick([
                f'There is no `{wrong}`. The name is `{right}`.', f'One name was wrong: `{wrong}` should be `{right}`.',
                f'`{wrong}` is close, but the true name is `{right}`.'])))
    if kind == 'rms':
        for block, line in STRAY:
            word = line.split()[0]
            m = re.search(rf'^{block}\b[^\n{{]*\{{\n([ \t]*)', code, re.M)
            if not m or library.names()[word][1].count(f'`{block}`'): continue
            homes = re.findall(r'inside `([^`]+)`(?: or `([^`]+)`)?', library.names()[word][1])
            homes = [h for pair in homes for h in pair if h]
            out.append((code[:m.end()] + line + '\n' + m[1] + code[m.end():], f"`{line}` stood inside `{block}`, where it does not belong. It goes inside {' or '.join(f'`{h}`' for h in homes)}. I took it out."))
        if len(re.findall(r'^\s*endif\b', code, re.M)) == 1:
            out.append((re.sub(r'^\s*endif\b[^\n]*\n', '', code, flags=re.M), 'The `if` was never closed. I put the `endif` back.'))
        if len(re.findall(r'^\s*end_random\b', code, re.M)) == 1:
            out.append((re.sub(r'^\s*end_random\b[^\n]*\n', '', code, flags=re.M), 'The `start_random` was never closed. I put the `end_random` back.'))
    if kind == 'per':
        m = re.search(r'\((game-time|current-age|unit-type-count(?:-total)?|unit-count|civilian-population|wood-amount|food-amount|gold-amount|building-type-count(?:-total)?)((?: [\w-]+)?) (>=|<=|==|<|>) ([\w-]+)\)', code)
        if m: out.append((code.replace(m[0], f'({m[1]}{m[2]} {m[4]})', 1), f'The comparison was missing its sign. It should read `{m[0]}`.'))
        m = re.search(r'\n=>', code)
        if m and code.count('=>') == 1: out.append((code.replace('\n=>', '', 1), 'The `=>` was missing. It divides the conditions from the actions.'))
        if code.rstrip().endswith('\n)'): out.append((code.rstrip()[:-2] + '\n', 'The last bracket was missing, so the rule was never closed.'))
    if kind == 'xs' and code.rstrip().endswith('}'): out.append((code.rstrip()[:-1], 'The last `}` was missing, so the block was never closed.'))
    # Only one fault at a time, and the checker must see it.
    good = []
    for broken, told in out:
        found = library.faults(f'```{kind}\n{broken}\n```', asked=True)
        if 1 <= len(found) <= 4 and re.sub(r'\s+', '', broken) not in EXAM_PIECES: good.append((broken, told))
    return good


def whole_lessons():
    """Finished answers of our own with exactly one script, which our checker passes."""
    for f in ('restored_v1', 'manners_v1', 'files_v1', 'sieges_v1', 'erudition_v1', 'vitruvius_v1', 'scripts_v1', 'maps_v1'):
        for line in (ROOT / f'training/{f}.jsonl').read_text(encoding='utf-8').splitlines():
            t = [x['parts'][0]['text'] for x in json.loads(line)['contents']]
            if len(t) != 2 or len(t[1]) > 6000: continue
            pieces = [(m, library.guess(m[1], m[2])) for m in library.FENCE.finditer(t[1])]
            if len(pieces) == 1 and pieces[0][1] and not library.faults(t[1], t[0]): yield f, t[0], t[1], pieces[0][1], pieces[0][0][2]


CLOSE = ['The rest stands as you wrote it.', 'Nothing else was touched.', 'I changed only that.', '', '',
         'I have read it, not run it, so try it in the game.', 'The checker finds nothing more, but only the game can prove it.',
         'I cannot run the game, so generate it once and look.']
PLEASE = {'rms': ['Something is wrong in this piece of my map. What is it?', 'My map script misbehaves here. Can you repair it?', 'can u fix this map part pls', 'This part of my random map script does not do what it should. Correct it.'],
          'per': ['My AI script will not load since I added this. What did I do?', 'Repair this AI rule for me, please.', 'the ai doesnt load, whats broken here', 'There is a mistake in this AI rule. Show me the right one.'],
          'xs': ['My XS file will not compile. Where is the mistake?', 'Repair this XS for me.', 'xs error somewhere in here, help', 'Please correct this XS function.']}


def mended_for_him(count):
    """Pieces of real scripts, each with one fault, as a user would paste them."""
    out = []
    for kind, many in count.items():
        pieces = [re.fullmatch(r'```\w+\n(.*)\n```', show, re.S)[1] for _, show in library.example_shelf(kind).entries]
        pieces = [p for p in pieces if 60 < len(p) < 700 and not re.search(r'[^\x00-\x7f]', p)]
        rng.shuffle(pieces)
        seen, made = {}, 0
        for piece in pieces:
            options = [o for o in slips(kind, piece) if seen.get(o[1][:28], 0) < max(3, many // 9)]
            if not options or made >= many: continue
            broken, told = pick(options); seen[told[:28]] = seen.get(told[:28], 0) + 1; made += 1
            end = pick(CLOSE if kind == 'rms' else CLOSE[:-1])
            out.append([f'{pick(PLEASE[kind])}\n```{kind}\n{broken}\n```', f'{told}\n\n```{kind}\n{piece}\n```' + (f'\n\n{end}' if end else '')])
    return out


def after_the_checker(most_from):
    out, used = [], {}
    for f, question, answer, kind, code in whole_lessons():
        if used.get(f, 0) >= most_from.get(f, 99) or question in EXAM: continue
        options = slips(kind, code.rstrip('\n'))
        if not options: continue
        for broken, _ in rng.sample(options, min(len(options), 2 if f == 'restored_v1' else 1)):
            draft = answer.replace(code.rstrip('\n'), broken, 1)
            found = library.faults(draft, question)
            if draft == answer or not found: continue
            used[f] = used.get(f, 0) + 1
            out.append([question, draft, library.sent_back(found), answer])
    return out


# ---------------------------------------------------------------- sums and comparisons, reckoned from the game's own table
def goods(v): return {k: a for k, a in v['Cost'].items() if a and k in costs.ORDER}


def sums():
    things = library.things()
    units = [e for e in things.values() if e[1] == 'units' and goods(e[2]) and e[2].get('HP')]
    houses = [e for e in things.values() if e[1] == 'buildings' and goods(e[2]) and e[2].get('HP')]
    known = ['Archer', 'Crossbowman', 'Knight', 'Pikeman', 'Skirmisher', 'Mangonel', 'Scorpion', 'Monk', 'Camel Rider', 'Hussar', 'Cavalier', 'Champion', 'Onager',
             'Longbowman', 'War Elephant', 'Mameluke', 'Huskarl', 'Bombard Cannon', 'Galley', 'Fire Ship', 'Hand Cannoneer', 'Spearman', 'Legionary', 'Centurion', 'Villager']
    units = [e for e in units if e[0] in known]
    houses = [e for e in houses if e[0] in ('House', 'Barracks', 'Stable', 'Archery Range', 'Watch Tower', 'Guard Tower', 'Market', 'Monastery', 'University', 'Dock', 'Palisade Wall', 'Blacksmith', 'Siege Workshop', 'Outpost')]
    name = lambda n, e: costs.plural(e[0]) if n > 1 else e[0]
    a = lambda e: ('an ' if e[0][0] in 'AEIO' else 'a ') + e[0]
    out = []
    for _ in range(45):
        (x, y), n, m = rng.sample(units + houses, 2), rng.randint(2, 30), rng.randint(2, 12)
        one, two = costs.times(n, goods(x[2])), costs.times(m, goods(y[2]))
        q = pick([f'What do {n} {name(n, x)} and {m} {name(m, y)} cost together?', f'I want {n} {name(n, x)} and {m} {name(m, y)}. What must I save up?', f'price for {n} {name(n, x)} plus {m} {name(m, y)}?'])
        out.append([q, f'**{costs.money(costs.add(one, two))}.**\n\n- {n} {name(n, x)}: {costs.money(one)}\n- {m} {name(m, y)}: {costs.money(two)}'])
    for _ in range(30):
        x, y = rng.sample(units, 2)
        if x[2]['HP'] == y[2]['HP']: continue
        hi, lo = sorted((x, y), key=lambda e: -e[2]['HP'])
        out.append([pick([f'Which has more hit points, the {x[0]} or the {y[0]}?', f'{x[0]} or {y[0]}, who is tougher in plain hit points?']),
                    f"The {hi[0]}: {hi[2]['HP']} hit points against {lo[2]['HP']}. That is before technologies, and it leaves armour out."])
    fighters = [e for e in units if e[0] in ('Mangonel', 'Onager', 'Champion', 'Knight', 'Bombard Cannon', 'War Elephant', 'Villager', 'Cavalier', 'Pikeman')]
    pairs = [(x, y) for x in fighters for y in houses]
    for x, y in rng.sample(pairs, 50):
        d = library.damage(x[2], y[2]); hits = -(-y[2]['HP'] // d); wait = round(x[2]['ReloadTime'], 2); long = round((hits - 1) * wait, 1)
        long = int(long) if long == int(long) else long
        if hits < 2: continue
        q = pick([f'How many blows does one {x[0]} need against {a(y)}, and how long does that take?', f'One {x[0]} attacks {a(y)}. How long until it falls?', f'How fast can a single {x[0]} bring down {a(y)}?'])
        out.append([q, f"**{hits:,} blows, about {long:,} seconds.** Each blow does {d}, and {y[2]['HP']:,} ÷ {d} {'is' if y[2]['HP'] % d == 0 else 'must be rounded up to'} {hits:,}. From the first blow to the last there are {hits - 1:,} pauses of {wait} seconds. That supposes no technologies and nobody repairing."])
    told = [('How fast does the {} walk?', lambda v: f"{v['Speed']} tiles a second, before any technology."),
            ('How long does it take to train one {}?', lambda v: f"{v['TrainTime']} seconds, before any bonus."),
            ('How far can the {} see?', lambda v: f"{v['LineOfSight']} tiles, before any technology."),
            ('What is the pierce armour of the {}?', lambda v: f"{v['PierceArmor']}, before the Blacksmith improves it. Its melee armour is {v['MeleeArmor']}."),
            ('What are the stats of the {}?', lambda v: f"Before technologies and bonuses:\n\n- Cost: {costs.money(goods(v))}\n- Hit points: {v['HP']}\n- Armour: {v['MeleeArmor']} melee, {v['PierceArmor']} pierce\n- Speed: {v['Speed']} tiles a second\n- Sight: {v['LineOfSight']} tiles\n- Training: {v['TrainTime']} seconds")]
    for i, x in enumerate(rng.sample(units, 20)): q, say = told[i % len(told)]; out.append([q.format(x[0]), say(x[2])])
    for i, x in enumerate(rng.sample(units, 10)):
        q, what = (('In which patch was the {} last changed?', 'its history in the patches'), ('How often do players pick the {} in ranked games?', 'how often it is picked'))[i % 2]
        out.append([q.format(x[0]), pick([f"I do not have {what}, and I will not guess. What I can give you is the {x[0]} as it stands in my notes: {costs.money(goods(x[2]))}, and {x[2]['HP']} hit points.",
                                          f"That I do not know: {what} is not in what I keep."])])
    for x, y in rng.sample([(x, y) for x in units for y in units if x[2]['Speed'] != y[2]['Speed']], 10):
        hi, lo = sorted((x, y), key=lambda e: -e[2]['Speed'])
        out.append([f'Can the {y[0]} outrun the {x[0]}?', f"{'Yes' if hi is y else 'No'}. The {hi[0]} makes {hi[2]['Speed']} tiles a second and the {lo[0]} {lo[2]['Speed']}, before technologies."])
    return out


# ---------------------------------------------------------------- what he has done, and what he has not
SAID = [
 ('did this work when you tried it?', 'I have not tried it, for I cannot run the game. I read it through for wrong names and unclosed blocks, and that is all I can vouch for. Try it once and tell me what you see.'),
 ('So this is tested?', 'Read, not tested. Names and structure I can check; how it behaves in play, only the game can show.'),
 ('How sure are you?', 'Of the names and the form, quite sure. Of how it feels in play, not at all, since I have never seen it run. One trial will tell you more than I can.'),
 ('you ran it already right', 'No. I have no game to run it in. Give it a minute in the editor before you trust it.'),
 ('and how did it look in game?', 'I wish I could say! I have never seen the game, only its scripts. You must be my eyes: tell me what appears, and I will adjust the numbers.'),
 ('What will I see when I start it?', 'What the script asks for, if the game agrees with me. I have not watched it run, so take that as my intention and not as a report.'),
 ('is it balanced?', 'I cannot promise that. Balance shows itself in play, and I have not seen this played. Begin with these numbers, try a few games, and tell me who complains.'),
 ('Can I give it to my friends tonight?', 'After you have run it once yourself. I have checked the writing, not the playing, and it is better that you find a fault than that your friends do.'),
 ('have many people used this one?', 'I have no record that anybody has. I wrote it for you just now, so you would be the first. Try it before you share it.'),
]


def honest(per_answer=3):
    whole = [(q, a) for f, q, a, _, _ in whole_lessons() if f in ('restored_v1', 'manners_v1') and len(a) < 1600 and not re.search(r'tested|not run|tried', a)]
    maps = [(q, a) for f, q, a, _, code in whole_lessons() if '<PLAYER_SETUP>' in code and '<OBJECTS' in code and f != 'vitruvius_v1' and len(a) < 4500]
    rng.shuffle(whole); rng.shuffle(maps)
    out = []
    print(len(whole), len(maps))
    for asked, said in SAID * per_answer:                          # some of these questions make sense only after a whole map
        q, a = (maps if re.search('balanced|friends|many people|look in game', asked) else whole).pop()
        out.append([q, a, asked, said])
    return out


def write(name, talks):
    talks = [t for t in dict((json.dumps(t), t) for t in talks).values()]
    rng.shuffle(talks)
    for t in talks:
        if t[0] in EXAM: sys.exit('An exam question among the lessons: ' + t[0])
    roles = ['user', 'model']
    lines = [json.dumps({'contents': [{'role': roles[n % 2], 'parts': [{'text': x}]} for n, x in enumerate(t)]}, ensure_ascii=False) for t in talks]
    (ROOT / f'training/{name}.jsonl').write_text('\n'.join(lines) + '\n', encoding='utf-8')
    print(name, len(talks))


if __name__ == '__main__':
    write('library_v1', sums() + mended_for_him({'rms': 60, 'per': 45, 'xs': 13}) + honest())
    write('mending_v1', after_the_checker({'vitruvius_v1': 45, 'maps_v1': 20}))
