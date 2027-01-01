"""Old maps for the Definitive Edition. Two things, kept apart:

  keep      what DE reads otherwise than the old game did is rewritten, so that the map plays as it was made
  improve   what Zetnus's guide advises for DE: even hills, round distances, gold that is not stuck in a wood

Every rule comes from the chapter "Updating an Old Map for DE" of the guide; 2 tiles is the distance the game's own DE maps in rms/misc use most.
What needs a person's judgement is only told. `convert(text, level)` changes nothing else."""
import collections, functools, re
import doctor, library, survey
from doctor import EACH, GAIA, lex

Change = collections.namedtuple('Change', 'level line what edits')          # level: keep, improve, yours
KEEP, IMPROVE, YOURS = 'keep', 'improve', 'yours'
SEEN = '/* Converted for the Definitive Edition by the Map Doctor. */'          # a second visit must not turn the hills over again
Block = collections.namedtuple('Block', 'section name things line open inside close free')
RES = {'gold', 'stone', 'berries'}


@functools.lru_cache(None)
def only_de(): return {r['name'] for r in library.rows('knowledge/rms/de_commands.csv') if r['versions'] == 'DE only'}


def blocks(text):
    words = lex(text)[0]; out, section, heads, i = [], '', [], 0; commands = doctor.tables()[0]
    while i < len(words):
        w = words[i]; key = w.text.lower(); i += 1
        if re.fullmatch(r'<[A-Z_]+>', w.text): section, heads = w.text[1:-1], []
        elif key.startswith('create_') and key in commands: heads.append((key, words[i].text if i < len(words) and words[i].text not in '{}' else '', w.line))
        elif w.text == '{':
            j = i
            while j < len(words) and words[j].text != '}': j += 1
            if j < len(words) and heads: inside = words[i:j]; out.append(Block(section, heads[-1][0], [h[1] for h in heads], heads[0][2], w, inside, words[j], not any(x.text in ('if', 'start_random') for x in inside)))
            heads = []; i = j + 1
        elif key not in doctor.check_rms.GLOBAL and key in commands and not w.text.isupper(): heads = []
    return out


def has(b, *names): return any(w.text in names for w in b.inside)
def value(b, name):
    """The one number behind this word, or None if there is none or more than one."""
    got = {b.inside[i + 1].text for i, w in enumerate(b.inside[:-1]) if w.text == name}
    return int(got.pop()) if len(got) == 1 and re.fullmatch(r'-?\d+', next(iter(got))) else None
def add(text, b, *lines):
    """The edit that puts these lines at the end of the block."""
    a = doctor.start_of_line(text, b.close.at)
    if text[a:b.close.at].strip(): return (b.close.at, b.close.at, ' '.join(lines) + ' ')
    first = next((w for w in b.inside), None); pad = re.match(r'[ \t]*', text[doctor.start_of_line(text, first.at):])[0] if first and first.line != b.open.line else '  '
    return (a, a, ''.join(f'{pad or "  "}{l}\n' for l in lines))


def era(text):
    """('old' or 'DE', why we think so)"""
    if SEEN in text: return 'DE', 'the Map Doctor has converted it before'
    words = {w.text for w in lex(text)[0]}; new = sorted((only_de() | {'DE_AVAILABLE', '#includeXS', 'DE_GAME_AGE2'}) & words)
    if new: return 'DE', f'it already uses `{new[0]}`, which only the Definitive Edition knows'
    up = sorted({'weather_type', 'terrain_state', 'UP_AVAILABLE', 'UP_EXTENSION'} & words)
    return 'old', f'it uses `{up[0]}`, which belongs to UserPatch' if up else 'it uses nothing that only the Definitive Edition knows'


def changes(text, level=IMPROVE, made_for=''):
    """Every change for this script. `made_for`: 'old' or 'DE' if the person knows it."""
    out, every, words = [], blocks(text), lex(text)[0]; text_words = [w.text for w in words]; old = (made_for or era(text)[0]) == 'old' and SEEN not in text; tell = lambda line, what: out.append(Change(YOURS, line, what, ()))
    objects = [b for b in every if b.name == 'create_object']; kinds = lambda b: {survey.kind_of(t) for t in b.things}; lower = text.lower()
    if old:
        for b in every:
            if b.name == 'create_elevation':
                scale = [w for w in b.inside if w.text in ('set_scale_by_size', 'set_scale_by_groups')]; other = {'set_scale_by_size': 'set_scale_by_groups', 'set_scale_by_groups': 'set_scale_by_size'}
                if scale:
                    lone = scale[:-1] if b.free else []; edits = [doctor.without(text, w.at, w.end) for w in lone] + [(w.at, w.end, other[w.text]) for w in scale if w not in lone]
                    out.append(Change(KEEP, b.line, 'Hills: `set_scale_by_size` and `set_scale_by_groups` did each other\'s work in the old game, and DE does what they say. I changed them over, so that the hills come out as they used to.' + (' Where both stood, only the last one counts, so the other is gone.' if lone else ''), tuple(edits)))
            if b.name == 'create_terrain' and not has(b, 'base_terrain', 'base_layer'):
                out.append(Change(KEEP, b.line, 'Woods and ground: this `create_terrain` names no `base_terrain`. The old game took grass, and DE for years did not, so that whole forests went missing (mended in February 2026). I wrote `base_terrain GRASS`.', (add(text, b, 'base_terrain GRASS'),)))
        heads = [i for i, w in enumerate(words) if w.text == '<CONNECTION_GENERATION>']
        for i in heads:
            end = next((w.at for w in words[i + 1:] if re.fullmatch(r'<[A-Z_]+>', w.text)), len(text)); laid, need = set(), False
            for b in every:
                if not b.name.startswith('create_connect') or not words[i].at < b.open.at < end: continue
                turn = [(b.inside[k + 1].text, b.inside[k + 2].text) for k, w in enumerate(b.inside[:-2]) if w.text == 'replace_terrain']; plain = [b.inside[k + 1].text for k, w in enumerate(b.inside[:-1]) if w.text == 'default_terrain_replacement']
                need |= bool(laid & {a for a, c in turn if a != c}); laid |= {c for a, c in turn if a != c} | set(plain)
            if need and 'accumulate_connections' not in text_words:
                out.append(Change(KEEP, words[i].line, 'Ways: a later connection here builds on the ground that an earlier one laid. DE no longer allows that by itself. `accumulate_connections` brings the old behaviour back.', ((words[i].end, words[i].end, '\naccumulate_connections'),)))
        ids = new_numbers(); shown = {t for b in objects for t in b.things} | {words[i + 1].text for i, w in enumerate(words[:-1]) if w.text == 'second_object'}; effects = {words[i + k].text for i, w in enumerate(words) if w.text in ('effect_amount', 'effect_percent', 'guard_state') for k in (1, 2) if i + k < len(words)}
        for i, w in enumerate(words[:-2]):
            if w.text == '#const' and words[i + 2].text in ids and words[i + 1].text in shown and words[i + 1].text not in effects:
                v = words[i + 2]; out.append(Change(KEEP, w.line, f'Numbers: object {v.text} ({ids[v.text][1]}) has the new number {ids[v.text][0]} in DE. The numbers from 900 to 999 now also mean classes of units.', ((v.at, v.end, ids[v.text][0]),)))
        for i, w in enumerate(words):
            if w.text == 'weather_type': tell(w.line, '`weather_type` is not known in DE. It changes only the looks. In DE the light comes from `color_correction` in `<TERRAIN_GENERATION>`: `CC_WINTER`, `CC_AUTUMN`, `CC_DESERT`, `CC_MISTY` and others. Choose the one you like.')
            if w.text == 'terrain_state': tell(w.line, '`terrain_state` is not known in DE. If it let players build on shallows, that no longer works; the guide says `effect_amount` can change what a terrain allows.')
            if w.text in ('ENABLE_TECH', 'GAIA_ENABLE_TECH'): tell(w.line, f'`{w.text}` no longer exists in DE: its place was given to another effect. `MODIFY_TECH` can do its work.')
        for b in every:
            soil = next((b.inside[i + 1].text for i, w in enumerate(b.inside[:-1]) if w.text == 'terrain_type'), '')
            if 'land' in b.name and has(b, 'base_elevation') and (value(b, 'base_elevation') or 0) > 0 and survey.drawing.sea(soil): tell(b.line, 'This land is water with a `base_elevation`. UserPatch could raise water; DE cannot, so it will lie flat.')
        if re.search(r'wololo', lower) or '_WK' in text:
            moved = [f'`{words[i + 1].text}`' for i, w in enumerate(words[:-2]) if w.text == '#const' and words[i + 2].text in ('11', '16', '20', '33', '38', '41')]
            if moved: tell(1, f"The map names WololoKingdoms, and there the terrains 11, 16, 20, 33, 38 and 41 meant other ground than in DE. Look at {', '.join(moved[:8])}.")
        neutral = [b for b in objects if EACH not in [w.text for w in b.inside] and has(b, 'min_distance_to_players') and kinds(b) & {'gold', 'stone', 'relic'}]
        if neutral and any(b.name == 'create_land' and not has(b, 'assign_to_player', 'assign_to') for b in every): tell(neutral[0].line, '`min_distance_to_players` once kept things away from *all* lands. In DE it counts only the lands of players, so free gold and relics may now lie on the other lands too. Keep it if you like that.')
        if {'UP_AVAILABLE', 'UP_EXTENSION'} & set(text_words): tell(next(w.line for w in words if w.text in ('UP_AVAILABLE', 'UP_EXTENSION')), 'Parts of this map stand under `if UP_AVAILABLE` or `if UP_EXTENSION`. The guide lists these as signs of UserPatch; DE has its own, `DE_AVAILABLE`. I do not know for certain that DE obeys the others, so generate the map and see whether those parts are there.')
    included = sorted({words[i + 1].text for i, w in enumerate(words[:-1]) if w.text.lower() in ('#include_drs', '#include')} - {'random_map.def'})
    if included: tell(next(w.line for w in words if w.text.lower().startswith('#include')), f"The map takes in {', '.join(f'`{x}`' for x in included[:5])}. I cannot see into files of the game, so I changed nothing in them.")
    sizes = [s for s in survey.SIZES if s in text_words]
    if 2 <= len(sizes) < 7 and 'GIGANTIC_MAP' not in sizes and not re.search(r'\belse\b', text): tell(1, 'The map has settings for some sizes only, and none for the largest ones (`GIGANTIC_MAP`, `LUDIKRIS_MAP`), with no `else` to catch them. On those sizes something will be missing.')
    towns = [b for b in objects if 'TOWN_CENTER' in b.things and has(b, EACH)]
    if level == IMPROVE:
        for b in every:
            if b.name == 'create_elevation' and not has(b, 'enable_balanced_elevation'): out.append(Change(IMPROVE, b.line, 'Hills: `enable_balanced_elevation` takes away most of their leaning to the south.', (add(text, b, 'enable_balanced_elevation'),)))
        walls = [b for b in objects if has(b, EACH) and any(re.search(r'WALL|PALISADE|GATE', t) for t in b.things)]; cliffs = '<CLIFF_GENERATION>' in text_words
        wooded = any(survey.drawing.wood(words[i + 1].text) for i, w in enumerate(words[:-1]) if w.text in ('base_terrain', 'terrain_type') and not any(b.open.at < w.at < b.close.at and b.name not in ('create_land', 'create_player_lands') for b in every))
        if walls: tell(walls[0].line, 'The towns have walls, and walls are square. So I left the distances square too, as the guide advises.')
        if wooded: tell(1, 'The land of this map is forest itself. So I did not tell the gold to keep away from trees: it might find no place at all.')
        for b in objects:
            k = kinds(b) - {None}; near, far = value(b, 'min_distance_to_players'), value(b, 'max_distance_to_players'); mine = has(b, EACH); new, why = [], []
            if not k: continue
            if mine and not walls and far is not None and far - (near or 0) >= 2 and not has(b, 'set_circular_placement'): new.append('set_circular_placement'); why.append('the distance from the town is now a circle, so nobody\'s lies far off in a corner')
            if k <= RES and not wooded and not has(b, 'avoid_forest_zone', 'place_on_forest_zone'): new.append('avoid_forest_zone 2'); why.append('it stays 2 tiles from trees')
            if k <= RES and cliffs and not has(b, 'avoid_cliff_zone'): new.append('avoid_cliff_zone 2'); why.append('it stays 2 tiles from cliffs')
            if new: names = ', '.join(c for n, _, c, _ in survey.KINDS if n in k); out.append(Change(IMPROVE, b.line, f"{names.capitalize()}: {'; '.join(why)}.", (add(text, b, *new),)))
        if towns and 'KING' not in text_words and 'REGICIDE' not in text_words and not included:
            i = max(i for i, w in enumerate(words) if w.text == '<OBJECTS_GENERATION>') if '<OBJECTS_GENERATION>' in text_words else None; depth, at = 0, None
            for w in words[:i] if i else []: depth += (w.text in ('if', 'start_random')) - (w.text in ('endif', 'end_random'))
            if i and not depth:
                j = next((k for k in range(i + 1, len(words)) if re.fullmatch(r'<[A-Z_]+>', words[k].text)), len(words)); at = words[j - 1].end
                if not sum((w.text in ('if', 'start_random')) - (w.text in ('endif', 'end_random')) for w in words[i:j]):
                    out.append(Change(IMPROVE, words[i].line, 'Regicide: nobody had a King, and then everyone loses at once in that mode. Now each player gets one, in Regicide only.', ((at, at, f'\n\n/* a King for each player, in Regicide only */\nif REGICIDE\ncreate_object KING {{\n  {EACH}\n  min_distance_to_players 7\n  max_distance_to_players 9\n}}\nendif'),)))
    if objects and not towns and not included and 'force_nomad_treaty' not in text_words and any('VILLAGER' in b.things for b in objects): tell(1, 'This is a nomad map. In DE you may add `force_nomad_treaty` to `<PLAYER_SETUP>`: no fighting until everyone has a Town Center, or for 5 minutes. Tournaments often leave it out, so the choice is yours.')
    return out


@functools.lru_cache(None)
def new_numbers():
    """{old number: (new number, name)} for the objects of the 900s, where one name stands once among the old and once among the new."""
    rows = library.rows('knowledge/units/objects.csv'); at = lambda a, b: collections.Counter(r['name'] for r in rows if r['id'].isdigit() and a <= int(r['id']) < b and r['game_mode'] == 'standard'); old, new = at(900, 1000), at(1300, 1400)
    number = {(r['name'], int(r['id']) >= 1300): r['id'] for r in rows if r['id'].isdigit() and (900 <= int(r['id']) < 1000 or 1300 <= int(r['id']) < 1400) and r['game_mode'] == 'standard'}
    return {number[n, False]: (number[n, True], n) for n in old if old[n] == 1 and new.get(n) == 1}


def convert(text, level=IMPROVE, made_for='', lines=None):
    """{'text', 'done': [Change], 'yours': [Change], 'era': (old or DE, why)}. Lines are told as in the script that came in, or after `lines`."""
    lines = lines or list(range(1, text.count('\n') + 2)); got = changes(text, level, made_for); place = lambda n: lines[min(n, len(lines)) - 1]
    new, _ = doctor.apply(text, [e for c in got for e in c.edits], lines)
    if any(c.edits for c in got) and SEEN not in text: new = SEEN + '\n' + new
    told = [c._replace(line=place(c.line)) for c in got]
    return {'text': new, 'done': [c for c in told if c.edits], 'yours': [c for c in told if not c.edits], 'era': (made_for, 'you said so') if made_for else era(text)}
