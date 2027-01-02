"""Draw the land section of a finished .rms, by reading the .rms itself.

Usage: python3 scripts/preview_lands.py FILE.rms MAPSIZE_NAME TILES OUT.png [PLAYERS]   (needs Pillow)
Only for maps made of exact squares (number_of_tiles 0 with land_position); refuses others,
because land that grows at random cannot be predicted here. How the game rounds a percentage
to a tile is assumed (rounded down), so the coast may differ by one tile.
"""
import sys
from pathlib import Path
sys.path.insert(0, str(Path(__file__).resolve().parent))
from check_rms import tokenise, load_commands, GLOBAL


def active(text, defined):
    """Words left after choosing if / elseif / else branches. Random blocks are refused."""
    toks, _ = tokenise(text); out, stack, i = [], [], 0
    while i < len(toks):
        w = toks[i].text; on = all(s[0] for s in stack)
        if w == 'start_random': raise ValueError('random blocks are not supported')
        if w == 'if': i += 1; v = toks[i].text in defined; stack.append([v, v])
        elif w == 'elseif': i += 1; s = stack[-1]; v = not s[1] and toks[i].text in defined; stack[-1] = [v, s[1] or v]
        elif w == 'else': stack[-1] = [not stack[-1][1], True]
        elif w == 'endif': stack.pop()
        elif on: out.append(w)
        i += 1
    return out


def lands(text, defined):
    words, table, consts, found, sea = active(text, defined), load_commands(), {}, [], 'GRASS'
    section, i = None, 0
    while i < len(words):
        w = words[i]; i += 1
        if w == '#const': consts[words[i]] = words[i + 1]; i += 2
        elif w.startswith('<'): section = w
        elif section != '<LAND_GENERATION>': continue
        elif w == 'base_terrain': sea = words[i]; i += 1
        elif w == 'create_land':
            a = {}; i += 1
            while words[i] != '}':
                n = len(table[words[i]][0]['arguments'].split())
                a[words[i]] = [consts.get(v, v) for v in words[i + 1:i + 1 + n]]; i += 1 + n
            i += 1
            if a.get('number_of_tiles') != ['0'] or 'land_position' not in a: raise ValueError(f'not an exact square: {a}')
            found.append(a)
        elif w not in GLOBAL: raise ValueError(f'unsupported in the land section: {w}')
    return sea, found


def draw(text, mapsize, size, players=8):
    sea, found = lands(text, {mapsize})
    grid, starts = [[sea] * size for _ in range(size)], []
    for a in found:
        x, y = (int(float(v) * size / 100) for v in a['land_position']); b = int(a.get('base_size', ['3'])[0])
        if 'assign_to' in a or 'assign_to_player' in a:
            if len(starts) == players: continue
            starts.append((x, y))
        for j in range(max(0, y - b), min(size, y + b + 1)):
            for i in range(max(0, x - b), min(size, x + b + 1)): grid[j][i] = a['terrain_type'][0]
    return grid, starts


def main(path, mapsize, size, out, players=8):
    from PIL import Image, ImageDraw
    grid, starts = draw(Path(path).read_text(encoding='utf-8'), mapsize, size, players)
    colour = {'WATER': (56, 104, 150), 'GRASS': (112, 146, 74)}
    img = Image.new('RGB', (size, size)); img.putdata([colour[c] for r in grid for c in r])
    k = max(1, round(900 / size)); img = img.resize((size * k, size * k), Image.NEAREST); d = ImageDraw.Draw(img)
    for x, y in starts:
        cx, cy = (x + .5) * k, (y + .5) * k; d.ellipse([cx - 11, cy - 11, cx + 11, cy + 11], fill=(190, 40, 40), outline='white', width=3)
    # The game shows the map as a diamond: X runs left->top, Y runs left->bottom.
    img.rotate(45, expand=True, fillcolor=(24, 24, 28), resample=Image.BICUBIC).save(out)


if __name__ == '__main__':
    main(sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4], int(sys.argv[5]) if len(sys.argv) > 5 else 8)
