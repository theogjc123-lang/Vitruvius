"""The library of Vitruvius: what he may read before he answers, and who reads his work after.

look_up(question)          -> notes from our tables and lessons, as text for him to read
faults(answer, question)   -> what our checkers find in his answer, as sentences he can act on
reply(ask, talk, question) -> the best of up to three attempts, with the notes and the faults that remain

`ask` is any function that takes a list of messages and returns text. Nothing here needs a GPU.
Everything in the notes comes from a file in this repository; none of it is invented here."""
import collections, difflib, functools, importlib.util, json, math, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
import check_rms, cost_lessons as costs
from helpers import SYSTEM

VERSION = 1
FENCE = re.compile(r'```(\w*)[^\n]*\n(.*?)(?:```|\Z)', re.S)
LANGUAGE = {'rms': 'random map script', 'xs': 'XS', 'per': 'AI script'}
WORDS_OF_AI = {'defrule', 'defconst', 'and', 'or', 'not', 'nand', 'nor', 'xor', 'xnor', 'load', 'load-random'}
COMMON = set('''a about above after again all also am an and any are as at be because been before but by can could did do does doing done for from get give go had has have he her here him his how i if in into is it
its just let like make many me more most much my need no not of on one only or other our out over please put say see she should so some that the their them then there these they this those to too up us use want was way
we what when where which who why will with would write yes you your game age empires definitive edition vitruvius script file tell show work works thing two three exactly every each inside map maps player players'''.split())
NUMBER = {'one': 1, 'two': 2, 'three': 3, 'four': 4, 'five': 5, 'six': 6, 'seven': 7, 'eight': 8, 'nine': 9, 'ten': 10, 'twelve': 12, 'twenty': 20, 'a': 1, 'an': 1}
rows = check_rms.table_rows


# ---------------------------------------------------------------- the shelves
@functools.lru_cache(None)
def names():
    """Every name of the three languages -> (language, what our tables say about it)."""
    out = {}
    grouped = collections.defaultdict(list)
    for r in rows('knowledge/rms/de_commands.csv'): grouped[r['name']].append(r)
    for n, rs in grouped.items():
        places = [f"inside `{'` or `'.join(r['belongs_to'].split())}`" if r['belongs_to'] else f"on its own under `<{r['section']}>`" for r in rs]
        r = rs[0]
        text = f"map script. It goes {' or '.join(dict.fromkeys(places))}. Arguments: {r['arguments'] or 'none'}."
        if r['versions'] not in ('', 'All'): text += f" Versions: {r['versions']}."
        if r['mutually_exclusive_with']: text += f" Not together with: {r['mutually_exclusive_with']}."
        if r['requires']: text += f" Requires: {r['requires']}."
        out[n] = ('rms', text)
    about = xs_descriptions()
    for r in rows('knowledge/xs/functions.csv'):
        out[r['name']] = ('xs', f"XS function. `{r['returns']} {r['name']}({r['parameters']})`. {about.get(r['name'], '')}".strip())
    for r in rows('knowledge/xs/constants.csv'):
        out[r['name']] = ('xs', f"XS constant, {r['type']} {r['value']}." + ('' if r['works'] == 'yes' else f" Works: {r['works']}."))
    for r in rows('knowledge/ai/commands.csv'):
        out[r['command']] = ('per', f"AI {r['type'].lower()}. Write `({' '.join([r['command'], r['parameters']]).strip()})`. {r['summary']}")
    for r in rows('knowledge/ai/strategic_numbers.csv'):
        dead = '' if r['effective'] == '1' else ' It has no effect in Definitive Edition.'
        out[r['name']] = ('per', f"strategic number {r['id']}, default {r['default']}. {r['summary']}{dead}")
    return out


@functools.lru_cache(None)
def xs_descriptions():
    """Function -> description, from the comments in the prelude of xs-check."""
    file = ROOT / 'Tools/xs-check-main/xsc-core/prelude.xs'
    if not file.exists(): return {}
    out = {}
    for comment, name in re.findall(r'/\*((?:(?!\*/).)*)\*/\s*\w+ (xs\w+)\(', file.read_text(encoding='utf-8', errors='replace'), re.S):
        lines = [l.strip(' *\t') for l in comment.splitlines()]
        said = re.sub(r'\[([^\]]+)\]\([^)]*\)', r'\1', ' '.join(l for l in lines if l and not l.startswith('@')))
        first = re.split(r'(?<=\.)\s+(?=[A-Z])', said)
        out[name] = first[0] if len(first) == 1 or len(first[0] + first[1]) > 300 else ' '.join(first[:2])
    return out


def lower(kind): return {n.lower(): n for n, (k, _) in names().items() if k == kind}


def nearest(word, kind=None, most=3):
    """Real names most like this one: by spelling, and by shared parts."""
    parts = lambda s: set(re.findall(r'[a-z]+', re.sub(r'([a-z])([A-Z])', r'\1 \2', s).lower())) - {'xs', 'sn', 'c', 'up', 'set', 'get'}
    mine, scored = parts(word), []
    for n, (k, _) in names().items():
        if kind and k != kind: continue
        shared = len(mine & parts(n)) / max(1, len(mine | parts(n)))
        scored.append((shared + difflib.SequenceMatcher(None, word.lower(), n.lower()).ratio(), n))
    return [n for s, n in sorted(scored, reverse=True)[:most] if s > .55]


def kind_of(word):
    if re.match(r'(xs|c)[A-Z]', word): return 'xs'
    if word.startswith('sn-') or re.fullmatch(r'[a-z]+(-[a-z]+)+', word): return 'per'
    if re.fullmatch(r'#?[a-z]+(_[a-z]+)+', word): return 'rms'
    return None


@functools.lru_cache(None)
def defined_here():
    """Words of the languages that are not in the tables but are right, and names of our own scripts."""
    return {'#include', '#include_drs', '#includeXS', '#const', '#define', '#undefine', 'start_random', 'end_random', 'percent_chance', 'random_map', 'disable-self'} | {w for w in check_rms.GLOBAL}


@functools.lru_cache(None)
def beginnings(kind):
    """The first parts that several names of a language share, such as create_ or up-."""
    first = collections.Counter(re.split('[_-]', n)[0] for n, (k, _) in names().items() if k == kind)
    return {w for w, c in first.items() if c >= 4}


def looks_like_ours(word):
    """add_trigger belongs to Python and libogg-dev to Linux; create_lava pretends to be one of ours."""
    kind = kind_of(word)
    return kind == 'xs' or re.split('[_-]', word)[0] in beginnings(kind) or bool(difflib.get_close_matches(word, [n for n, (k, _) in names().items() if k == kind], 1, .85))


def is_real(word):
    kind = kind_of(word)
    return word in names() or word in defined_here() or (kind == 'rms' and (word.lower() in lower('rms') or word.lower() in check_rms.load_names())) or (kind == 'per' and word in ai_words())


@functools.lru_cache(None)
def ai_words():
    """Values, units and lines that may stand inside an AI rule."""
    out = {r['value'] for r in rows('knowledge/ai/parameter_values.csv')} | {r['line'] for r in rows('knowledge/ai/unit_lines.csv')}
    for f in ('units/objects', 'technologies/technologies'):
        for r in rows(f'knowledge/{f}.csv'): out |= set(r['ai_name'].split())
    return out


def names_in(text):
    """Words in a text that look like names of a language. Files, and words with capitals such as GOLD, are left alone."""
    prose = FENCE.sub(' ', text)
    prose = re.sub(r'[\w-]+\.(?!\s)\w+', ' ', prose)                                     # olive.inc is a file
    ticked = {w for span in re.findall(r'`([^`\n]+)`', prose) for w in re.findall(r'#?[A-Za-z][\w-]*', span)[:1]}
    bare = set(re.findall(r'(?<![\w#-])(?:xs[A-Z]\w+|c[A-Z][a-z]\w+|sn-[\w-]+|up-[\w-]+|#?[a-z]+(?:_[a-z]+)+)\b', prose))
    return [w for w in sorted(ticked | bare, key=lambda w: prose.find(w)) if kind_of(w)]


# ---------------------------------------------------------------- prices, strength and numbers
@functools.lru_cache(None)
def things():
    """Name in small letters -> (its name, the game's own entry)."""
    out, bad = {}, set()
    for kind in ('units', 'buildings', 'techs'):
        table = {'units': costs.UNITS, 'buildings': costs.BUILDINGS, 'techs': costs.TECHS}[kind]
        for v in costs.D[kind].values():
            n = costs.WORDS[str(v['LanguageNameId'])]
            if n in table: out.setdefault(n.lower(), (n, kind, v))
    return out


@functools.lru_cache(None)
def object_numbers():
    """Name -> all its numbers. The Town Center has several, one for each age, and then none is told."""
    out = collections.defaultdict(set)
    for f in ('units/objects', 'technologies/technologies'):
        for r in rows(f'knowledge/{f}.csv'): out[r['name'].lower()].add(r['id'])
    return out


@functools.lru_cache(None)
def numbered():
    """Name in small letters -> [(name, 'object' or 'technology', number, building, civilization)], from the game's standard mode."""
    out = collections.defaultdict(list)
    for f, kind in (('units/objects', 'object'), ('technologies/technologies', 'technology')):
        for r in rows(f'knowledge/{f}.csv'):
            if r['game_mode'] == 'standard' and 'DE' in r['versions']: out[r['name'].lower()].append((r['name'], kind, r['id'], r['building'], r['civilization']))
    return out


def number_notes(question, most=6):
    """All the numbers of what is named, when a question asks for a number."""
    text, out = re.sub(r'\s+', ' ', FENCE.sub(' ', question).lower()), []
    if not re.search(r'\b(ids?|numbers?|const|constants?)\b', text): return out
    for name in sorted(numbered(), key=len, reverse=True):
        if name not in text or not re.search(rf'(?<![\w-]){re.escape(name)}(?![\w-])', text): continue
        text = text.replace(name, '#')
        found = numbered()[name]
        if len(found) <= most: out.append(f'{found[0][0]} in Definitive Edition: ' + '; '.join(f"{k} number {i}" + (f" ({', '.join(x for x in (b, c) if x)})" if b or c else '') for _, k, i, b, c in found) + '.')
    return out


def things_in(question):
    """[(how many or None, entry)], in the order they are named. The longest name wins, so a Siege Ram is not a Ram."""
    text, found = re.sub(r'\s+', ' ', FENCE.sub(' ', question).lower()), []
    for name in sorted(things(), key=len, reverse=True):
        forms = '|'.join(re.escape(f.lower()) for f in {name, costs.plural(things()[name][0])})
        for m in re.finditer(rf'(?<![\w-])(?:(\d[\d,]*|{"|".join(NUMBER)})\s+(?:pieces? of\s+)?)?({forms})(?![\w-])', text):
            if name == 'keep' and not re.search(r'(?:\b(?:an?|the|one|my|his|their)|\d)\s+keeps?\b|\bKeeps?\b', re.sub(r'(?:^|[.!?]\s+)Keep\b', ' ', question)): continue      # "I keep losing"
            count = m.group(1)
            count = None if not count or count in ('a', 'an') else NUMBER.get(count) or int(count.replace(',', ''))
            found.append((m.start(), count, things()[name]))
            text = text[:m.start()] + '#' * (m.end() - m.start()) + text[m.end():]
    return [(n, e) for _, n, e in sorted(found, key=lambda f: f[0])]


def damage(attacker, target):
    armour = {a['Class']: a['Amount'] for a in target.get('Armours', [])}
    return max(1, sum(max(0, a['Amount'] - armour[a['Class']]) for a in attacker['Attacks'] if a['Class'] in armour))


@functools.lru_cache(None)
def armour_classes(): return {int(r['number']): r['name'] for r in rows('knowledge/game/armour_classes.csv')}


@functools.lru_cache(None)
def namesakes(kind):
    out = collections.defaultdict(list)
    for v in costs.D[kind].values(): out[costs.WORDS[str(v['LanguageNameId'])]].append(v)
    return out


def exact(x): return f'{round(x, 3):,}'


@functools.lru_cache(None)
def who_has(kind, numbers):
    """In words: which civilizations have it."""
    civs, tree = costs.D['civs'], {'units': 'Unit', 'buildings': 'Building', 'techs': 'Tech'}[kind]
    have = [c for c in civs if set(numbers) & set(civs[c][tree])]; lack = [c for c in civs if c not in have]
    if not have: return ''
    if not lack: return 'every civilization has it'
    if len(have) <= 12: return 'only for the ' + ', '.join(have)
    if len(lack) <= 20: return 'every civilization has it except the ' + ', '.join(lack)
    return f'{len(have)} of {len(civs)} civilizations have it'


def portrait(n, kind, v):
    """Everything the game's table says about one unit, building or technology, in one line."""
    cost = {k: a for k, a in v['Cost'].items() if a and k in costs.ORDER}
    facts = [f'costs {costs.money(cost)}'] if cost else []
    same = namesakes(kind)[n]
    def seconds(field, words):
        t = sorted({x[field] for x in same if x.get(field) and not (n == 'Town Center' and x['ID'] != 621)})      # 621 is the one that villagers build
        if t: facts.append(words + ' ' + ' or '.join(map(exact, t)) + ' seconds')
    if v.get('HP'): facts.append(f"{v['HP']:,} hit points")
    if kind != 'techs': facts.append(f"armour {v.get('MeleeArmor', 0)} melee and {v.get('PierceArmor', 0)} pierce")
    blow = {a['Class']: a['Amount'] for a in v.get('Attacks', [])}
    plain = [f'{blow[c]} {w}' for c, w in ((4, 'melee'), (3, 'pierce'), (31, 'that ignores armour')) if blow.get(c, 0) > 0]
    if plain: facts.append('attack ' + ' and '.join(plain))
    extra = [f'+{a} against {armour_classes()[c]}' for c, a in blow.items() if c not in (3, 4, 31) and a > 0 and c in armour_classes()]
    if extra: facts.append('bonus attack ' + ', '.join(extra))
    if v.get('Range'): facts.append(f"range {exact(v['Range'])}" + (f", minimum range {v['MinRange']}: it cannot hit anything nearer" if v.get('MinRange') else ''))
    if v.get('Range') and kind == 'units' and v.get('AccuracyPercent'): facts.append(f"accuracy {v['AccuracyPercent']} percent")
    if (kind == 'units' or blow) and v.get('ReloadTime') and any(a > 0 for a in blow.values()): facts.append(f"strikes every {round(v['ReloadTime'], 2)} seconds")
    if kind == 'units':
        fast = sorted({x['Speed'] for x in same}, reverse=True)
        if n == 'Trebuchet': facts.append(f'speed {fast[0]} tiles a second when packed; it cannot move when unpacked')
        elif fast[0]: facts.append(f'speed {exact(fast[0])} tiles a second')
    if v.get('LineOfSight'): facts.append(f"sees {exact(v['LineOfSight'])} tiles")
    if v.get('GarrisonCapacity'): facts.append(f"holds {v['GarrisonCapacity']} inside")
    if kind != 'techs': seconds('TrainTime', 'trained in' if kind == 'units' else 'built by one villager in')
    else: seconds('ResearchTime', 'researched in')
    up = costs.D['unit_upgrades'].get(str(v['ID'])) if kind == 'units' else None
    if up: facts.append(f"the upgrade to it costs {costs.money({k: a for k, a in up['Cost'].items() if a})} and takes {up['ResearchTime']} seconds")
    who = who_has(kind, tuple(x['ID'] for x in same))
    if who: facts.append(who)
    if object_numbers()[n.lower()] == {str(v['ID'])}: facts.append(f"{'technology' if kind == 'techs' else 'object'} number {v['ID']}")
    return f"{n}: {'; '.join(facts)}. Before technologies and civilization bonuses." + (f" The game says of it: {v['about']}" if v.get('about') else '')


# the game's own words for what a unit is weak against -> units of that sort
SORTS = {'Spearman-line': ('Pikeman', 'Halberdier'), 'Pikemen': ('Pikeman',), 'Camel Riders': ('Camel Rider',), 'Archery Units': ('Crossbowman',), 'Foot Archers': ('Crossbowman',), 'Ranged Soldiers': ('Crossbowman',),
         'Skirmishers': ('Skirmisher', 'Elite Skirmisher'), 'Mangonel-line': ('Mangonel',), 'Scorpions': ('Scorpion',), 'Siege Weapons': ('Mangonel',), 'Monks': ('Monk',), 'Cavalry': ('Knight',), 'units at close range': ('Knight',),
         'melee units': ('Knight',), 'Scout Cavalry-line': ('Light Cavalry',), 'Militia-line': ('Long Swordsman', 'Champion'), 'Infantry': ('Long Swordsman', 'Champion'), 'Gunners': ('Hand Cannoneer',), 'Eagle Warriors': ('Eagle Warrior',),
         'Mounted Archers': ('Cavalry Archer',), 'Fire Ships': ('Fire Ship',), 'Galleys': ('Galley',), 'Galley-line': ('Galley', 'War Galley'), 'Hulk-line': (), 'Demolition Ships': ('Demolition Ship',), 'other units': ()}


def weak_against(name):
    """(the game's words, [(unit, blows for one, or None for a Monk, who converts)])"""
    t = things()[name.lower()][2]
    words = re.search(r'Weak vs\.? ([^.]*)', t.get('about', ''))
    if not words: return '', []
    found = []
    for w in re.split(r', and |, | and ', words[1]):
        for n in SORTS.get(w.replace(' at long range', '').strip(), ()):
            v = things().get(n.lower())
            if v and n != name and n not in [f[0] for f in found]: found.append((n, None if n == 'Monk' else -(-t['HP'] // damage(v[2], t))))
    return words[1], found


def counter_notes(question):
    """For questions of play: what the game says a named unit is weak against, and what breaks a wall."""
    out, civs = [], costs.D['civs']
    targets = list(dict.fromkeys((n, k) for _, (n, k, v) in things_in(question) if k in ('units', 'buildings')))
    if re.search(r'\bwalls?\b', FENCE.sub(' ', question), re.I) and not any('Wall' in n for n, _ in targets): targets.append(('Stone Wall', 'buildings'))
    for name, kind in targets[:2]:
        t = things()[name.lower()][2]
        if kind == 'buildings':
            common = [(n, v) for n, k, v in things().values() if k == 'units' and sum(v['ID'] in c['Unit'] for c in civs.values()) > len(civs) / 4]
            best = sorted((-(-t['HP'] // damage(v, t)), n) for n, v in common if v.get('Attacks') and not any(a['Class'] == 16 for a in v['Armours']))[:7]
            out.append(f"What breaks a {name} with the fewest blows, among units that many civilizations have: " + ', '.join(f'{n} {b}' for b, n in best) + '. Villagers and foot soldiers need hundreds.' * (best[0][0] < 30 and 'Wall' in name))
            continue
        words, found = weak_against(name)
        if words: out.append(f"Advise this against the {name}, for the game says it is weak against {words}." + (' For example: ' + '; '.join(f"{n} ({'converts it' if b is None else f'{b} blows for one {name}'}, costs {costs.money({k: a for k, a in things()[n.lower()][2]['Cost'].items() if a})})" for n, b in found) + '.' if found else ''))
    return out


def civ_notes(question):
    """The bonuses of a civilization that is named, and what it lacks."""
    text, civs, out = FENCE.sub(' ', question), costs.D['civs'], []
    named = [c for c in civs if re.search(rf"\b(?:{c}|{re.sub('(?<=[a-z]{4})s$', '', c)})\b", text)]
    if not re.search(r'\b(civs?|civili[sz]ations?|bonus(es)?|unique|teams?|tech\w*|play\w*|good|strong|weak|best|better|have|get|counter|against|vs|about)\b', text, re.I): return out
    if not named: named = [c for c in civs if re.search(rf'\b{c}\b', text, re.I)]
    for c in named[:3]:
        out.append(f"The {c}, in the game's own words: " + civs[c]['about'].replace('\n', ' '))
        lacks = []
        for tree, kind in (('Unit', 'units'), ('Building', 'buildings'), ('Tech', 'techs')):
            for v in costs.D[kind].values():
                if v['ID'] not in civs[c][tree] and sum(v['ID'] in x[tree] for x in civs.values()) > .6 * len(civs): lacks.append(costs.WORDS[str(v['LanguageNameId'])])
        if lacks: out.append(f"The {c} do not have: {', '.join(sorted(set(lacks)))}.")
    return out


RANKS = (('Speed', r'fast\w*|slow\w*|quick\w*|speeds?', r'slow', 'speed in tiles a second'), ('HP', r'hit ?points|hp|toughest|health', r'fewest|least|lowest', 'hit points'),
         ('Range', r'range|farthest|furthest', r'shortest|least|lowest', 'range'), ('LineOfSight', r'line of sight|sees?', r'shortest|least|lowest', 'line of sight'),
         ('Attack', r'attack|strongest', r'weakest|least|lowest', 'attack shown on its card'), ('PierceArmor', r'pierce armou?r', r'least|lowest', 'pierce armour'), ('MeleeArmor', r'melee armou?r', r'least|lowest', 'melee armour'),
         ('TrainTime', r'train\w*', r'fastest|quickest|shortest|least', 'seconds to train'))


def rank_notes(question):
    """For "which unit is the fastest": the first eight of the game's table."""
    q = FENCE.sub(' ', question).lower()
    if not re.search(r'\b(units?|ships?|soldiers?)\b', q) or not re.search(r'\b(\w{3,}est|most|least|best|top)\b', q): return []
    hits = [r for r in RANKS if re.search(rf'\b({r[1]})\b', q)]
    for want in ('TrainTime', 'PierceArmor', 'MeleeArmor', 'LineOfSight'):
        if any(r[0] == want for r in hits): hits = [r for r in hits if r[0] == want]
    out = []
    sort, what = next(((c, w) for r, c, w in ((r'ships?', (16,), 'ships'), (r'infantry', (1,), 'infantry units'), (r'cavalry|mounted', (8, 30), 'mounted units'), (r'archers?', (15,), 'archers'), (r'siege', (20,), 'siege units')) if re.search(rf'\b({r})\b', q)), ((), 'units'))
    for field, _, low, words in hits[:1]:
        up = not re.search(low, q); best = {}
        for name, vs in namesakes('units').items():
            if sort and not any(a['Class'] in sort for v in vs for a in v.get('Armours', [])): continue
            x = max(v.get(field) or 0 for v in vs)
            if x: best[name] = x
        order = sorted(best.items(), key=lambda e: (-e[1] if up else e[1], e[0]))[:8]
        out.append(f"Of all {what} in the game's table, by {words}, {'highest' if up else 'lowest'} first: " + ', '.join(f'{n} {exact(x)}' for n, x in order) + '. Before technologies and civilization bonuses. The heroes of the scenario editor are not counted.')
    return out


def thing_notes(question):
    out, seen, found = [], set(), things_in(question)
    for _, (n, kind, v) in found:
        if n in seen: continue
        seen.add(n)
        out.append(portrait(n, kind, v))
    bought = [(c, n, v) for c, (n, kind, v) in found if c]
    if bought:
        bill = [(c, n, costs.times(c, {k: a for k, a in v['Cost'].items() if a and k in costs.ORDER})) for c, n, v in bought]
        out.append('Sum: ' + '; '.join(f'{c:,} × {n} = {costs.money(m)}' for c, n, m in bill if m) + (f'. Altogether {costs.money(costs.add(*[m for _, _, m in bill]))}.' if len(bill) > 1 else '.'))
    fighters = [(n, v) for _, (n, kind, v) in found if kind == 'units' and v.get('Attacks')]
    walls = [(n, v) for _, (n, kind, v) in found if kind == 'buildings' and v.get('HP')]
    for n, v in dict(fighters).items():
        for t, w in dict(walls).items():
            d = damage(v, w); hits = -(-w['HP'] // d)
            out.append(f"{n} against {t}: {d} damage a blow, so {hits} blows. Between the first blow and the last lie {hits - 1} pauses.")
    if not walls and len(dict(fighters)) == 2:
        (a, v), (b, w) = dict(fighters).items()
        for n, x, m, y in ((a, v, b, w), (b, w, a, v)):
            d = damage(x, y); out.append(f"{n} against {m}: {d} damage a blow, so {-(-y['HP'] // d)} blows.")
    return out


# ---------------------------------------------------------------- finding by subject
def stems(text):
    text = re.sub(r'([a-z])([A-Z])', r'\1 \2', text)
    out = []
    for w in re.findall(r'[a-z]{2,}', text.lower()):
        if w in COMMON: continue
        for end in ('ing', 'ies', 'es', 'ed', 's'):
            if w.endswith(end) and len(w) - len(end) >= 3: w = w[:-len(end)] + ('y' if end == 'ies' else ''); break
        out.append(w.rstrip('e'))
    return out


class Shelf:
    """A small search by words (BM25)."""
    def __init__(self, entries):                                  # entries: [(text to search, text to show)]
        self.entries = entries
        self.bags = [collections.Counter(stems(s)) for s, _ in entries]
        self.length = [sum(b.values()) for b in self.bags]
        self.mean = sum(self.length) / max(1, len(self.length))
        self.seen_in = collections.Counter(w for b in self.bags for w in b)

    def weight(self, w): return math.log(1 + (len(self.bags) - self.seen_in[w] + .5) / (self.seen_in[w] + .5))

    def find(self, question, most, least_shared=2, fits=lambda show: True):
        asked, scored = set(stems(question)), []
        whole = sum(self.weight(w) for w in asked) or 1
        for bag, length, (_, show) in zip(self.bags, self.length, self.entries):
            shared = [w for w in asked if w in bag]
            if len(shared) < least_shared or not fits(show): continue
            known = sum(self.weight(w) for w in shared) / whole
            scored.append((sum(self.weight(w) * bag[w] * 2.2 / (bag[w] + 1.2 * (.4 + .6 * length / self.mean)) for w in shared), known, show))
        return [(show, known) for _, known, show in sorted(scored, key=lambda s: -s[0])[:most]]


LESSONS = ('restored_v1', 'techniques_v1', 'sieges_v1', 'files_v1', 'erudition_v1', 'fog_v1', 'sense_v1', 'scripts_v1', 'companion_v1', 'companion_v2')


@functools.lru_cache(None)
def lesson_shelf():
    """Our own short lessons. Talk is left out, and so is features_v1 (30 December 2026: two of its three answers have faults)."""
    out = []
    for f in LESSONS:
        for line in (ROOT / f'training/{f}.jsonl').read_text(encoding='utf-8').splitlines():
            turns = [t['parts'][0]['text'] for t in json.loads(line)['contents']]
            if len(turns) == 2 and len(turns[1]) <= 2600: out.append((turns[0] + ' ' + turns[0] + ' ' + turns[1], f'Asked: {turns[0]}\nAnswered: {turns[1]}'))
    return Shelf(out)


@functools.lru_cache(None)
def name_shelf(kind):
    return Shelf([(f'{n} {n} {text}', f'`{n}`: {text}') for n, (k, text) in names().items() if k == kind and not text.startswith('XS constant') and 'Do Not Use' not in text])


@functools.lru_cache(None)
def example_shelf(kind):
    """Short pieces of real scripts: rules, functions and map blocks. A piece that our checker faults is left out."""
    places = {'per': ['projects/*/**/*.per', 'per/*.per'], 'xs': ['projects/*/**/*.xs'], 'rms': ['projects/*/**/*.rms', 'rms/Zetnus/*.rms']}[kind]
    shape = {'per': r'\(defrule\b.*?\n\)', 'xs': r'^(?:void|int|float|bool|rule) \w+[^;{]*\{\n.*?^\}', 'rms': r'^create_\w+[^\n{]*\{[^{}]*\}'}[kind]
    out = {}
    for f in dict.fromkeys(f for g in places for f in sorted(ROOT.glob(g))):
        text = f.read_text(encoding='utf-8', errors='replace').replace('\r', '')
        own = set(re.findall(r'#const\s+(\w+)|defconst\s+([\w-]+)', text))
        own = {w for pair in own for w in pair if w}
        for piece in re.findall(shape, text, re.S | re.M):
            words = set(re.findall(r'[\w-]+', piece))
            if len(piece) > 700 or '@' in piece or words & own or (kind == 'xs' and any(re.fullmatch(r'[A-Z][A-Z0-9_]+', w) for w in words)): continue
            out.setdefault(re.sub(r'\d+', 'N', re.sub(r'\s+', ' ', piece)).replace('easy', '').replace('hard', ''), (piece, f))   # one of each kind is enough
    fine = [(p, f) for p, f in out.values() if not {'per': per_faults, 'xs': xs_faults, 'rms': rms_faults}[kind](p)]
    bare = lambda p: re.sub(r'"[^"\n]*"', '', re.sub({'per': r';[^\n]*', 'xs': r'//[^\n]*|/\*.*?\*/', 'rms': r'/\*.*?\*/'}[kind], '', p, flags=re.S))
    return Shelf([(re.sub(r'\b(set_place_for_every_player|defrule|disable-self)\b', '', bare(p)).replace('_', ' '), f'```{kind}\n{p}\n```') for p, f in fine])


@functools.lru_cache(None)
def daily_bread(kind, most=10):
    """The commands that our own finished projects use most, each with its form."""
    files = [f for f in ROOT.glob(f'projects/*/**/*.{kind}') if 'first_version' not in f.parts and 'out' not in f.parts]
    seen = collections.Counter()
    for f in files:
        words = set(re.findall(r'[\w-]+', f.read_text(encoding='utf-8', errors='replace')))
        seen.update(w for w in words if names().get(w, ('',))[0] == kind and re.search(r'Write `|XS function', names()[w][1]) and w not in ('and', 'or', 'not', 'true', 'defrule', 'defconst'))
    return 'Used most often: ' + ', '.join('`' + re.search(r'`(.+?)`', names()[w][1]).group(1) + '`' for w, _ in sorted(seen.items(), key=lambda x: (-x[1], x[0]))[:most]) + '.'


def languages(question):
    """Which languages the question is about."""
    out = []
    marked = [k for k, _ in FENCE.findall(question)]
    if 'per' in marked or re.search(r'\bA\.?I\b|\.per\b|computer (player|opponent|enemy|ally)|\bdefrule\b|strategic number', question): out.append('per')
    if 'xs' in marked or re.search(r'\bxs\b|\bxs[A-Z]|\.xs\b', question, re.I if ' xs ' in question.lower() else 0): out.append('xs')
    if 'rms' in marked or re.search(r'\.?\brms\b|random map|\bmap\b|create_|terrain|<\w+_GENERATION>', question, re.I): out.append('rms')
    return out


PLAYS = re.compile(r"\b(beats?|beating|counters?|lose|losing|lost|wins?|too strong|too fast|attacks? me|attacking me|rush(?:es|ed)? me|defend against|kills? (?:me|my)|(?:his|her|their|enemy) (?:walls?|castles?|army|knights|archers|towers?))\b", re.I)
WANTS_WORK = re.compile(r'\b(write|make|build|mend|fix|add|create|script|rule|function|code)\b', re.I)
FORM = {
 'rms': 'Form of a map script: `<PLAYER_SETUP>`, `<LAND_GENERATION>`, `<ELEVATION_GENERATION>`, `<TERRAIN_GENERATION>`, `<CONNECTION_GENERATION>`, `<OBJECTS_GENERATION>`, in that order. Remarks are written `/* so */`; `//` is not a remark.',
 'per': 'Form of an AI rule: `(defrule (condition) => (action))`. Every condition and action stands in its own brackets. A comparison is written `(fact name >= 10)`. A rule acts again and again while its conditions hold, as training must; `(disable-self)` makes it act only once. Remarks begin with `;`.',
 'xs': 'Form of XS: `void name() { }`, or `rule name active minInterval 10 { }`. `minInterval` is in seconds. Lines end with `;`.'}


def look_up(question, most_letters=7000, own=False):
    """Notes for one question, the surest first. An empty text means that it is only talk.
    own: the question is itself one of our lessons, which must then not be shown to him with its answer."""
    out, told = [], set()
    def tell(n):
        if n in told or n not in names(): return
        told.add(n); out.append(f'`{n}`: {names()[n][1]}')
    code = '\n'.join(c for _, c in FENCE.findall(question))
    for w in names_in(question):
        if w in names(): tell(w)
        elif w.lower() in lower('rms'): tell(lower('rms')[w.lower()])
        elif not is_real(w) and not re.search(rf'(?<![\w-]){re.escape(w)}\s*(=|\()', code):
            near = nearest(w, kind_of(w))
            out.append(f"`{w}`: NOT in our tables, which list every {LANGUAGE[kind_of(w)]} name we know. Say that you know of no such name." + (f" Real names that look like it: {', '.join(f'`{n}`' for n in near)}." if near else ''))
    play = not (code or WANTS_WORK.search(question) or languages(question)) and PLAYS.search(question)
    advice = counter_notes(question) if play else []
    if play: out += ['This is about playing the game, not about making something. Give advice in plain words, and no script.'] + advice
    if not (advice and len(things_in(question)) < 2): out += thing_notes(question)      # else he copies the table and forgets the advice
    out += rank_notes(question) + civ_notes(question) + number_notes(question)
    about = languages(question)
    broken = faults(question, asked=True) if code else []
    if broken: out.append('Our checker read the script in the question and found:\n' + '\n'.join('- ' + f for f in broken))
    work = WANTS_WORK.search(FENCE.sub(' ', question)) or code
    if work:
        for k in about: out.append(FORM[k] + ('' if k == 'rms' else ' ' + daily_bread(k)))
    invented = any('NOT in our tables' in n for n in out)
    lessons = [] if invented or (play and any(n.startswith(('Advise', 'What breaks')) for n in out)) else [(s, k) for s, k in lesson_shelf().find(FENCE.sub(' ', question), 2, fits=lambda s: not (play and '```' in s) and (not code or re.search(r'```|create_\w+|\(defrule|\bxs[A-Z]', s)) and not (own and s.startswith(f'Asked: {question}\n')) and (not about or set(about) & set(languages(s)))) if k >= .5]
    for show, _ in lessons: out.append('From our lessons.\n' + show)
    if work or not out:
        for k in about or []:
            for show, known in name_shelf(k).find(FENCE.sub(' ', question), 6, 1):
                n = re.match(r'`([^`]+)`', show).group(1)
                if known >= .12: tell(n)
        for k in about:
            wanted = ' '.join([FENCE.sub(' ', question)] + [n for _, (n, _, _) in things_in(question)] + [n for n in told if names()[n][0] == k and n not in question][:3])
            shown = example_shelf(k).find(wanted, 3, 1)
            if shown: out.append('Examples from real scripts. Learn the form from them; the names and numbers must fit the question.\n' + '\n'.join(s for s, _ in shown))
    kept, size = [], 0
    for note in out:                                              # a note is given whole or not at all
        if size + len(note) > most_letters: continue
        kept.append(note); size += len(note)
    return '\n\n'.join(kept)


# ---------------------------------------------------------------- reading his work
def guess(kind, code):
    if kind.lower() in ('rms', 'xs', 'per'): return kind.lower()
    if kind.lower() in ('python', 'py', 'json', 'xml', 'html', 'bash', 'sh', 'js', 'javascript', 'lua', 'csv'): return None
    if '(defrule' in code: return 'per'
    if re.search(r'^\s*(?:import|from) \w+', code, re.M): return None               # Python that writes a map
    if re.search(r'^\s*(?:<[A-Z_]+>|create_\w+)', code, re.M): return 'rms'
    if re.search(r'\bxs[A-Z]\w+\(', code): return 'xs'
    return None


@functools.lru_cache(None)
def used_names():
    """Objects and terrains that no table lists, but that at least five of the collected maps use without defining them."""
    return {r['name'] for r in rows('knowledge/rms/names_in_use.csv')}


def rms_faults(code):
    out = []
    whole = '<' in code
    for level, line, msg in check_rms.check(code):
        if not whole and msg.endswith(' in None'): continue        # a piece shown without its heading
        if level == 'unknown' and check_rms.is_number(msg): continue  # it belongs to the wrong word before it
        if level == 'name' and msg.split()[0] in used_names(): continue
        if level == 'unknown':
            near = nearest(msg, 'rms') if kind_of(msg) else []
            if msg == '//': msg = '`//` is not a remark in map scripts; write `/* so */`'
            else: msg = f'`{msg}` is not a map command' + (f"; real names like it: {', '.join(near)}" if near else '')
        elif level == 'misplaced':
            word = msg.split()[0].lower()
            if word in names(): msg = f"`{word}` does not belong in {msg.split(' in ')[-1]}: take that line out. " + names()[word][1].split('. ')[1] + '.'
        elif msg.endswith(' is never closed') and msg.split()[0] in ('if', 'start_random'):
            msg = f"the `{msg.split()[0]}` is never closed: write `{'endif' if msg.startswith('if') else 'end_random'}` on a line of its own, after the last thing that depends on it"
        out.append(f'Line {line}: {msg}')
    if whole:
        bare = re.sub(r'/\*.*?\*/', ' ', code, flags=re.S)
        given = set(re.findall(r'\bland_id\s+(\S+)', bare))
        for n in dict.fromkeys(re.findall(r'\bplace_on_specific_land_id\s+(\d+)', bare)):
            if n not in given and '#include' not in bare: out.append(f'`place_on_specific_land_id {n}` needs a land with `land_id {n}`, and there is none')
    return out


@functools.lru_cache(None)
def parameters():
    return {r['command']: r['parameters'].split() for r in rows('knowledge/ai/commands.csv')}


def per_faults(code):
    text = re.sub(r'"[^"\n]*"', '""', re.sub(r';[^\n]*', '', code))
    out, table = [], names()
    if text.count('(') != text.count(')'): out.append(f"{text.count('(')} opening brackets but {text.count(')')} closing ones")
    for body in re.split(r'\(\s*defrule\b', text)[1:]:
        if '=>' not in body: out.append('a rule has no `=>` between its conditions and its actions')
    for w, given in re.findall(r'\(\s*([a-z][\w-]*)((?:\s+[^\s()]+)*)\s*\)', text):
        form = parameters().get(w, [])
        if form.count('compareOp') == 1 and len(given.split()) == len(form):
            sign = given.split()[form.index('compareOp')]
            if not re.fullmatch(r'[a-z]*:?(?:[<>]=?|[!=]=|=|less-than|less-or-equal|greater-than|greater-or-equal|equal|not-equal)', sign): out.append(f"`({w}{given})` is not right: the form is `({w} {' '.join(form)})`, for example with `>=` in the place of compareOp")
        elif form.count('compareOp') == 1 and given.strip(): out.append(f"`({w}{given})` has {len(given.split())} values, but the form is `({w} {' '.join(form)})`")
    own = set(re.findall(r'\(\s*defconst\s+([\w-]+)', text))
    for w in dict.fromkeys(re.findall(r'\(\s*([a-zA-Z][\w-]*)', text)):
        if w not in table and w not in WORDS_OF_AI:
            out.append(f"`{w}` is not an AI command" + (f"; real names like it: {', '.join(nearest(w, 'per'))}" if nearest(w, 'per') else ''))
    for w in dict.fromkeys(re.findall(r'\bsn-[\w-]+', text)):
        if w not in table and w not in own: out.append(f"`{w}` is not a strategic number" + (f"; real ones like it: {', '.join(nearest(w, 'per'))}" if nearest(w, 'per') else ''))
    return out


def xs_faults(code):
    text = re.sub(r'"[^"\n]*"', '""', re.sub(r'//[^\n]*|/\*.*?\*/', '', code, flags=re.S))
    out = [f'{text.count(a)} `{a}` but {text.count(b)} `{b}`' for a, b in ('()', '{}') if text.count(a) != text.count(b)]
    own = set(re.findall(r'\b(?:void|int|float|bool|string|vector|rule)\s+(\w+)', text))
    for w in dict.fromkeys(re.findall(r'\b(?:xs|c)[A-Z]\w+', text)):
        if w not in names() and w not in own:
            out.append(f"`{w}` is not in XS" + (f"; real names like it: {', '.join(nearest(w, 'xs'))}" if nearest(w, 'xs') else ''))
    return out


# ---------------------------------------------------------------- sense: right names in the right place, and still a mistake
# Each of these was held against the real scripts in rms/, Reference/ and per/ first: tests/test_sense.py.
MINES = ('GOLD', 'STONE', 'FORAGE')
CHATS = r'\((?:up-)?chat-(?:to|local)[\w-]*'


def rms_sense(code, question=''):
    bare, out = re.sub(r'/\*.*?\*/', ' ', code, flags=re.S), []
    several = re.search(r'\b(two|three|four|five|several|many|more|\d+|extra|second)\b[^.?!\n]{0,20}\btown cent(?:er|re)s?', FENCE.sub(' ', question), re.I)
    for name, block in re.findall(r'\bcreate_object\s+(\S+)[^{}]*\{([^{}]*)\}', bare):
        said = {m[1]: int(m[2]) for m in re.finditer(r'\b([a-z_]+)\s+(\d+)\b', block)}
        each, near, far = 'set_place_for_every_player' in block, said.get('min_distance_to_players', 0), said.get('max_distance_to_players')
        if name == 'TOWN_CENTER' and each and said.get('number_of_objects', 1) > 1 and not several:
            out.append(f"`number_of_objects {said['number_of_objects']}` gives every player {said['number_of_objects']} Town Centers at the start: take that line out")
        if name == 'TOWN_CENTER' and each and near >= 10:
            out.append(f'`min_distance_to_players {near}` pushes the Town Center {near} tiles away from the middle of its own land: write only `max_distance_to_players 0`')
        if far is not None and near > far: out.append(f'{name}: the least distance, {near}, is greater than the greatest, {far}, so there is no place that fits')
        if name in MINES and each and 'set_gaia_object_only' not in block:
            out.append(f'{name} is placed for every player without `set_gaia_object_only`: add that line, as real maps do')
    for name in ('TOWN_CENTER', 'VILLAGER', 'SCOUT'):
        for after in re.findall(rf'\bcreate_object\s+{name}\b\s*(?:endif\s*)?(\{{[^{{}}]*\}})?', bare):
            if 'set_place_for_every_player' not in after and 'land_id' not in after and 'if ' not in after:
                out.append(f'`create_object {name}` does not say whose it is or where: give it a block with `set_place_for_every_player`')
    if re.search(r"\b(my|his|her|their|player'?s'?|everyone'?s?|enemy|enemies)\b[^.?!\n]{0,20}\b(walls?|castles?|towers?|villagers?|town cent)", FENCE.sub(' ', question), re.I) and re.search(r'\beffect_amount\s+GAIA_SET_ATTRIBUTE\b', bare):
        out.append('`GAIA_SET_ATTRIBUTE` changes only what belongs to nobody. For what belongs to the players, write `SET_ATTRIBUTE`')
    for who, amount in re.findall(r'\beffect_amount\s+GAIA_SET_ATTRIBUTE\s+(\w+)\s+ATTR_HITPOINTS\s+(\d+)', bare) + re.findall(r'\beffect_amount\s+SET_ATTRIBUTE\s+(\w+)\s+ATTR_HITPOINTS\s+(\d+)', bare):
        found = things().get({'wall': 'stone wall'}.get(who.lower(), who.lower().replace('_', ' ')))
        if found and found[2].get('HP') == int(amount): out.append(f'a {found[0]} already has {int(amount):,} hit points, so that line changes nothing: choose another number')
    if '<PLAYER_SETUP>' in bare and re.search(r'create_object\s+TOWN_CENTER\b', bare) and not re.search(r'VILLAGER|#include|#const|nomad', bare, re.I) and not re.search(r'villager', question, re.I):
        out.append('the players have a Town Center and no villagers: add `create_object VILLAGER`')
    return out


def per_sense(code, question=''):
    text, out = re.sub(r'"[^"\n]*"', '""', re.sub(r';[^\n]*', '', code)), []
    for body in re.split(r'\(\s*defrule\b', text)[1:]:
        if '=>' not in body: continue
        when, then = body.split('=>', 1)
        once = 'disable-self' in then or 'timer' in body
        if re.search(CHATS, then) and not once and re.fullmatch(r'(?:\s*\((?:true|(?:game-time|current-age)\s+(?:>=?|==|greater-than|greater-or-equal|equal)\s+[\w-]+)\))+\s*', when):
            out.append('a rule sends its message again and again, for its condition stays true: add `(disable-self)` as its last action')
        for deed in ('build', 'train', 'research'):
            for what in re.findall(rf'\({deed}\s+([\w-]+)\s*\)', then):
                if f'can-{deed}' not in when and all(w in names() for w in re.findall(r'\((can-[\w-]+)', when)): out.append(f'`({deed} {what})` stands in a rule that never asks whether it is possible: add `(can-{deed} {what})` to its conditions')
        if not re.search(r'\((?:or|not|and|nor|nand|xor)\b', when):
            low, high = {}, {}
            for fact, sign, n in re.findall(r'\(([a-z][\w-]*(?:\s+[a-z][\w-]*)?)\s+(<=?|>=?|less-than|greater-than|less-or-equal|greater-or-equal)\s+(\d+)\s*\)', when):
                n = int(n)
                if sign[0] in '>g': low[fact] = max(low.get(fact, -1), n + (sign in ('>', 'greater-than')))
                else: high[fact] = min(high.get(fact, 10 ** 9), n - (sign in ('<', 'less-than')))
            for fact in low:
                if low[fact] > high.get(fact, 10 ** 9): out.append(f'a rule can never fire: `{fact}` cannot be at least {low[fact]} and at most {high[fact]} at once')
    if len(re.findall(r'\(\s*defrule\b', text)) > 1:
        started, heard = set(re.findall(r'\((?:up-set-|enable-)timer\s+([\w-]+)', text)), set(re.findall(r'\(timer-triggered\s+([\w-]+)', text))
        for t in sorted(heard - started): out.append(f'a rule waits for the timer `{t}`, but nothing starts it: some rule needs `(enable-timer {t} 60)`')
    return out


def xs_sense(code, question=''):
    text, out = re.sub(r'"[^"\n]*"', '""', re.sub(r'//[^\n]*|/\*.*?\*/', '', code, flags=re.S)), []
    for m in re.finditer(r'\brule\s+(\w+)([^{};]*)\{', text):
        depth, i = 1, m.end()
        while depth and i < len(text): depth += {'{': 1, '}': -1}.get(text[i], 0); i += 1
        body, pause = text[m.end():i], re.search(r'\bminInterval\s+(\d+)', m[2])
        pause = int(pause[1]) if pause else 1
        if 'xsChatData' in body and pause < 15 and not re.search(r'\bif\b|\bswitch\b|xsDisable(?:Self|Rule)', body):
            out.append(f"the rule `{m[1]}` writes to the chat every {'second' if pause < 2 else f'{pause} seconds'}: raise `minInterval`, put the message in an `if`, or end it with `xsDisableSelf();`")
    return out


BOAST = re.compile(r"\bI(?:'ve| have)? (?:have )?(?:(?:already|also|just|personally|myself) )?(?:tested|tried|run|ran|playtested|played|watched|seen) (?:it|this|them|both|(?:the|my|these|your) (?:maps?|scripts?|scenarios?|rules?|files?))\b[^.!?\n]*", re.I)
NOT_SO = re.compile(r"\b(?:if|when|once|until|as though|as if|wish|not|never|cannot|before|say(?:ing)?|claim(?:ed)?|that)\b[^.!?\n]{0,30}$", re.I)


def prose_sense(prose):
    out = [f'you say "{m[0].strip()}", but you cannot run the game: say that you have only read it' for m in BOAST.finditer(prose) if not NOT_SO.search(prose[:m.start()][-60:]) and not re.search(r'\bnot (?:run|tested|tried)|through for|(?:our|the) (?:program|checker)|with (?:our|the) check|in python', m[0], re.I)]
    said = [re.sub(r'\W+', ' ', s).strip().lower() for s in re.split(r'[.!?\n]+', prose)]
    if any(said.count(s) >= 3 and len(s) > 25 for s in set(said)): out.append('you say the same sentence three times: say each thing once, and stop')
    if re.search(r"\bI(?: am|'m) not (?:a|an) (?:program|machine|AI|computer)\b(?! that)", prose): out.append('you say that you are not a program, but you are one')
    return out


def sense(kind, code, question=''): return list(dict.fromkeys({'rms': rms_sense, 'per': per_sense, 'xs': xs_sense}[kind](code, question)))


DENIAL = re.compile(r'(?:there is no|no such \w+ as|know of no|find no)\s+`([^`]+)`|`([^`]+)`\s+(?:does not exist|is not (?:a|an) (?:real|map|XS|AI|known)|is not real)', re.I)


def faults(text, question='', asked=False):
    """What is wrong in the scripts of a text and, for an answer, in the names that its sentences use."""
    out = []
    for kind, code in FENCE.findall(text):
        kind = guess(kind, code)
        if kind: out += {'rms': rms_faults, 'per': per_faults, 'xs': xs_faults}[kind](code) + sense(kind, code, question)
    if asked: return list(dict.fromkeys(out))
    if text.count('```') % 2: out.append('a script is not finished: its closing ``` is missing')
    own = set(re.findall(r'[\w#-]+', '\n'.join(c for _, c in FENCE.findall(text + '\n' + question))))
    prose = FENCE.sub(' ', text)
    out += prose_sense(prose)
    denied = {w for pair in DENIAL.findall(prose) for w in pair if w}
    for w in denied:
        if w in names(): out.append(f'You deny `{w}`, but it is real: {names()[w][1]}')
    for w in names_in(text):
        if w in own or w in denied or is_real(w) or w in question or not looks_like_ours(w): continue
        out.append(f"your text names `{w}`, which is not in our tables" + (f"; real names like it: {', '.join(nearest(w, kind_of(w)))}" if nearest(w, kind_of(w)) else ''))
    return list(dict.fromkeys(out))


# ---------------------------------------------------------------- the whole reply
def with_notes(question, notes):
    if not notes: return question
    return ('Notes from your library. They are right, and they outrank your memory. Use what answers the question, leave out the rest, '
            f'and do not mention the notes.\n\n{notes}\n\n---\nThe question:\n\n{question}')


def sent_back(found):
    listing = '\n'.join('- ' + f for f in found[:12])
    return f'Our checker read this and found:\n{listing}\n\nWrite the whole answer again with these faults mended. Do not mention the checker or the first attempt.'


def take_out(answer):
    """When he will not do it himself: remove from his map scripts the lines that stand in a block where they do nothing.
    Returns the answer and the lines removed."""
    taken = []
    def clean(m):
        if guess(m[1], m[2]) != 'rms': return m[0]
        lines = m[2].split('\n')
        wrong = {n: msg.split()[0].lower() for level, n, msg in check_rms.check(m[2]) if level == 'misplaced' and not msg.endswith(' in None')}
        for n, word in wrong.items():
            line = lines[n - 1].strip()
            if line.lower().split()[:1] == [word] and not set(line) & set('{}*'):      # a line of its own, not one that opens a block
                taken.append(line); lines[n - 1] = None
        return m[0].replace(m[2], '\n'.join(l for l in lines if l is not None))
    return FENCE.sub(clean, answer), taken


SEAL = 'Vitruvio Factum'          # the last line of a map of his own, and only of a whole one
SIGNED = re.compile(r'/\*\s*Vitruvio Factum\s*\*/')
NEEDED = (('LAND_GENERATION', r'\bbase_terrain\b|\bcreate_(?:player_lands|land)\b', 'the land'), ('TERRAIN_GENERATION', r'\bcreate_terrain\b', 'the woods and the ground'),
          ('OBJECTS_GENERATION', r'\bcreate_object\s+TOWN_CENTER\b', 'the town centers'), ('OBJECTS_GENERATION', r'\bcreate_object\s+VILLAGER\b', 'the villagers'), ('OBJECTS_GENERATION', r'\bcreate_object\s+GOLD\b', 'the gold'),
          ('OBJECTS_GENERATION', r'\bcreate_object\s+STONE\b', 'the stone'), ('OBJECTS_GENERATION', r'\bcreate_object\s+(?:FORAGE|DEER|BOAR|SHEEP)\b', 'the food'), ('OBJECTS_GENERATION', r'\bcreate_object\s+RELIC\b', 'the relics'))


def unfinished(code):
    """Why this script is not a whole map of our own: what is never closed, and what was never written. [] if it is whole."""
    bare, out = re.sub(r'/\*.*?\*/', ' ', code, flags=re.S), []
    if '/*' in bare: out.append('a remark is never closed')
    if bare.count('{') != bare.count('}'): out.append('a block is never closed')
    count = lambda w: len(re.findall(rf'(?<![\w#]){w}\b', bare))
    if count('if') != count('endif'): out.append('an `if` is never closed')
    if count('start_random') != count('end_random'): out.append('a `start_random` is never closed')
    here = {}
    for name, inside in re.findall(r'<(\w+)>([^<]*)', bare): here[name] = here.get(name, '') + inside
    return out + [f'{what} {"is" if what in ("the land", "the gold", "the stone", "the food") else "are"} missing' for section, want, what in NEEDED if not re.search(want, here.get(section, ''))]


def whole(code):
    """A map may be handed over as his own only if nothing is missing and the signature is its last line: a cut between two blocks shows in nothing else."""
    return not unfinished(code) and bool(re.search(SIGNED.pattern + r'\s*\Z', code))


def once(answer):
    """If he begins to go round in circles, his answer ends where the circle begins."""
    seen, last, script = {}, 0, FENCE.sub(lambda m: '#' * len(m[0]), answer)
    for m in re.finditer(r'[^.!?\n]+[.!?\n]*\s*', script):
        s = re.sub(r'\W+', ' ', m[0]).strip().lower()
        if len(s) <= 25: continue
        seen.setdefault(s, []).append(m.start())
        if len(seen[s]) == 3: return answer[:min(p[1] for p in seen.values() if len(p) > 1)].rstrip()
    return answer


PART_ONLY = re.compile(r'(?i)\b(?:parts? of|(?:land|object|terrain|player|setup)s? (?:part|section)|sections?|start of|snippet|one line|rules?|functions?|triggers?|scenario|how (?:do|does|can|would)|what (?:is|does|are)|example)\b')
def wants_map(question, answer=''):
    """Is a whole map asked for, and not a part of one, a mending or advice? What he wrote helps to tell: a land and its objects together are meant to be a map."""
    words = FENCE.sub(' ', question)
    if '```' in question: return bool('<LAND_GENERATION>' in question and '<OBJECTS_GENERATION>' in question and re.search(r'(?i)\bwhole thing|\bfinish|\bcomplete|\bmissing|\ball of it', words))
    if PART_ONLY.search(words): return False
    if '<LAND_GENERATION>' in answer and '<OBJECTS_GENERATION>' in answer: return True
    asks = re.search(r'(?i)\b(?:make|write|build|create|generate|design|want|need|love|like|request|please)\b', words) or '?' not in words
    return bool(re.search(r'(?i)\bmaps?\b', words) and asks and '`' not in words and not re.search(r'(?i)\bhow\b', words))


def half_done(answer, question):
    """What shows that his answer is not finished: it broke off, or the map that was asked for is not whole."""
    if answer.count('```') % 2: return ['your answer broke off before its end. Write the whole script again, to the last line']
    maps = [c for k, c in FENCE.findall(answer) if guess(k, c) == 'rms'] if wants_map(question, answer) else []
    lost = unfinished(max(maps, key=len)) if maps else []
    return [f"the map is not finished: {', '.join(lost)}. Write all of it again, from the first section to the last line `/* {SEAL} */`"] if lost else []


def sign(answer, question):
    """The signature, set by the program under a whole map of his own if he forgot it, and taken away from one that is not whole."""
    def one(m):
        if guess(m[1], m[2]) != 'rms': return m[0]
        ok = not unfinished(m[2])
        if SIGNED.search(m[2]): return m[0] if ok else m[0].replace(m[2], SIGNED.sub('', m[2]).rstrip() + '\n')
        return m[0].replace(m[2], m[2].rstrip() + f'\n\n/* {SEAL} */\n') if ok and wants_map(question, answer) else m[0]
    return FENCE.sub(one, answer)


def keep_map(answer, folder):
    """Saves a whole, signed map as a file of its own and returns its path; None if there is none."""
    code = next((c for k, c in FENCE.findall(answer) if guess(k, c) == 'rms' and whole(c)), None)
    if not code: return None
    name = '_'.join(re.findall(r'[A-Za-z0-9]+', (re.match(r'\s*/\*([^\n]*)', code) or [0, ''])[1])[:5]) or 'map'; folder = Path(folder); folder.mkdir(parents=True, exist_ok=True); n = 1
    while (folder / (name + (f'_{n}' if n > 1 else '') + '.rms')).exists(): n += 1
    file = folder / (name + (f'_{n}' if n > 1 else '') + '.rms'); file.write_text(code, encoding='utf-8'); return file


def reply(ask, talk, question, tries=2):
    """talk is the conversation so far, without notes. He answers, the checkers read it, and he may mend it `tries` times."""
    notes = look_up(question)
    start = [{'role': 'system', 'content': SYSTEM}] + list(talk) + [{'role': 'user', 'content': with_notes(question, notes)}]
    answer = once(ask(start)); found = half_done(answer, question) + faults(answer, question)
    weigh = lambda a, f: len(f) + 100 * bool(half_done(a, question))          # an unfinished one is worse than any fault
    best, rounds = (weigh(answer, found), answer, found), 0
    while found and rounds < tries:
        rounds += 1
        answer = once(ask(start + [{'role': 'assistant', 'content': answer}, {'role': 'user', 'content': sent_back(found)}]))
        found = half_done(answer, question) + faults(answer, question)
        if weigh(answer, found) < best[0] and answer.strip(): best = (weigh(answer, found), answer, found)
    answer, taken = take_out(best[1]) if best[2] else (best[1], [])
    left = half_done(answer, question) + faults(answer, question) if taken else best[2]
    if taken and weigh(answer, left) < best[0]: best = (weigh(answer, left), answer, left)
    else: taken = []
    lost = half_done(best[1], question)
    if lost:          # half a map is never handed over
        return {'answer': f"I did not finish this, and I will not hand you half of it: {lost[0].split('. ')[0]}. Ask me for it again in fewer words, or ask in the workshop, where I build a map part by part.", 'faults': [], 'notes': notes, 'mended': rounds, 'taken_out': [], 'withheld': best[1]}
    return {'answer': sign(best[1], question), 'faults': best[2], 'notes': notes, 'mended': rounds, 'taken_out': taken}


if __name__ == '__main__':
    print(look_up(' '.join(sys.argv[1:])) or '(nothing: this is only talk)')
