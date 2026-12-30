"""Build knowledge/xs/*.csv from the XS prelude of xs-check (names, values, signatures only).

Usage: python3 -I scripts/extract_xs.py PRELUDE_XS OUT_DIR
"""
import csv, os, re, sys
text = open(sys.argv[1], encoding='utf-8').read(); os.makedirs(sys.argv[2], exist_ok=True)
consts = []
for m in re.finditer(r'(?:/\*\*(.*?)\*/\s*)?extern (const )?(\w+) (\w+) = ([^;]+);', text, re.S):
    doc = m[1] or ''; kind = 'other'
    if re.search(r'effect (for|of) the xsEffectAmount', doc): kind = 'effect'
    elif 'This is the attribute [' in doc: kind = 'object_attribute'
    elif re.search(r'used to target the .* Class', doc): kind = 'object_class'
    elif 'ID of the player resource' in doc: kind = 'player_resource'
    consts.append((m[4], m[3], m[5], kind, 'no' if re.search(r'no longer works', doc, re.I) else 'yes'))
funcs = []
for m in re.finditer(r'^(\w+) (xs\w+|\w+)\(([^\n]*)\) \{', text, re.M):
    depth, n = 0, 1 if m[3].strip() else 0
    for ch in m[3]: depth += (ch == '(') - (ch == ')'); n += ch == ',' and depth == 0
    funcs.append((m[2], m[1], n, m[3]))
for name, head, rows in (('constants', ('name', 'type', 'value', 'kind', 'works'), consts), ('functions', ('name', 'returns', 'max_arguments', 'parameters'), funcs)):
    with open(f'{sys.argv[2]}/{name}.csv', 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n'); w.writerow(head); w.writerows(rows)
    print(name, len(rows))
