"""Make a functionally round DE map: a ring of small lands is a dam, and four corner lands fill what lies outside it.
Usage: python scripts/make_round_map.py OUT.rms
Technique learned from HenkDeSuperNerd's Random World; see knowledge/rms/round_maps.md. The script itself is original.
The ring is tested for leaks at every official map size before anything is written.
"""
import math, sys
from collections import deque
from pathlib import Path
SIZES = {'TINY_MAP': 120, 'SMALL_MAP': 144, 'MEDIUM_MAP': 168, 'LARGE_MAP': 200, 'HUGE_MAP': 220, 'GIGANTIC_MAP': 240, 'LUDIKRIS_MAP': 480}
CORNERS = [(1, 1), (1, 98), (98, 98), (98, 1)]
RADIUS, PIECES = 47, 160   # about 2% apart, like Random World
ring_points = lambda: [(round(50 + RADIUS * math.cos(2 * math.pi * i / PIECES)), round(50 + RADIUS * math.sin(2 * math.pi * i / PIECES))) for i in range(PIECES)]
ring_base = lambda size: 9 if size > 240 else 5


def flood(points, base, size, corners=CORNERS):
    """0 = untouched inside, 1 = ring, 2 = filled from the corners. A model of land growth, not the game itself."""
    grid = [[0] * size for _ in range(size)]
    for px, py in points:
        x, y = px * size // 100, py * size // 100
        for a in range(max(0, x - base), min(size, x + base + 1)):
            for b in range(max(0, y - base), min(size, y + base + 1)): grid[a][b] = 1
    queue = deque()
    for px, py in corners:
        x, y = px * size // 100, py * size // 100
        if not grid[x][y]: grid[x][y] = 2; queue.append((x, y))
    while queue:
        x, y = queue.popleft()
        for a, b in ((x + 1, y), (x - 1, y), (x, y + 1), (x, y - 1)):
            if 0 <= a < size and 0 <= b < size and not grid[a][b]: grid[a][b] = 2; queue.append((a, b))
    return grid


leaks = lambda points, base, size: flood(points, base, size)[size // 2][size // 2] != 0


def script():
    points = ring_points()
    for size in SIZES.values():
        if leaks(points, ring_base(size), size): raise SystemExit(f'the ring leaks at size {size}')
    piece = 'create_land {{ terrain_type OUTSIDE base_size RING_BASE number_of_tiles 1 clumping_factor 40 land_position {} {} }}'
    ring = '\n'.join(piece.format(*p) for p in dict.fromkeys(points))
    corners = '\n'.join(f'create_land {{ terrain_type OUTSIDE base_size 1 land_percent 100 land_position {x} {y} }}' for x, y in CORNERS)
    return TEMPLATE.replace('@RING@', ring).replace('@CORNERS@', corners)


TEMPLATE = '''/* Orbis: a round land map for Definitive Edition.
   Made by scripts/make_round_map.py. Change that file, not this one. */

#const OUTSIDE 47  /* black terrain */

<PLAYER_SETUP>
random_placement

/* The ring pieces must overlap. Percent steps are wider on the largest map, so its pieces are larger. */
if LUDIKRIS_MAP
  #const RING_BASE 9
else
  #const RING_BASE 5
endif

<LAND_GENERATION>
base_terrain GRASS

/* 1. The dam: every point on the circle is written out, and all pieces touch. */
@RING@

/* 2. The flood: each corner asks for the whole map, but cannot cross the dam. */
@CORNERS@

/* 3. Players stand well inside the circle. */
create_player_lands {
  terrain_type GRASS
  base_size 9
  number_of_tiles 300
  circle_radius 32 0
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 9
  number_of_clumps 14
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  set_avoid_player_start_areas
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
create_object SHEEP {
  number_of_objects 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 7
  max_distance_to_players 9
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 12
  max_distance_to_players 15
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 17
}
create_object RELIC {
  number_of_objects 5
  set_gaia_object_only
  terrain_to_place_on GRASS
  min_distance_to_players 25
  temp_min_distance_group_placement 20
}
'''

if __name__ == '__main__':
    Path(sys.argv[1]).write_text(script()); print('wrote', sys.argv[1])
