"""The great map: one script of 100,000 characters or more, written chapter by chapter.

    import great
    made = great.build(ask, wish, Path('my_map'), chapters=30)
He first writes the table of contents. Then he writes one chapter at a time. Before each, the program shows him what he needs of the chapters
before: which `if` is still open, the names that exist, the actor areas that are taken, and the last lines. It checks each chapter
before it is joined, sends it back if need be, and never hands out a map that lacks one: an unfinished map stays a list of chapters to go on with.
"""
import collections, json, re
from pathlib import Path
import doctor as D, library
NUMBER = re.compile(r'-?\d+(\.\d+)?$')
NAME = re.compile(r'[A-Z][A-Z0-9_]{2,}$')
SECTIONS = ['PLAYER_SETUP', 'LAND_GENERATION', 'ELEVATION_GENERATION', 'CLIFF_GENERATION', 'TERRAIN_GENERATION', 'CONNECTION_GENERATION', 'OBJECTS_GENERATION']


# ---------------------------------------------------------------- what the script says so far
def state(text):
    """{'section', 'open': [if ...], 'names': {name: value or ''}, 'areas': {number: what stands there}, 'inside': a { or a lot is open}"""
    words, *_ = D.lex(text); out = {'section': '', 'open': [], 'names': {}, 'areas': {}, 'inside': False}; brace = lot = 0; head = ''
    for i, w in enumerate(words):
        t = w.text; nxt = words[i + 1].text if i + 1 < len(words) else ''
        if re.fullmatch(r'<\w+>', t): out['section'] = t[1:-1]
        elif t == 'if': out['open'].append(f'if {nxt}')
        elif t == 'elseif' and out['open']: out['open'][-1] = f'elseif {nxt}'
        elif t == 'else' and out['open']: out['open'][-1] = 'the else of ' + out['open'][-1].removeprefix('the else of ').split(' ', 1)[-1]
        elif t == 'endif' and out['open']: out['open'].pop()
        elif t == 'start_random': lot += 1
        elif t == 'end_random': lot -= 1
        elif t == '{': brace += 1
        elif t == '}': brace -= 1
        elif t in ('#define', '#const', 'create_object_group'): out['names'][nxt] = words[i + 2].text if t == '#const' and i + 2 < len(words) else ''
        elif t == 'create_object': head = nxt
        elif t == 'actor_area' and brace: out['areas'].setdefault(nxt, head)
    out['inside'] = brace > 0 or lot > 0; return out


def steps(text):
    """Places where a chapter may end: [(character, how many ifs are open)], at ends of lines, outside every block, lot and remark"""
    words, _, notes, *_ = [*D.lex(text), [], []][:4]; out = []; brace = lot = deep = 0
    for a, b in zip(words, [*words[1:], None]):
        t = a.text; brace += (t == '{') - (t == '}'); lot += (t == 'start_random') - (t == 'end_random'); deep += (t == 'if') - (t == 'endif')
        if brace or lot or t in ('if', 'elseif', '#define', '#undefine', '#const', 'percent_chance') or b and b.text == '{': continue          # a head and its block stay together
        gap = text[a.end:b.at if b else len(text)]
        if b is None: out.append((len(text), deep)); break
        if '\n' not in gap: continue
        # remarks before the next word belong to what follows, so the chapter ends at the first line break
        first = gap.index('\n') + 1
        if gap[:first].count('/*') == gap[:first].count('*/'): out.append((a.end + first, deep))
    return out


def chapters(text, about=6500, most=11000):
    """The script cut into chapters that joined give it back, letter for letter."""
    ends, out, at = steps(text), [], 0
    while at < len(text):
        room = [(e, d) for e, d in ends if at < e <= at + most]
        if not room: e = next((e for e, _ in ends if e > at), len(text))
        elif len(text) - at <= about * 1.3 and ends[-1][0] == len(text): e = len(text)
        else:
            def worth(x):
                e, d = x; after = text[e:e + 300].lstrip(); new = re.match(r'<\w+>|/\* ?[-=*]{6,}', after)
                return abs(e - at - about) / about + .5 * d - (.9 if new and after[0] == '<' else .45 if new else 0)
            e = min(room, key=worth)[0]
        out.append(text[at:e]); at = e
    return out


# ---------------------------------------------------------------- the table of contents
def tell(names, most=6):
    c = list(collections.Counter(names)); return ', '.join(c[:most]) + (f' and {len(c) - most} more' if len(c) > most else '')
def heading(chapter, before):
    """One line that says what a chapter holds, read from the chapter itself"""
    words = [w.text for w in D.lex(chapter)[0]]; here = [w[1:-1] for w in words if re.fullmatch(r'<\w+>', w)]; section = here or [before['section'] or 'before the first section']; got = collections.defaultdict(list)
    for a, b in zip(words, words[1:]):
        if a in ('create_object', 'create_terrain', 'create_elevation', 'create_land', 'create_player_lands', 'create_cliff', 'create_connect_all_players_land', 'create_connect_teams_lands', 'create_connect_all_lands', 'create_connect_same_land_zones'): got[a].append(b)
        elif a in ('#define', '#const'): got[a].append(b)
        elif a in ('if', 'elseif'): got['if'].append(b)
        elif a == 'effect_amount': got[a].append(b)
    bits = []
    if got['#const'] or got['#define']: bits.append(f"{len(got['#const']) + len(got['#define'])} name{'s' * (len(got['#const']) + len(got['#define']) > 1)} ({tell(got['#const'] + got['#define'], 4)})")
    if got['effect_amount']: bits.append(f"{len(got['effect_amount'])} change{'s' * (len(got['effect_amount']) > 1)} to the game with `effect_amount`")
    if got['create_player_lands']: bits.append('the lands of the players')
    if got['create_land']: bits.append(f"{len(got['create_land'])} other land{'s' * (len(got['create_land']) > 1)}")
    if got['create_elevation']: bits.append('hills')
    if any(w.startswith('min_number_of_cliffs') for w in words): bits.append('cliffs')
    if got['create_terrain']: bits.append(f"{len(got['create_terrain'])} patch{'es' * (len(got['create_terrain']) > 1)} of ground ({tell(got['create_terrain'])})")
    if any(k.startswith('create_connect') for k in got): bits.append('roads')
    if got['create_object']: bits.append(f"{len(got['create_object'])} object{'s' * (len(got['create_object']) > 1)} ({tell(got['create_object'])})")
    if got['if']: bits.append(f"asks for {tell(got['if'], 4)}")
    return f"{' and '.join(dict.fromkeys(section))}: {'; '.join(bits) or 'remarks and small settings'}"


def contents_question(wish, n):
    return (f'We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: {wish}\n\n'
            f'Write no script yet. Give the table of contents: {n} numbered lines, in the order of the file. Each names its section, a colon, and what the chapter holds. '
            'The names of the map come first, then the sections in the order of the game: ' + ', '.join(SECTIONS) + '. Every player must get a Town Center, villagers and a king for Regicide.')


def read_contents(text):
    out = [m[1].strip() for m in re.finditer(r'^\s*\d+[.)]\s*(.{15,})$', text, re.M)]
    return out


def contents_faults(lines, n):
    out = []; order = [i for l in lines for i, s in enumerate(SECTIONS) if s in l.split(':')[0]]
    if len(lines) != n: out.append(f'there are {len(lines)} lines, and {n} were asked for')
    if order != sorted(order): out.append('the sections are not in the order of the game')
    for s in ('PLAYER_SETUP', 'LAND_GENERATION', 'OBJECTS_GENERATION'):
        if SECTIONS.index(s) not in order: out.append(f'no chapter is for {s}')
    if len(set(lines)) < len(lines): out.append('two chapters are the same')
    return out


# ---------------------------------------------------------------- one chapter
def needed(text, names):
    """Of the names that exist, those that stand nearest to what comes: the latest first"""
    return [f'{n}{" = " + v if v else ""}' for n, v in reversed(list(names.items()))]
def near(contents, k, n=4):
    """The table, with only the neighbours of this chapter in full, so that the question stays short"""
    return '\n'.join(f'{i}. {l if abs(i - k) <= n else l.split(":")[0] + ": " + re.sub(r"[(;].*", "", l.split(":", 1)[-1]).strip()}' for i, l in enumerate(contents, 1))
def chapter_question(wish, contents, k, text, uses=()):
    """What he sees before he writes chapter k (from 1). `uses`: names to put first in the list, when they are known."""
    s = state(text); names = [x for x in needed(text, s['names'])]; first = [x for x in names if x.split(' = ')[0] in uses]; rest = [x for x in names if x not in first]; shown = (first + rest)[:max(24, len(first))]
    areas = list(s['areas'].items())[-20:]; last = text[-900:]; last = last[last.find('\n') + 1:].strip('\n') if len(text) > 900 else text.strip('\n')
    out = [f'We write one large random map for Age of Empires II: Definitive Edition, chapter by chapter; a program joins them. The wish: {wish}\n\nThe table of contents:\n{near(contents, k)}']
    if text:
        out.append(f'The script has {len(text):,} characters so far and stands in {"<" + s["section"] + ">" if s["section"] else "no section yet"}.' + (' Still open: ' + ', then '.join(f'`{x}`' for x in s['open']) + '.' if s['open'] else ' No `if` is open.'))
        if shown: out.append('Names that exist: ' + ', '.join(shown) + (f', and {len(names) - len(shown)} more' if len(names) > len(shown) else '') + '.')
        if areas: out.append('Actor areas that are taken: ' + ', '.join(f'{a} ({o})' for a, o in areas) + '.')
        out.append(f'The last lines:\n```rms\n{last}\n```')
    out.append(f'Write chapter {k} of {len(contents)}, and only that: {contents[k - 1]}\nClose every block that you open.')
    return '\n\n'.join(out)


def chapter_faults(chapter, before, known=None):
    """What would hurt when this chapter is joined to the script before it"""
    known = known or D.load_known() if hasattr(D, 'load_known') else known or library.check_rms.load_names(); out = []; s = state(before); joined = state(before + '\n' + chapter)
    if not chapter.strip(): return ['the chapter is empty']
    if joined['inside']: out.append('a block `{ }` or a lot `start_random` is left open at the end: the chapter was cut off or not closed')
    if chapter.count('/*') != chapter.count('*/'): out.append('a remark is opened and not closed, or closed and not opened')
    words = [w.text for w in D.lex(chapter)[0]]; deep = len(s['open'])
    for w in words:
        deep += (w == 'if') - (w == 'endif')
        if deep < 0: out.append('there is an `endif` too many'); break
    here = [w[1:-1] for w in words if re.fullmatch(r'<\w+>', w)]
    if here and s['section'] in SECTIONS and any(h in SECTIONS and SECTIONS.index(h) < SECTIONS.index(s['section']) for h in here): out.append(f'it goes back to an earlier section than <{s["section"]}>')
    own = set(joined['names']); strange = []
    for a, b in zip(words, words[1:]):
        if a in ('create_object', 'create_terrain', 'terrain_type', 'base_terrain', 'second_object', 'terrain_to_place_on', 'replace_terrain') and NAME.match(b) and b not in own and b.lower() not in known: strange.append(b)
    if strange: out.append('these names exist neither in the game nor in the script so far: ' + ', '.join(dict.fromkeys(strange)))
    return out


def sent_back(found): return 'This chapter cannot be joined yet:\n' + '\n'.join('- ' + f for f in found[:6]) + '\n\nWrite the whole chapter again, mended.'


# ---------------------------------------------------------------- the whole work
def code_of(answer):
    """The script between the marks. Without the closing mark the answer was broken off, and then there is none."""
    m = re.search(r'```\w*[ \t]*\n(.*?)\n[ \t]*```', answer, re.S); return m[1].strip('\n') if m else ''
def build(ask, wish, folder, chapters=24, tries=3, say=print):
    """Writes the map into the folder, chapter by chapter, and goes on where it stopped. {'file', 'chapters', 'characters'}; 'file' is None while a chapter is missing."""
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True); note = folder / 'great.json'; done = json.loads(note.read_text(encoding='utf-8')) if note.exists() else {'wish': wish, 'contents': [], 'chapters': []}; keep = lambda: note.write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding='utf-8')
    if not done['contents']:
        talk = [{'role': 'user', 'content': contents_question(wish, chapters)}]
        for _ in range(tries):
            answer = ask(talk); lines = read_contents(answer); found = contents_faults(lines, chapters)
            if not found: break
            talk += [{'role': 'assistant', 'content': answer}, {'role': 'user', 'content': 'The table cannot stand yet:\n' + '\n'.join('- ' + f for f in found) + '\n\nWrite all lines again.'}]
        else: say('The table of contents did not succeed. Nothing was written.'); return {'file': None, 'chapters': 0, 'characters': 0, 'why': found}
        done['contents'] = lines; keep()
    for k in range(len(done['chapters']) + 1, len(done['contents']) + 1):
        text = '\n\n'.join(done['chapters']); talk = [{'role': 'user', 'content': chapter_question(done['wish'], done['contents'], k, text)}]
        for _ in range(tries):
            answer = ask(talk); code = code_of(answer); found = chapter_faults(code, text) if code else ['there is no script between ``` marks, or its end is missing']
            if k == len(done['contents']) and not found and state(text + '\n' + code)['open']: found = ['an `if` is still open at the end of the map']
            if not found: break
            talk = talk[:1] + [{'role': 'assistant', 'content': answer}, {'role': 'user', 'content': sent_back(found)}]
        else: say(f'Chapter {k} did not succeed: {found[0]}. The {k - 1} before it are kept. Run this again to go on.'); return {'file': None, 'chapters': k - 1, 'characters': len(text), 'why': found}
        done['chapters'].append(code); keep(); say(f'Chapter {k} of {len(done["contents"])}: {len(code):,} characters')
    text = '\n\n'.join(done['chapters']) + f'\n\n/* {library.SEAL} */\n'; file = folder / 'great_map.rms'; file.write_text(text, encoding='utf-8'); say(f'The map is whole: {len(text):,} characters.'); return {'file': str(file), 'chapters': len(done['chapters']), 'characters': len(text)}
