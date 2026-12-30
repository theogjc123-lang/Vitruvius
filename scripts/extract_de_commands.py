"""Build knowledge/rms/de_commands.csv from the plain text of Zetnus's Definitive RMS Guide.

Usage: python3 -I scripts/extract_de_commands.py GUIDE_TXT COMMANDS_CSV CONSTANTS_CSV
Only names, argument lists and version facts are kept; the guide's prose is not copied.
"""
import csv, re, sys

SECTION = re.compile(r'^<([A-Z_]+)>$')
lines = [l.rstrip() for l in open(sys.argv[1], encoding='utf-8')]

# 1. Skeleton: which words exist, where, and with which argument types.
start = max(i for i, l in enumerate(lines) if l.strip() == 'Syntax Skeleton')
end = next(i for i in range(start, len(lines)) if lines[i].startswith('/* global syntax */'))
rows, section, last, block = [], '', [], None
for raw in lines[start:end]:
    l = raw.strip()
    m = SECTION.match(l)
    if m: section, block = m.group(1), None; continue
    if not section or not l: continue
    if l == '{': block = last; continue
    if l == '}': block = None; continue
    names = []
    for part in l.split(' / '):
        w = part.split()
        if not re.fullmatch(r'[a-z_]+', w[0]): sys.exit(f'Unexpected skeleton line: {l}')
        names.append(w[0])
        rows.append({'section': section, 'name': w[0], 'kind': 'attribute' if block else 'command',
                     'belongs_to': ' '.join(block) if block else '', 'arguments': ' '.join(w[1:])})
    if not block: last = names

# 2. Reference chapter: versions and stated restrictions, matched by section and name.
facts, section = {}, ''
for i in range(end, len(lines)):
    m = SECTION.match(lines[i].strip())
    if m: section = m.group(1)
    if not lines[i].startswith('Game versions:'): continue
    j = i - 1
    heads = []
    while j > end and re.match(r'^[a-z_]+(  .*)?$', lines[j].strip()):
        heads.append(lines[j].strip().split()[0]); j -= 1
    extra = {'versions': lines[i].split(':', 1)[1].strip()}
    for k in lines[i + 1:i + 8]:
        if k.startswith('Mutually exclusive with:'): extra['excludes'] = k.split(':', 1)[1].strip()
        elif k.startswith('Requires:'): extra['requires'] = k.split(':', 1)[1].strip()
        elif not re.match(r'^(See also|External)', k): break
    for h in heads: facts.setdefault(h, []).append((i, extra))

# The guide's summary leaves out this argument; its own entry and 446 uses in the Zetnus maps have it.
for r in rows:
    if r['name'] == 'group_placement_radius': r['arguments'] = 'N'
# Two cross-references in the guide are misspelt; its own entries for the two commands are not.
for heads in facts.values():
    for _, extra in heads:
        if 'excludes' in extra: extra['excludes'] = extra['excludes'].replace('set_building_captureable', 'set_building_capturable').replace('set_gaia_unconverible', 'set_gaia_unconvertible')
# The guide says these may be written without their last argument.
# ai_info_map_type's last argument, ShowType, does nothing in DE. Arabia.rms and
# 40 other scripts in rms/misc omit it, including Canals.rms (Forgotten Empires, 2025).
OPTIONAL = {'set_avoid_player_start_areas': 1, 'avoid_forest_zone': 1, 'circle_radius': 1,
            'ai_info_map_type': 1}
seen = {}
for r in rows:
    r['optional_arguments'] = OPTIONAL.get(r['name'], 0)
    c = facts.get(r['name'], [])
    n = seen.get(r['name'], 0); seen[r['name']] = n + 1
    # the chapter follows skeleton order, so the nth use in the skeleton is the nth entry
    e = c[min(n, len(c) - 1)][1] if c else {}
    r['versions'] = e.get('versions', 'not_stated')
    r['mutually_exclusive_with'] = e.get('excludes', ''); r['requires'] = e.get('requires', '')
with open(sys.argv[2], 'w', newline='', encoding='utf-8') as f:
    w = csv.DictWriter(f, list(rows[0]), lineterminator='\n'); w.writeheader(); w.writerows(rows)
print(len(rows), 'rows;', sum(r['versions'] == 'not_stated' for r in rows), 'without version:',
      [r['name'] for r in rows if r['versions'] == 'not_stated'])

# 3. Constants the guide lists as "number  NAME".
found, group = {}, ''
ref = max(i for i, l in enumerate(lines) if l.strip() == 'Constant Reference')
stop = max(i for i, l in enumerate(lines) if l.strip() == 'Scripting and Testing')
for l in lines[ref:stop]:
    m = re.match(r'^\s*(-?\d+)\s+([A-Z][A-Z0-9_]+)(\s|$)', l)
    if m: found.setdefault((m.group(2), m.group(1)), group)
    elif re.match(r'^[A-Z][A-Za-z /]+$', l.strip()) and len(l) < 60: group = l.strip()
with open(sys.argv[3], 'w', newline='', encoding='utf-8') as f:
    w = csv.writer(f, lineterminator='\n'); w.writerow(['name', 'value', 'guide_heading'])
    w.writerows((n, v, g) for (n, v), g in found.items())
print(len(found), 'constants;', len({n for n, _ in found}), 'distinct names')
