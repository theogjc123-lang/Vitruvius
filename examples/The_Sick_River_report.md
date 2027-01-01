# The Map Doctor on The_Sick_River

**Mended: 8 things.** The mended copy is `The_Sick_River_mended.rms`; your own file is untouched. Lines are counted in your file.

- **Line 163:** The remark that begins here is never closed, so the game reads nothing after it. I closed it at the end of its line.
- **Line 146:** The block of `create_terrain`, which opens here, is never closed: its `}` is missing before line 155.
- **Line 169:** `set_scale_by_group` is no command, so the game passes over it and the setting is lost. The name is `set_scale_by_groups`.
- **Line 206:** `//` begins no remark in a map script, so the game reads these words as commands. I wrote `/* so */`.
- **Line 208:** `rnd(3, 5)` is cut apart by its space, for the game splits at every space. In one piece: `rnd(3,5)`.
- **Line 266:** `BOAR` can belong to no player, so `set_place_for_every_player` also needs `set_gaia_object_only`. Without it the players get none.

Here I had to guess what you meant. Please look:

- **Line 155:** `GRAS2` is not a name that I know, and `GRASS2` is. The game does not complain of an unknown name, so the map only looks wrong.
- **Line 241:** `STONE`: no place lies both beyond 18 and within 14 tiles, so none is placed. I let the two numbers change places.

## Is it fair? (Medium map, 4 players)

| Each player gets | near home | the usual start |
|---|---|---|
| gold mines | 7 | 15 |
| stone mines | 5 | 9 |
| berry bushes | 6 | 6 |
| sheep or other herd animals | 3 to 5 | 8 |
| boars or the like | 2 | 2 |
| deer or the like | 4 | 3 |

- *Even.* The towns have fixed places, and every one has its nearest neighbour at about 64 tiles.
- I see nothing in the script that favours one player.

## For the players

- **The land:** grass everywhere; besides, water, grass3, shallow
- **The towns:** at fixed places
- **Heights:** hills up to 2 steps high; raised land up to 6 steps
- **Woods:** pine forest
- **Ways:** the script opens ways between all players, with fords through the water
- **For whoever takes it:** 16 gold mines, 9 stone mines, 5 relics
- **Beware of:** wolf

I have read the script, not played it. The sketch shows one possible game: the shapes and places are my model of what the script asks for, and the game rolls its own each time.

![The sketch](The_Sick_River_sketch.png)
