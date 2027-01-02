"""The checked growths of real maps, kept small: material/growths.jsonl.
A growth is a whole map and one or more of its own pieces that can be taken out without breaking it.
  python3 scripts/growth_store.py           how many there are, by kind
  python3 scripts/growth_store.py 17        number 17: where the piece stands, and the piece
In Python: whole, small = restore(growth). No map of an exam is among them. `exam_block: true` means that a block in the piece also
stands somewhere in an exam paper (often a common one, like the gold of every player): leave those out of lessons."""
import collections, json, sys
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent
sys.path[:0] = [str(ROOT / 'scripts'), str(ROOT / 'colab')]
STORE = ROOT / 'material/growths.jsonl'


def load(): return [json.loads(l) for l in STORE.read_text(encoding='utf-8').splitlines()]


def read(name):
    """The map as grow_lessons reads it: tidied, without remarks about the pack it came from"""
    import grow_lessons as L
    from split_packs import all_maps
    if not hasattr(read, 'maps'): read.maps = {x[0]: x[:2] for x in all_maps()}
    x = read.maps[name]; return L.unpacked(L.V.host(x) if len(x[1]) < 24000 else L.host_large(x))[1]


def restore(g):
    """(the whole map, the map before it grew)"""
    whole = read(g['map']); W = whole.split('\n')
    for p in reversed(g['pieces']):
        a = p['line'] - 1
        if '\n'.join(W[a:a + p['lines']]) != p['text']: raise ValueError(f"the map {g['map']} has changed since")
        W[a:a + p['lines']] = p['before']
    return whole, '\n'.join(W)


if __name__ == '__main__':
    G = load()
    if len(sys.argv) > 1:
        g = G[int(sys.argv[1]) - 1]; print(g['kind'], '|', g['map'], '| already shown in grow_v1' if g['used'] else '| not used yet')
        for p in g['pieces']: print(f"\nline {p['line']}, {p['lines']} lines:\n{p['text']}")
    else:
        free = [g for g in G if not g['used'] and not g['exam_block']]; print(len(G), 'growths from', len({g['map'] for g in G}), 'maps;', len(free), 'not used yet and free of exam blocks')
        for k, n in collections.Counter(g['kind'] for g in free).most_common(): print(f'{n:5} {k}')
