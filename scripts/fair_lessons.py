"""Build next_class/fair_v1.jsonl: equal chances for every player, and scripts of another game.   python3 scripts/fair_lessons.py
Facts: Zetnus's guide (the sections on each command). The questions on fairness were prompted by an article by Hannah Lindstrom on scnpunk.com; nothing of it is copied, and two of its claims are set right by the guide.
The questions on rm... commands: the page 'Random Map Scripting Commands' of the official support site is for Age of Empires III, as its own text says."""
import csv, json
from pathlib import Path
ROOT = Path(__file__).resolve().parent.parent

RING = """```rms
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 16
}
```"""
L = [
 ("My random map for AoE2 DE does nothing. What's wrong with it?\n\n```\nvoid main(void) {\n   rmSetMapSize(200, 200);\n   rmTerrainInitialize(\"grass\");\n   int goldID = rmCreateObjectDef(\"gold\");\n}\n```",
  "It is written for another game. Commands that begin with `rm`, such as `rmSetMapSize`, belong to the map scripts of Age of Empires III. Age of Empires II does not know them.\n\nA map for AoE2 has no functions. It is built of sections such as `<LAND_GENERATION>` and of blocks. The gold of your last line, for example, is a block in `<OBJECTS_GENERATION>`:\n\n" + RING + "\n\nIt cannot be translated line by line. Tell me what your map should look like, and I shall write it whole for AoE2."),
 ("The official Age of Empires support site has a page \"Random Map Scripting Commands\" with rmEchoInfo, rmCreateArea and so on. Can I use those in my aoe2 .rms?",
  "No. That page describes Age of Empires III, although its title does not say so; the folders it names, such as `Age of Empires 3`, betray it.\n\nIts language is a programming language with functions. The `.rms` of AoE2 has sections like `<LAND_GENERATION>` and blocks like `create_land { }`. For Definitive Edition, look to the scripting guide by Zetnus."),
 ("how do i set the size of the map in aoe2? i found rmSetMapSize but it gives nothing",
  "`rmSetMapSize` is a command of Age of Empires III. In AoE2 the players choose the size in the lobby. In Definitive Edition your script may set it aside:\n\n```rms\n<PLAYER_SETUP>\noverride_map_size 200\n```\n\nThe number is one side in tiles, from 36 to 480, and the map is always a square. Put it before `<LAND_GENERATION>`. Most maps do better without it: the players then get the size they chose."),
 ("Some players have their gold much farther away than others, though all have the same min and max distance. Why?",
  "Because the distances are measured as a square. On the diagonal a pile at \"16\" lies about 23 tiles away, since 16 times the square root of 2 is 22.6.\n\n`set_circular_placement` turns the square into a circle:\n\n" + RING + "\n\nLeave it out where walls stand around the town, for those are laid as a square."),
 ("What is the difference between min_distance_group_placement and temp_min_distance_group_placement?",
  "The first also binds everything that is placed later. The second ends with its own block.\n\n- `min_distance_group_placement 4`: the groups of this block keep 4 tiles apart, and **all later objects** keep 4 tiles away from them.\n- `temp_min_distance_group_placement 20`: only the groups of this block keep 20 tiles apart.\n\nSo take small numbers for the first, and the second for scattering gold or relics widely. A large number in the first can leave no room for what comes after."),
 ("An article says min_distance_group_placement only looks at piles that already exist and keeps nothing free for later ones. True?",
  "No, by Zetnus's guide it is the other way round: **all future objects** must keep that distance as well. The one that forgets everything after its own block is `temp_min_distance_group_placement`.\n\nIf you want to keep one kind of thing away and let the others come near, use an area with a number: `actor_area 20` and `actor_area_radius 7` in the first block, `avoid_actor_area 20` in the one that must stay away."),
 ("The main gold often lies in front of the town, toward the enemy. How do I put it behind?",
  "Let it seek the edge of the map, within the ring around the town:\n\n```rms\ncreate_object GOLD {\n  number_of_objects 7\n  set_tight_grouping\n  set_gaia_object_only\n  set_place_for_every_player\n  set_circular_placement\n  min_distance_to_players 12\n  max_distance_to_players 16\n  find_closest_to_map_edge\n}\n```\n\n`set_circular_placement` alone does not help here: a circle has a front as well. Do this with the first gold only. If stone and berries all go the same way, they crowd one another, and the town has nothing left to defend."),
 ("I gave my gold an actor_area so that it stays out of the front of the base, but it still spawns there.",
  "`actor_area` only marks the ground around the gold. It keeps nothing away by itself, and least of all the gold that carries it. Another object must say `avoid_actor_area` with the same number.\n\nTo keep the gold out of the front, place it with `find_closest_to_map_edge` between its two distances. Then it goes to the side that is turned away from the middle."),
 ("Do I need enable_balanced_elevation, and does it make the hills completely fair?",
  "Write it in every `create_elevation`. Without it the hills gather toward the south of the map. With it they are spread far more evenly, though a slight lean to the south remains, as the guide says.\n\n```rms\n<ELEVATION_GENERATION>\ncreate_elevation 4 {\n  base_terrain GRASS\n  number_of_clumps 12\n  number_of_tiles 1400\n  set_scale_by_groups\n  enable_balanced_elevation\n}\n```\n\nIt is for Definitive Edition only."),
 ("avoid_cliff_zone 1 and my stone still touches the cliffs. Bug?",
  "No, the cliffs are large. By the guide you need at least 2 before a gap appears:\n\n```rms\ncreate_object STONE {\n  number_of_objects 5\n  set_tight_grouping\n  set_gaia_object_only\n  set_place_for_every_player\n  min_distance_to_players 14\n  max_distance_to_players 19\n  avoid_cliff_zone 3\n}\n```"),
 ("Can I use group_variance to give the players' berries a bit of variety?",
  "Not for what every player gets. Each group throws its own dice, so one player may find four bushes and another eight.\n\nThrow once for all instead:\n\n```rms\n<OBJECTS_GENERATION>\nstart_random\n  percent_chance 50\n    #const BERRIES 6\n  percent_chance 50\n    #const BERRIES 7\nend_random\ncreate_object FORAGE {\n  number_of_objects BERRIES\n  set_tight_grouping\n  set_gaia_object_only\n  set_place_for_every_player\n  min_distance_to_players 9\n  max_distance_to_players 12\n}\n```\n\nFor things in the open field, `group_variance` is welcome."),
 ("My two boars for each player always end up at a right angle to each other since I added find_closest. Can I change that?",
  "Yes. `find_closest` measures in a circle, while the other distances make a square, and the nearest places on a square are the middles of its sides. Use a circle for both, and shuffle the tiles:\n\n```rms\ncreate_object BOAR {\n  number_of_objects 1\n  number_of_groups 2\n  set_gaia_object_only\n  set_place_for_every_player\n  set_circular_placement\n  enable_tile_shuffling\n  min_distance_to_players 15\n  max_distance_to_players 20\n  find_closest\n}\n```"),
 ("How do I check whether my random map is fair before a tournament?",
  "Make it many times and count, for one good map proves nothing. On the smallest and the largest size, with two players and with eight, look at each of them:\n\n1. Is everything there? Sheep, two boars, berries, gold, stone. What finds no room is left out without a word.\n2. How far is the main gold, and does it lie in front or behind?\n3. Can the villagers reach it, or do trees and cliffs close it off?\n4. Who sits below a hill?\n5. Is the way to the nearest enemy equally long for all?\n\nWrite the numbers down. If one player is the loser in every tenth map, you will only see it in the list. I can read the script for likely faults, but I cannot make the maps for you here."),
]


if __name__ == '__main__':
    turn = lambda role, t: {'role': role, 'parts': [{'text': t}]}
    (ROOT / 'next_class/fair_v1.jsonl').write_text(''.join(json.dumps({'contents': [turn('user', q), turn('model', a)]}, ensure_ascii=False) + '\n' for q, a in L), encoding='utf-8')
    with (ROOT / 'next_class/fair_v1_sources.csv').open('w', newline='', encoding='utf-8') as f: w = csv.writer(f, lineterminator='\n'); w.writerow(['line', 'source']); w.writerows([i, "the official page for Age of Empires III; Zetnus's guide" if i < 4 else "our own words; facts from Zetnus's guide"] for i in range(1, len(L) + 1))
    print(len(L), 'lessons')
