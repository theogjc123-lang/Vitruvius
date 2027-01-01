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


NEEDS = [(r'\bcreate_player_lands\b|\bassign_to(?:_player)?\b', 'the lands of the players'), (r'\bcreate_object\s+KING\b', 'the king for Regicide')]
def lacks(text):
    """What a map of his own still needs before it may be handed over"""
    bare = re.sub(r'/\*.*?\*/', ' ', text, flags=re.S); return library.unfinished(text) + [f'{what} {"are" if what.startswith("the lands") else "is"} missing' for want, what in NEEDS if not re.search(want, bare)]


def own_faults(chapter, before, contents, k, earlier):
    """What his own chapters must keep to, besides chapter_faults: the real giants may do otherwise"""
    out = []; line = contents[k - 1]; promised = [s for s in SECTIONS if s in line.split(':')[0]]; here = re.findall(r'^\s*<(\w+)>', chapter, re.M); now = state(before)['section']
    gone = [s for s in promised if s not in here and s != now]
    if gone: out.append('the chapter must stand in ' + ' and '.join(f'<{s}>' for s in gone) + ', so write that line first')
    early = [h for h in here if h in SECTIONS and promised and SECTIONS.index(h) > max(map(SECTIONS.index, promised))]
    if early: out.append(f'<{early[0]}> belongs to a later chapter')
    same = lambda c: re.sub(r'\s+', ' ', re.sub(r'/\*.*?\*/', ' ', c, flags=re.S)).strip()
    if not same(chapter): out.append('it holds only remarks')
    elif same(chapter) in map(same, earlier): out.append(f'it is the same as chapter {[same(c) for c in earlier].index(same(chapter)) + 1}')
    if promised and 'LAND_GENERATION' in promised and not any('LAND_GENERATION' in l.split(':')[0] for l in contents[k:]) and not re.search(NEEDS[0][0], before + chapter): out.append('this is the last chapter on the land, and the players have none yet: `create_player_lands` is missing')
    return out


def closed(chapter, before):
    """(the chapter with every `if` closed that it opened itself, how many the program had to close)"""
    n = len(state(before + '\n' + chapter)['open']) - len(state(before)['open']); return (chapter.rstrip() + '\n' + '\n'.join(['endif'] * n), n) if n > 0 else (chapter, 0)


def make_contents(ask, wish, n, had=None, tries=3):
    """(lines, faults). A table with the right sections, but with somewhat more or fewer lines than asked, is accepted in the end."""
    first = contents_question(wish, n) + (f'\n\nThis table we have already. Give another, with other ideas:\n' + '\n'.join(f'{i}. {l}' for i, l in enumerate(had, 1)) if had else ''); talk = [{'role': 'system', 'content': library.SYSTEM}, {'role': 'user', 'content': first}]; spare, found = [], []
    for _ in range(tries):
        answer = ask(talk); lines = read_contents(answer); found = contents_faults(lines, n)
        if not found: return lines, []
        if lines and not contents_faults(lines, len(lines)) and .6 * n <= len(lines) <= 1.5 * n: spare = spare or lines
        talk = talk[:2] + [{'role': 'assistant', 'content': answer[:9000]}, {'role': 'user', 'content': 'The table cannot stand yet:\n' + '\n'.join('- ' + f for f in found) + '\n\nWrite all lines again.'}]
    return spare, [] if spare else found


def build(ask, wish, folder, chapters=24, tries=3, say=print, contents=None, own=True):
    """Writes the map into the folder, chapter by chapter, and goes on where it stopped. {'file', 'chapters', 'characters', 'why'}; 'file' is None while anything is missing.
    own=False: a real giant is written down again, whose chapters may leave an `if` open for the next."""
    folder = Path(folder); folder.mkdir(parents=True, exist_ok=True); note = folder / 'great.json'; done = json.loads(note.read_text(encoding='utf-8')) if note.exists() else {'wish': wish, 'contents': contents or [], 'chapters': [], 'failed': {}, 'notes': []}
    def keep(): new = note.with_suffix('.new'); new.write_text(json.dumps(done, ensure_ascii=False, indent=1), encoding='utf-8'); new.replace(note)          # a stop in the middle of writing spoils nothing
    def end(why, file=None): return {'file': file, 'chapters': len(done['chapters']), 'characters': len('\n\n'.join(done['chapters'])), 'why': why}
    if not done['contents']:
        done['contents'], found = make_contents(ask, wish, chapters, tries=tries)
        if found: say('The table of contents did not succeed. Nothing was written.'); return end(found)
        keep()
    def write(k):
        """One chapter, or why not"""
        text = '\n\n'.join(done['chapters']); question = chapter_question(done['wish'], done['contents'], k, text); last = k == len(done['contents']); before = done['failed'].get(str(k), 0); found = []
        for again in range(2):          # he answers the same question always in the same way, so after a failure it is asked in another
            n = before + again; talk = [{'role': 'system', 'content': library.SYSTEM}, {'role': 'user', 'content': question + (f'\n\nThis chapter failed {n} time{"s" * (n > 1)}. Write it shorter and simpler: at most {max(3, 12 - 3 * n)} blocks, each one closed, and only names that exist.' if n else '')}]
            for _ in range(tries):
                answer = ask(talk); code = code_of(answer); found = chapter_faults(code, text) if code else ['there is no script between ``` marks, or its end is missing: your answer broke off. Write less']
                if code and not found and own:
                    found = own_faults(code, text, done['contents'], k, done['chapters'])
                    if not found:
                        code, n_closed = closed(code, text)
                        if n_closed: done['notes'].append(f'Chapter {k}: the program closed {n_closed} `if`.')
                if last and not own and not found and state(text + '\n' + code)['open']: found = ['an `if` is still open at the end of the map']
                if not found: done['chapters'].append(code); keep(); say(f'Chapter {k} of {len(done["contents"])}: {len(code):,} characters, {len(text) + len(code):,} in all'); return []
                talk = talk[:2] + ([{'role': 'assistant', 'content': answer}, {'role': 'user', 'content': sent_back(found)}] if len(answer) < 9000 else [{'role': 'assistant', 'content': '(too long)'}, {'role': 'user', 'content': sent_back(found) + ' Shorter.'}])
        done['failed'][str(k)] = before + 2; keep(); return found
    while True:
        for k in range(len(done['chapters']) + 1, len(done['contents']) + 1):
            found = write(k)
            if found: say(f'Chapter {k} did not succeed: {found[0]}. The {k - 1} before it are kept. Run this again to go on.'); return end(found)
        text = '\n\n'.join(done['chapters']); missing = lacks(text) if own else []; extra = [l for l in done['contents'] if l.startswith('OBJECTS_GENERATION: what is still missing')]
        if not missing: break
        late = [m.split(' is ')[0].split(' are ')[0] for m in missing if re.search(r'town|villager|gold|stone|food|relic|king', m)]
        if len(late) < len(missing) or len(extra) == 2: say('The map is not whole: ' + ', '.join(missing) + '. So it is not handed over.'); return end(missing)
        done['contents'].append(f'OBJECTS_GENERATION: what is still missing{" after all" * len(extra)}: {", ".join(late)}'); keep(); say('One more chapter is needed: ' + ', '.join(late))
    if own:          # what the Map Doctor can mend for certain, he mends; the map must be as whole after it as before
        healed = D.mend(text); sick = lambda t: sum(f.kind == D.BROKEN for f in D.examine(t))
        if healed['done'] and not lacks(healed['text']) and sick(healed['text']) < sick(text): text = healed['text'].strip(); done['notes'] += [f'The Map Doctor, line {l}: {w}' for l, w, _ in healed['done'][:40]]; keep()
    file = folder / 'great_map.rms'; file.write_text(text + f'\n\n/* {library.SEAL} */\n', encoding='utf-8'); say(f'The map is whole: {len(text):,} characters.'); return {**end([], str(file)), 'characters': len(text)}


def report(folder, size='MEDIUM_MAP', players=4):
    """What stands in the finished map, in plain words, and a sketch of it: (text, picture or None)"""
    import survey
    folder = Path(folder); text = (folder / 'great_map.rms').read_text(encoding='utf-8'); done = json.loads((folder / 'great.json').read_text(encoding='utf-8')); sick = [f for f in D.examine(text) if f.kind == D.BROKEN]; kinds = collections.Counter(re.findall(r'\b(create_\w+)', re.sub(r'/\*.*?\*/', ' ', text, flags=re.S))); picture = folder / 'sketch.png'
    try: survey.sketch(text, picture, size, players)
    except Exception: picture = None          # a sketch is only an extra
    out = [f'# {done["wish"]}', f'{len(text):,} characters in {len(done["chapters"])} chapters. {sum(kinds.values())} blocks: ' + ', '.join(f'{n} {k}' for k, n in kinds.most_common()) + '.', '**Nobody has played it yet.** The programs read scripts; only the game knows whether the map is good. Make it ten times before you show it to friends.',
           '## The chapters\n\n' + '\n'.join(f'{i}. {l} ({len(c):,} characters)' for i, (l, c) in enumerate(zip(done['contents'], done['chapters']), 1))]
    if done.get('notes'): out.append('## What the programs mended\n\n' + '\n'.join('- ' + n for n in done['notes']))
    out.append('## What the Map Doctor still finds\n\n' + ('\n'.join(f'- Line {f.line}: {f.what}' for f in sick[:30]) or 'Nothing broken.')); said = '\n\n'.join(out) + '\n'; (folder / 'report.md').write_text(said, encoding='utf-8'); return said, picture
