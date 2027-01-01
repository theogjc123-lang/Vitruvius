# The Map Doctor on SYNC_Black_Forest

**Mended: 1 thing.** All of it is in the converted copy; your own file is untouched. Lines are counted in your file.

- **Line 300:** The block of `create_elevation`, which opens here, is never closed: its `}` is missing before line 308.

## For the Definitive Edition

I take this for a map of the old game: it uses nothing that only the Definitive Edition knows.
If it was written for DE after all, say so and press again, for then its hills must stay as they are.
The converted copy is `SYNC_Black_Forest_DE.rms`.

**So that it plays as it was made:**

- **Lines 300, 308:** Hills: `set_scale_by_size` and `set_scale_by_groups` did each other's work in the old game, and DE does what they say. I changed them over, so that the hills come out as they used to.
- **Line 316:** Ways: a later connection here builds on the ground that an earlier one laid. DE no longer allows that by itself. `accumulate_connections` brings the old behaviour back.

**What DE offers besides:**

- **Lines 300, 308:** Hills: `enable_balanced_elevation` takes away most of their leaning to the south.
- **Lines 112, 122:** Sheep or other herd animals: the distance from the town is now a circle, so nobody's lies far off in a corner.
- **Line 134:** Deer or the like: the distance from the town is now a circle, so nobody's lies far off in a corner.
- **Lines 145, 156:** Boars or the like: the distance from the town is now a circle, so nobody's lies far off in a corner.
- **Lines 178, 191, 204:** Gold mines: the distance from the town is now a circle, so nobody's lies far off in a corner.
- **Lines 217, 230:** Stone mines: the distance from the town is now a circle, so nobody's lies far off in a corner.

**Yours to decide:**

- **Line 1:** The land of this map is forest itself. So I did not tell the gold to keep away from trees: it might find no place at all.

## Is it fair? (Medium map, 4 players)

| Each player gets | near home | the usual start |
|---|---|---|
| gold mines | 15 | 15 |
| stone mines | 9 | 9 |
| berry bushes | 6 | 6 |
| sheep or other herd animals | 8 | 8 |
| boars or the like | 2 | 2 |
| deer or the like | 4 | 3 |

- I see nothing in the script that favours one player.

## For the players

- **The land:** forest everywhere, the towns on grass
- **The towns:** in a circle around the middle, with a little variation
- **Heights:** hills up to 7 steps high
- **Woods:** forest
- **Ways:** the script opens ways between all players, with fords through the water
- **For whoever takes it:** 15 gold mines, 6 stone mines, 5 relics
- **Beware of:** wolf

Two sketches: `SYNC_Black_Forest_before_sketch.png` shows what DE would make of the map as it came, `SYNC_Black_Forest_sketch.png` what it makes of it now.

I have read the script, not played it. The sketch shows one possible game: the shapes and places are my model of what the script asks for, and the game rolls its own each time.

Before:

![Before](SYNC_Black_Forest_before_sketch.png)

Now:

![Now](SYNC_Black_Forest_sketch.png)
