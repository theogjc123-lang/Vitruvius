"""Write knowledge/rms/terrains_in_use.csv: the names of ground that real maps use without defining them
and without including another file that could define them, and in how many such maps. So the game itself must know them.
    python3 scripts/terrains_in_use.py"""
import collections, csv, re, sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT / 'colab'))
import library

if __name__ == '__main__':
    count, seen = collections.Counter(), set()
    for f in sorted((ROOT / 'rms').rglob('*.rms')):
        raw = f.read_bytes()
        if raw[:2] == b'PK' or raw in seen: continue
        seen.add(raw); text = re.sub(r'/\*.*?\*/', ' ', raw.decode('utf-8', 'replace'), flags=re.S)
        if '#include' in text: continue
        own = set(re.findall(r'#(?:const|define)\s+(\w+)', text))
        count.update(set(re.findall(r'\b(?:base_terrain|terrain_type|create_terrain|replace_terrain\s+\w+)\s+([A-Z][A-Z0-9_]+)\b', text)) - own)
    good = [(n, c) for n, c in count.most_common() if n != 'EXTRA_CLUMP_TERRAIN' and not library.rms_faults(f'<LAND_GENERATION>\nbase_terrain {n}')]
    with open(ROOT / 'knowledge/rms/terrains_in_use.csv', 'w', newline='', encoding='utf-8') as out: csv.writer(out).writerows([('name', 'maps')] + good)
    print(len(good), 'names')
