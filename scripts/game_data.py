"""Build knowledge/game/: every unit, building, technology and civilization, from the data of aoe2techtree (MIT licence).

    python3 scripts/game_data.py data.json strings.json
The two files are data/data.json and data/locales/en/strings.json of github.com/SiegeEngineers/aoe2techtree.
"""
import json, re, sys
from pathlib import Path

OUT = Path(__file__).resolve().parent.parent / 'knowledge/game'


def clean(text): return re.sub(r'(?<=[a-z])- (?=[a-z])', '', re.sub(r'\s+', ' ', re.sub(r'<br>|\n', ' ', text)).strip())
def plain(text): return re.sub(r'<[^>]+>', '', text)


def build(d, s):
    out, words = {}, {}
    for new, old, step in (('Unit', 'units', 9000), ('Building', 'buildings', 9000), ('Tech', 'techs', 10000)):
        out[old] = d['data'][new]
        for v in out[old].values():
            n = v['LanguageNameId']
            name = s.get(str(n)) or s.get(str(n + step))
            if not name: raise SystemExit(f"No name for {old} {v['ID']} {v['internal_name']}")
            words[str(n)] = re.sub(r'\bDemo\b', 'Demolition', re.sub(r'^E\. ', 'Elite ', clean(name))).replace(' (Ranged)', '')
            help_ = s.get(str(n + 21000))
            if help_:                                             # the first sentence only repeats the name and the price
                v['about'] = re.sub(r'\s+', ' ', plain(re.sub(r'‹[^›]*›', ' ', re.sub(r'^.*?\(‹cost›\)\s*(?:<br>)?', '', help_.replace('\n', ' '), count=1)))).strip()
    out['unit_upgrades'] = d['data']['unit_upgrades']
    out['civs'] = {}
    for c in d['civs'].values():
        text = s[str(c['help_string_id'])]
        out['civs'][s[str(c['name_string_id'])]] = {'Unit': c['Unit'], 'Building': c['Building'], 'Tech': c['Tech'], 'era': c['era'],
                                                  'about': re.sub(r'\n+', '\n', plain(text.replace('\n', '').replace('<br>', '\n'))).strip()}
    return {'data': out}, words


if __name__ == '__main__':
    data, words = build(*(json.loads(Path(p).read_text(encoding='utf-8')) for p in sys.argv[1:3]))
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / 'data.json').write_text(json.dumps(data, ensure_ascii=False, separators=(',', ':')) + '\n', encoding='utf-8')
    (OUT / 'names.json').write_text(json.dumps(words, ensure_ascii=False, indent=0) + '\n', encoding='utf-8')
    print({k: len(v) for k, v in data['data'].items()})
