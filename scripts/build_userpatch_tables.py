"""Build the tables that come from userpatch.aiscripters.net.

Usage: build_userpatch_tables.py UNIT_IDS_HTML USERPATCH_JSON USERPATCHCONST_RMS
  UNIT_IDS_HTML       https://userpatch.aiscripters.net/unit.ids.html
  USERPATCH_JSON      output of extract_userpatch.mjs
  USERPATCHCONST_RMS  Reference/Scripting/UserPatchConst.rms from the UserPatch download
Run build_id_dictionary.py first; objects.csv is used for the comparison.
"""
import collections, csv, html, json, pathlib, re, sys
from html.parser import HTMLParser

OUT = pathlib.Path(__file__).resolve().parent.parent / 'knowledge'
clean = lambda s: ' '.join(html.unescape(re.sub(r'<[^>]+>', ' ', str(s))).split())


def write(path, header, rows):
    with open(OUT / path, 'w', newline='', encoding='utf-8') as f:
        w = csv.writer(f, lineterminator='\n')
        w.writerow(header.split())
        w.writerows(rows)
    print(f'{path}: {len(rows)} rows')


class Table(HTMLParser):
    """Collects table rows as [text, rowspan, background colour, red] cells."""
    def __init__(self):
        super().__init__()
        self.rows, self.cell = [], None

    def handle_starttag(self, tag, attrs):
        a = dict(attrs)
        if tag == 'tr':
            self.rows.append([])
        elif tag == 'td' and self.rows:
            self.cell = ['', int(a.get('rowspan', 1)), (a.get('bgcolor') or '').upper(), False]
            self.rows[-1].append(self.cell)
        elif tag == 'br' and self.cell:
            self.cell[0] += ' | '
        elif tag == 'font' and self.cell and a.get('color', '').upper().lstrip('#') == 'FF4030':
            self.cell[3] = True

    def handle_data(self, data):
        if self.cell:
            self.cell[0] += data


page = open(sys.argv[1], encoding='shift_jis', errors='replace').read()
p = Table()
p.feed(page[page.index('Group ID'):].join(['<table><tr><td>', '']))
# The page leaves out some cells, so columns are told apart by background colour, not by position.
GROUP, LINE = 'EEF6FF', 'FFF3F2'
tidy = lambda c: ' '.join(clean(c[0]).strip('| ').split())
spans, rows, odd = {GROUP: [0, ''], LINE: [0, '']}, [], []
for raw in p.rows:
    if not raw:
        continue
    for colour in spans:
        spans[colour][0] -= 1
    named = False
    for c in raw:
        if c[2] in spans:
            # An empty line cell has the group colour, so a second one in the row, or one under a running group, is a line.
            is_line = c[2] == LINE or named or (not tidy(c) and spans[GROUP][0] > 0)
            spans[LINE if is_line else GROUP] = [c[1], tidy(c)]
            named = True
    unit = [c for c in raw if c[2] not in spans]
    m = re.fullmatch(r'(\d+)(?: \| ([a-z-]+))?', tidy(unit[0])) if unit else None
    if not m or len(unit) not in (2, 3):
        odd.append([tidy(c) for c in raw])
        continue
    group, line = [spans[k][1] if spans[k][0] > 0 else '' for k in (GROUP, LINE)]
    rows.append([int(m[1]), tidy(unit[1]), m[2] or '', group, line, 'yes' if unit[0][3] or unit[1][3] else '',
                 tidy(unit[2]) if len(unit) == 3 else ''])

tc = collections.defaultdict(list)
for r in csv.DictReader(open(OUT / 'units/objects.csv', encoding='utf-8')):
    if r['game_mode'] == 'standard' and 'TC' in r['versions'].split():
        tc[int(r['id'])].append(r['name'])
write('units/conquerors_2000_unit_ids.csv', 'id name ai_name group line count_as_gaia remarks airef_tc_name',
      [r + [' | '.join(tc.get(r[0], []))] for r in rows])
print('  rows skipped:', len(odd), odd[:12])

data = json.load(open(sys.argv[2], encoding='utf-8'))
write('rms/userpatch_commands.csv', 'command section used_inside parameters description note example',
      [[c['name'], c['section'], c['element'] or '',
        '; '.join(f"{q['name']}: {clean(q['range'])}" for q in c['param']), clean(c['description']), clean(c['note']),
        html.unescape(c['example'][0]['data']) if c['example'] else ''] for c in data['rms']])
consts, section = [], ''
for l in open(sys.argv[3], encoding='cp1252'):
    if m := re.match(r'/\*\s*Define (.+?) Constants', l):
        section = m[1]
    elif m := re.match(r'#const\s+(\S+)\s+(-?\d+)\s*(?:/\*\s*(.*?)\s*\*/)?', l):
        consts.append([m[1], int(m[2]), section, m[3] or ''])
write('rms/userpatch_constants.csv', 'constant value kind note', consts)
