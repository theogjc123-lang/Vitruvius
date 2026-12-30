"""Build the tables in knowledge/ from their sources.

Usage: build_id_dictionary.py AIREF_JSON RMS_GUIDE_TXT TERRAINS_PY
  AIREF_JSON    output of extract_airef.mjs
  RMS_GUIDE_TXT "Updated New RMS Guide (v1.7.0).doc" saved as plain text
  TERRAINS_PY   AoE2ScenarioParser/datasets/terrains.py (read as text, never run)
"""
import collections, csv, html, json, pathlib, re, sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
OUT = ROOT / 'knowledge'
airef = json.load(open(sys.argv[1], encoding='utf-8'))
guide = [l.strip() for l in open(sys.argv[2], encoding='cp1252')]
terrains = open(sys.argv[3], encoding='utf-8').read()


def text(v):
    v = re.sub(r'<br\s*/?>', ' / ', str(v if v is not None else ''))
    v = re.sub(r'</p>\s*<p>', ' ', v)
    return ' '.join(html.unescape(re.sub(r'<[^>]+>', '', v)).split())


def write(path, header, rows):
    with open(OUT / path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header)
        w.writerows(rows)
    print(f'{path}: {len(rows)} rows')


def ids(raw):
    """'4' -> [('', 4)];  'WK: 223<br>DE: 1010' -> [('WK', 223), ('DE', 1010)]"""
    raw = str(raw).strip()
    if re.fullmatch(r'\d+', raw):
        return [('', int(raw))]
    found = re.findall(r'(WK|DE):?\s*(\d+)', raw)
    if len(found) != 2:
        raise ValueError(f'unknown ID format: {raw!r}')
    return [(v, int(i)) for v, i in found]


FLAGS = [('aok', 'AoK'), ('tc', 'TC'), ('wk', 'WK'), ('de', 'DE')]


def versions(row, only):
    return only or ' '.join(n for k, n in FLAGS if row.get(k) == 1)


def civ(row):
    return text(row.get('civ', ''))


# Objects and technologies
objects, techs = [], []
for key, mode in (('objectsArray', 'standard'), ('objectsArrayROR', 'return_of_rome'), ('objectsArrayChr', 'chronicles')):
    for group in airef[key]:
        for r in group:
            for only, i in ids(r['id']):
                objects.append([i, text(r['name']), mode, versions(r, only) if mode == 'standard' else '',
                                text(r['aiName']), text(r['class']).replace('foarge', 'forage'), text(r['building']),
                                r['age'], civ(r), text(r['notes'])])
for key, mode in (('techsArray', 'standard'), ('techsArrayROR', 'return_of_rome'), ('techsArrayChr', 'chronicles')):
    for group in airef[key]:
        for r in group:
            for only, i in ids(r['id']):
                techs.append([i, text(r['name']), mode, versions(r, only) if mode == 'standard' else '',
                              text(r.get('aiName', '')), text(r['building']), r['age'], civ(r), text(r['notes'])])
objects = sorted(map(list, dict.fromkeys(map(tuple, objects))), key=lambda r: (r[2], r[0]))
techs = sorted(map(list, dict.fromkeys(map(tuple, techs))), key=lambda r: (r[2], r[0]))
write('units/objects.csv', 'id name game_mode versions ai_name class building age civilization notes'.split(), objects)
write('technologies/technologies.csv', 'id name game_mode versions ai_name building age civilization notes'.split(), techs)

# RMS object constants: the adex table compared with airef and with #const lines in our scripts
adex = json.load(open(ROOT / 'Tools/adex-master/res/halfon-data/halfon-de.json', encoding='utf-8'))['units_buildings']
de = collections.defaultdict(list)
for r in objects:
    if r[2] == 'standard' and 'DE' in r[3].split():
        de[r[0]].append(r[1])
consts, seen = collections.defaultdict(collections.Counter), set()
for base in ('rms', 'Reference'):
    for p in sorted((ROOT / base).rglob('*')):
        if p.suffix.lower() not in ('.rms', '.rms2') or not p.is_file():
            continue
        b = p.read_bytes()
        if b'\0' in b or b in seen:
            continue
        seen.add(b)
        t = re.sub(r'/\*.*?(\*/|\Z)', ' ', b.decode('latin-1'), flags=re.S)
        for name, i in set(re.findall(r'#const\s+(\S+)\s+(-?\d+)(?!\S)', t)):
            consts[name][int(i)] += 1
terrain_names = {int(i): n for n, i in re.findall(r'^    ([A-Z][A-Z0-9_]*) = (\d+)\s*$', terrains, flags=re.M)}


def words(s):
    return set(re.findall('[a-z]+', s.lower())) - {'the', 'a', 'of', 'dlc'}


def same_name(a, b):
    """Same words in any order, or one name contained in the other once spaces are removed."""
    a, b = words(a), words(b)
    x, y = ''.join(sorted(''.join(a))), ''.join(sorted(''.join(b)))
    return bool(a and b) and (a <= b or b <= a or x == y)


rows = []
for i, r in adex.items():
    name = r.get('rms_const')
    if not name:
        continue
    i = int(i)
    label = r.get('localised_name') or ''
    ref = ' | '.join(de.get(i, []))
    const_words = words(name.replace('_', ' '))
    flat = ''.join(re.findall('[a-z]+', re.sub('^DLC_', '', name).lower()))
    flat_terrain = terrain_names.get(i, '').replace('_', '').lower()
    if (len(const_words) > 1 and const_words == words(terrain_names.get(i, '').replace('_', ' '))) \
            or (len(flat) >= 6 and flat in flat_terrain) \
            or (not label and not ref and i in terrain_names):
        status = 'terrain_not_object'
    elif name.endswith('_CLASS'):
        status = 'class_not_object'
    elif not ref and label and not any(w[:4] in label.lower().replace(' ', '') for w in const_words):
        status = 'check_name'
    elif not ref:
        status = 'single_source'
    elif any(same_name(label or name.replace('_', ' '), x) for x in de[i]):
        status = 'two_sources_agree'
    else:
        status = 'check_name'
    other = ' '.join(f'{k}({n})' for k, n in consts[name].most_common() if k != i)
    rows.append([name, i, label, ref, status, consts[name][i], other])
rows.sort(key=lambda r: r[1])
write('rms/object_constants.csv', 'constant id adex_name airef_de_name status scripts_agreeing other_ids_in_scripts'.split(), rows)
print('  ', dict(collections.Counter(r[4] for r in rows)), 'with other IDs:', sum(1 for r in rows if r[6]))

# Terrain: classic RMS names from the guide, DE names from AoE2ScenarioParser
start = next(n for n, l in enumerate(guide) if l == 'BEACH' and guide[n + 1] == '2')
old = collections.defaultdict(list)
for n in range(start, len(guide) - 1):
    if re.match(r'2\.2(\.|\s|$)', guide[n]):
        break
    if re.fullmatch(r'[A-Z][A-Z0-9_]+', guide[n]) and re.fullmatch(r'\d{1,2}', guide[n + 1]):
        old[int(guide[n + 1])].append(guide[n])
new = terrain_names
write('terrain/terrains.csv', 'id rms_constant_2015_guide rms_constant_adex scenario_parser_name'.split(),
      [[i, ' '.join(dict.fromkeys(old.get(i, []))), ' '.join(r[0] for r in rows if r[1] == i and r[4] == 'terrain_not_object'), new.get(i, '')] for i in sorted(set(old) | set(new))])

# AI scripting
write('ai/commands.csv', 'command type version parameters summary'.split(),
      [[c['commandName'], c['commandType'], c['commandVersion'],
        ' '.join(p['name'] for p in c['commandParameters']), text(c['shortDescription'])] for c in airef['commandsArray']])
write('ai/parameters.csv', 'parameter version range summary'.split(),
      [[p['upParamName'], p['paramVersion'], text(p['range']), text(p['shortDescription'])] for p in airef['parametersArray']])
write('ai/parameter_values.csv', 'parameter value id summary'.split(),
      [[p['upParamName'], text(v.get('name', '')), text(v.get('id', '')), text(v.get('description', ''))]
       for p in airef['parametersArray'] for v in p['valueList'] if isinstance(v, dict)])
write('ai/strategic_numbers.csv', 'id name category default min max version aoe1 aoc userpatch de effective summary'.split(),
      [[s['id'], s['snName'], s['category'], text(s.get('default', '')), s['min'], s['max'], s['version'], s['aoe'], s['aoc'], s['up'],
        s['de'], s.get('effective', ''), text(s['shortDescription'])] for s in sorted(airef['snArray'], key=lambda s: s['id'])])
write('ai/load_if_symbols.csv', 'symbol type description'.split(),
      [[s['name'], text(s.get('type', '')), text(s['description'])] for k in sorted(airef) if k.endswith('LoadIfsArray') for s in airef[k]])
write('ai/unit_lines.csv', 'line id de_id description'.split(),
      [[s['name'], s['id'], s['deId'], text(s['description'])] for s in airef['allLinesArray']])
write('ai/known_bugs.csv', 'bug date description'.split(),
      [[text(b['name']), text(b['date']), text(b['description'])] for b in airef['bugsArray']])
