# Bug and cure: real maps, broken and mended, page 1 of 35

### 1

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 5,990 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 12, so change it if you meant another.

Here is the whole map, from its first line to its last:

> *[Map of 6,002 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 2

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,383 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- Count the braces at `create_terrain DLC_FORESTAUTUMN`: one is opened and two are closed.
- `DLC_IBEX` must lie at least 12 tiles from the players and at most 2. No tile does both, so none is placed. The two numbers have changed places.
- `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Here is the whole map, from its first line to its last:

> *[Map of 5,381 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 3

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 4,743 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- You give the size of `create_terrain LAYER_A` twice, once in percent and once in tiles. Only one of them may stand there.

Here is the whole map, from its first line to its last:

> *[Map of 4,721 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 4

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 6,377 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Here is the whole map, from its first line to its last:

> *[Map of 6,380 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 5

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 6,315 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- `min_distance_to_players 12` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.
- Name and number have changed places. First comes the name: `#const PREDATOR_B 1137`.

Here is the whole map, from its first line to its last:

> *[Map of 6,286 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 6

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 4,754 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

Here is the whole map, from its first line to its last:

> *[Map of 4,733 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 7

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,693 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- The block of `create_terrain DLC_MANGROVEFOREST` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

Here is the whole map, from its first line to its last:

> *[Map of 5,695 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 8

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,485 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- Commands are written in small letters only. `Left_Border` is not the same word as `left_border`, so the game does not know it.

Here is the whole map, from its first line to its last:

> *[Map of 5,485 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 9

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,838 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.
- There is no `MD_WATER`. The name is `MED_WATER`. The game does not complain of a name it does not know, so you only see it on the map.

Here is the whole map, from its first line to its last:

> *[Map of 5,827 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 10

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 3,639 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

Here is the whole map, from its first line to its last:

> *[Map of 3,640 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 11

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,633 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Here is the whole map, from its first line to its last:

> *[Map of 5,636 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 12

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,389 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- `if INFINITE_RESOURCES` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.
- In `create_object DLC_MANGROVE_TREE` the word `avoid_acctor_area` is misspelt. It should be `avoid_actor_area`. There is no error message for this, so the line simply does nothing.
- `min_distance_to_players 25` stands below the `}` of `create_object DLC_ROCKBEACH`, outside every block, and there it means nothing. It belongs inside.

Here is the whole map, from its first line to its last:

> *[Map of 5,399 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 13

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 3,906 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.
- A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.

Here is the whole map, from its first line to its last:

> *[Map of 3,916 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 14

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,196 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- There is one `}` too many: the block of `create_object SCOUT` is already closed when it comes.
- For things that belong to nobody, such as DEER, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.
- `Terrain_cost` has capitals, and this language tells large letters from small ones. Commands are written small: `terrain_cost`.

Here is the whole map, from its first line to its last:

> *[Map of 5,215 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 15

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 6,328 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

Here is the whole map, from its first line to its last:

> *[Map of 6,328 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 16

> **They ask:** This map is broken. I need the complete mended file.
>
> ```rms
> // Blind Random Expansions
>
> start random
>
>   percent_chance 5
>     #include_drs Arabia.rms 54201
>
>   percent_chance 5
>     #include_drs Archipelago.rms 54202
>
>   percent_chance 5
>     #include_drs Baltic.rms 54203
>
>   percent_chance 5
>     #include_drs Coastal.rms 54205
>
>   percent_chance 5
>     #include_drs Continental.rms 54206
>
>   percent_chance 5
>     #include_drs Crater_Lake.rms 54207
>
>   percent_chance 5
>     #include_drs Gold_Rush.rms 54209
>
>   percent_chance 5
>     #include_drs Highland.rms 54210
>
>   percent_chance 5
>     #include_drs Islands.rms 54211
>
>   percent_chance 5
>     #include_drs Mediterranean.rms 54212
>
>   percent_chance 5
>     #include_drs Migration.rms 54213
>
>   percent_chance 5
>     #include_drs Rivers.rms 54217
>
>   percent_chance 5
>     #include_drs Team_Islands.rms 54218
>
>   percent_chance 5
>     #include_drs Mongolia.rms 54220
>
>   percent_chance 5
>     #include_drs Yucatan.rms 54221
>
>   percent_chance 5
>     #include_drs scandanavia.rms 54219
>
>   percent_chance 5
>     #include_drs Ghost_Lake.rms 54226
>
>   percent_chance 5
>     #include_drs Oasis.rms 54225
>
>   percent_chance 5
>     #include_drs Salt_Marsh.rms 54226
>
>   percent_chance 5
>     #include_drs Nomad.rms 54227
>
> end_random
> ```

**Vitruvius:** Two things were wrong:

- That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.
- `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Here is the whole map, from its first line to its last:

```rms
/* Blind Random Expansions */

start_random

  percent_chance 5
    #include_drs Arabia.rms 54201

  percent_chance 5
    #include_drs Archipelago.rms 54202

  percent_chance 5
    #include_drs Baltic.rms 54203

  percent_chance 5
    #include_drs Coastal.rms 54205

  percent_chance 5
    #include_drs Continental.rms 54206

  percent_chance 5
    #include_drs Crater_Lake.rms 54207

  percent_chance 5
    #include_drs Gold_Rush.rms 54209

  percent_chance 5
    #include_drs Highland.rms 54210

  percent_chance 5
    #include_drs Islands.rms 54211

  percent_chance 5
    #include_drs Mediterranean.rms 54212

  percent_chance 5
    #include_drs Migration.rms 54213

  percent_chance 5
    #include_drs Rivers.rms 54217

  percent_chance 5
    #include_drs Team_Islands.rms 54218

  percent_chance 5
    #include_drs Mongolia.rms 54220

  percent_chance 5
    #include_drs Yucatan.rms 54221

  percent_chance 5
    #include_drs scandanavia.rms 54219

  percent_chance 5
    #include_drs Ghost_Lake.rms 54226

  percent_chance 5
    #include_drs Oasis.rms 54225

  percent_chance 5
    #include_drs Salt_Marsh.rms 54226

  percent_chance 5
    #include_drs Nomad.rms 54227

end_random
```

I changed nothing else. I have read it, not played it.

---

### 17

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 4,783 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

Here is the whole map, from its first line to its last:

> *[Map of 4,786 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 18

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 4,358 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Here is the whole map, from its first line to its last:

> *[Map of 4,337 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 19

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,188 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- In `create_object WATCH_TOWER` the least distance, 6, is greater than the greatest, 3. The game finds no such place and lays nothing, without a word.

Here is the whole map, from its first line to its last:

> *[Map of 5,188 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 20

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 5,249 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.
- `create_object OYSTERS` has no closing `}`. That one sign keeps the commands apart.
- `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here is the whole map, from its first line to its last:

> *[Map of 5,249 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 21

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 4,395 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- Between `/*` and the first word a space is missing. Without it this is no remark to the game.

Here is the whole map, from its first line to its last:

> *[Map of 4,396 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 22

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 4,064 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- The block of `create_terrain DIRT3` is closed one line too early, and `land_percent                   100` is left outside. A setting counts only between the braces.
- `create_elevation 5` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Here is the whole map, from its first line to its last:

> *[Map of 4,089 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 23

> **They ask:** I want 1 to 4 of these by lot, and it does not work.
>
> > *[Map of 3,192 characters, whole in the lesson itself.]*

**Vitruvius:** The game splits the script at every space, so `rnd(1, 4)` falls in two. Write it in one piece: `rnd(1,4)`.

So it should stand:

```rms
create_object REED_TREE {
  number_of_objects rnd(1,4)
  group_placement_radius 1
  number_of_groups 9320
  set_scaling_to_map_size
  terrain_to_place_on SNOW_LIGHT
  temp_min_distance_group_placement 18
  resource_delta 99950
  second_object BLOCKER
  actor_area 999
  actor_area_radius 0
}
```

I have read it, not played it: generate it once and look. I take for granted that `REED_TREE`, `BLOCKER`, `ON_GRID`, `LUMBER`, `SNOW_BUSH` are defined in a part you did not send.

---

### 24

> **They ask:** Does this hold together?
>
> > *[Map of 3,232 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 16 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `MAINLAND` is defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

### 25

> **They ask:** I set the size in two ways, to be sure. Is that good?
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_8
>     create_land
>     {
>       terrain_type CORNER_FOREST
>       number_of_tiles 0
>       base_size 0
>
>       if ANGLE_A
>         land_position 85 15
>       elseif ANGLE_B
>         land_position 85 85
>       elseif ANGLE_C
>         land_position 15 15
>       elseif ANGLE_D
>         land_position 15 85
>       endif
>
>       if FIXED_POSITIONS
>         if 0_TEAM_GAME
>           assign_to AT_TEAM -10 0 0
>         else
>           if L8_T1
>             assign_to AT_TEAM 1 0 0
>           elseif L8_T2
>             assign_to AT_TEAM 2 0 0
>           elseif L8_T3
>             assign_to AT_TEAM 3 0 0
>           elseif L8_T4
>             assign_to AT_TEAM 4 0 0
>           elseif L8_HERMIT
>             assign_to AT_TEAM 0 0 0
>           endif
>         endif
>       else
>         assign_to AT_TEAM -10 0 0
>       endif
>     }
>   endif
>
>   create_land
>   {
>     terrain_type CORNER_FOREST
>     land_percent 100
>     top_border -20
>     right_border -20
>     left_border 70
>     bottom_border 70
>     land_position 90 10
>     border_fuzziness 6
>   }
>
>   create_land
>   {
>     terrain_type CORNER_FOREST
>     land_percent 100
>   number_of_tiles 200
>     top_border -20
>     right_border 70
>     left_border -20
>     bottom_border 70
>     land_position 10 10
>     border_fuzziness 6
>   }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Here it is as it should be:

```rms
create_land
{
  terrain_type CORNER_FOREST
  land_percent 100
  top_border -20
  right_border 70
  left_border -20
  bottom_border 70
  land_position 10 10
  border_fuzziness 6
}
```

Everything else may stay as it is. Generate the map and see. I take for granted that `CORNER_FOREST` is defined in a part you did not send.

---

### 26

> **They ask:** One setting of the lands is not obeyed.
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_D
>     create_land
>     {
>       terrain_type PLACEHOLDER_TERRAIN
>       land_percent 100
>       base_size 0
>
>       if 4_PLAYER_GAME
>         land_position 85 rnd(60,80)
>       elseif 5_PLAYER_GAME
>         if TWO_A
>           land_position 85 rnd(45,55)
>         elseif TWO_B
>           land_position 85 rnd(60,80)
>         endif
>       elseif 6_PLAYER_GAME
>         land_position 85 rnd(45,55)
>       elseif 7_PLAYER_GAME
>         if TWO_A
>           ladn_position 85 rnd(35,45)
>         elseif TWO_B
>           land_position 85 rnd(45,55)
>         endif
>       elseif 8_PLAYER_GAME
>         land_position 85 rnd(35,45)
>       endif
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 2 0 0
>         elseif SWITCH_B
>           assign_to AT_TEAM 1 0 0
>         endif
>       endif
>     }
>   endif
>
>   if GENERATE_LAND_E
>     create_land
>     {
>       terrain_type PLACEHOLDER_TERRAIN
>       land_percent 100
>       base_size 0
>
>       if 5_PLAYER_GAME
>         if TWO_A
>           land_position 85 rnd(70,85)
>         elseif TWO_B
>           land_position 15 rnd(70,85)
>         endif
>       elseif 6_PLAYER_GAME
>         land_position 15 rnd(70,85)
>       elseif 7_PLAYER_GAME
>         if TWO_A
>           land_position 15 rnd(70,85)
>         elseif TWO_B
>           land_position 15 rnd(55,65)
>         endif
>       elseif 8_PLAYER_GAME
>         land_position 15 rnd(55,65)
>       endif
>
>       if UNEVEN_TEAMS
>         assign_to AT_TEAM -10 0 0
>       else
>         if SWITCH_A
>           assign_to AT_TEAM 1 0 0
>         elseif SWITCH_B
>           assign_to AT_TEAM 2 0 0
>         endif
>       endif
>     }
>   endif
> ```

**Vitruvius:** In `create_land` the word `ladn_position` is misspelt. It should be `land_position`. There is no error message for this, so the line simply does nothing.

Mended:

```rms
create_land
{
  terrain_type PLACEHOLDER_TERRAIN
  land_percent 100
  base_size 0

  if 4_PLAYER_GAME
    land_position 85 rnd(60,80)
  elseif 5_PLAYER_GAME
    if TWO_A
      land_position 85 rnd(45,55)
    elseif TWO_B
      land_position 85 rnd(60,80)
    endif
  elseif 6_PLAYER_GAME
    land_position 85 rnd(45,55)
  elseif 7_PLAYER_GAME
    if TWO_A
      land_position 85 rnd(35,45)
    elseif TWO_B
      land_position 85 rnd(45,55)
    endif
  elseif 8_PLAYER_GAME
    land_position 85 rnd(35,45)
  endif

  if UNEVEN_TEAMS
    assign_to AT_TEAM -10 0 0
  else
    if SWITCH_A
      assign_to AT_TEAM 2 0 0
    elseif SWITCH_B
      assign_to AT_TEAM 1 0 0
    endif
  endif
}
```

Everything else may stay as it is. Generate the map and see.

---

### 27

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> if GIGANTIC_MAP
> create_object STONE
> {
>   number_of_groups           5
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
> endif
>
> create_object DORADO
> {
>   number_of_objects 400
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 9
> }
>
> create_object SHORE_FISH
> {
>   clumping_factor 20
>   number_of_objects                   100
>   set_scaling_to_map_size
>   set_gaia_object_only
>  min_distance_group_placement  7
> }
>
>   create_elevation        4
>   {
>     base_terrain                GRASS
>     number_of_clumps     50
>     number_of_tiles     750
>     set_scale_by_groups
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object STONE
{
  number_of_groups           5
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
```

**2.** In `create_object SHORE_FISH` stands `clumping_factor 20`, a word for `create_land` or `create_terrain`. `create_object` does not know it.

```rms
create_object SHORE_FISH
{
  number_of_objects                   100
  set_scaling_to_map_size
  set_gaia_object_only
 min_distance_group_placement  7
}
```

**3.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 4`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>
  create_elevation        4
  {
    base_terrain                GRASS
    number_of_clumps     50
    number_of_tiles     750
    set_scale_by_groups
  }
```

I have read it, not played it: generate it once and look.

---

### 28

> **They ask:** Debug this piece of a random map script.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object BOAR
> {
>   number_of_objects          1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    7
>   max_distance_to_players    13
> }
>
> create_object HAWK
> {
>    number_of_objects         12
>    set_scaling_to_map_size
> }
>
> create_object MACAW
> {
>    number_of_objects         12
>    set_scaling_to_map_size
> }
>
> create_object SNAPPER
> {
>   number_of_objects 700
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 5
>   max_distance_to_other_zones 2
> }
>
> create_object SALMON
> {
>   number_of_objects 700
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 5
>   max_distance_to_other_zones 2
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects 1000
>   set_scaling_to_map_size
>   temp_min_distance_group_placement 7
> }
> if REGICIDE /* regicide objects */
> create_object VILLAGER
> {
>   number_of_objects             7
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
> create_object KING
> {
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       6
> }
> create_object CASTLE
> {
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    10
> }
> ```

**Vitruvius:** `if REGICIDE` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Put this in its place:

```rms
if REGICIDE /* regicide objects */
create_object VILLAGER
{
  number_of_objects             7
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
create_object KING
{
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       6
}
create_object CASTLE
{
  set_place_for_every_player
  min_distance_to_players    10
  max_distance_to_players    10
}
endif
```

The rest is in order.

---

### 29

> **They ask:** Short answer: which line, and what should it be?
>
> > *[Map of 4,509 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(998, 1001)
```

Right:

```rms
number_of_objects rnd(998,1001)
```

The game splits the script at every space, so `rnd(998, 1001)` falls in two. Write it in one piece: `rnd(998,1001)`.

---

### 30

> **They ask:** Something is incomplete here.
>
> ```rms
> <OBJECTS_GENERATION>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 25
>   max_distance_to_players 28
>   min_distance_group_placement 4
>   avoid_forest_zone 2
>   avoid_actor_area 2001
>   avoid_actor_area 2002
>   avoid_actor_area 2003
>   avoid_actor_area 2004
>   actor_area 2005
>   actor_area_radius 10
> }
>
> /* starting sheep */
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   find_closest
>   set_circular_placement
> }
>
> /* other sheep */
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 17
>   avoid_forest_zone 2
>   min_distance_group_placement 1
> }
>
> create_object BOAR {
>   number_of_groups 2
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_forest_zone 2
>   min_distance_to_players 16
>   max_distance_to_players 18
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** The value after `group_placement_radius` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 2 is my choice and not my knowledge.

Mended:

```rms
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 25
  max_distance_to_players 28
  min_distance_group_placement 4
  avoid_forest_zone 2
  avoid_actor_area 2001
  avoid_actor_area 2002
  avoid_actor_area 2003
  avoid_actor_area 2004
  actor_area 2005
  actor_area_radius 10
}
```

Nothing else here troubles me. Try it in the game.

---

### 31

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> create_player_lands
> {
> terrain_type                     WATER
> if NORTH
> left_border                      3
> right_border                     55
> top_border                       3
> bottom_border                    55
> border_fuzziness    20
>
> else if SOUTH
> left_border                      55
> right_border                     3
> top_border                       55
> bottom_border                   3
> border_fuzziness    20
>
> elseif EAST
> left_border                      55
> right_border                     3
> top_border                       3
> bottom_border                    55
> border_fuzziness    20
>
> elseif WEST
> left_border                      3
> right_border                     55
> top_border                       55
> bottom_border                    3
> border_fuzziness    20
>
> endif
>
> land_percent                     30
> base_size                        5
> other_zone_avoidance_distance    1
> clumping_factor       1
> }
>
> create_land
> {
> terrain_type                     SHALLW
> if NORTH
> left_border                      57
> right_border                     0
> top_border                       14
> bottom_border                    0
>
> elseif SOUTH
> left_border                      0
> right_border                     57
> top_border                       0
> bottom_border                    14
>
> elseif EAST
> left_border                      0
> right_border                     57
> top_border                       14
> bottom_border                    0
>
> elseif WEST
> left_border                      57
> right_border                     0
> top_border                       0
> bottom_border                    14
>
> endif
> land_id                          21
> land_percent                     45
> border_fuzziness                 3
>
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

```rms
create_player_lands
{
terrain_type                     WATER
if NORTH
left_border                      3
right_border                     55
top_border                       3
bottom_border                    55
border_fuzziness    20

elseif SOUTH
left_border                      55
right_border                     3
top_border                       55
bottom_border                   3
border_fuzziness    20

elseif EAST
left_border                      55
right_border                     3
top_border                       3
bottom_border                    55
border_fuzziness    20

elseif WEST
left_border                      3
right_border                     55
top_border                       55
bottom_border                    3
border_fuzziness    20

endif

land_percent                     30
base_size                        5
other_zone_avoidance_distance    1
clumping_factor       1
}
```

**2.** `SHALLW` is a slip for `SHALLOW`. Names must be right to the last letter, and the game gives no warning.

```rms
create_land
{
terrain_type                     SHALLOW
if NORTH
left_border                      57
right_border                     0
top_border                       14
bottom_border                    0

elseif SOUTH
left_border                      0
right_border                     57
top_border                       0
bottom_border                    14

elseif EAST
left_border                      0
right_border                     57
top_border                       14
bottom_border                    0

elseif WEST
left_border                      57
right_border                     0
top_border                       0
bottom_border                    14

endif
land_id                          21
land_percent                     45
border_fuzziness                 3

}
```

The rest of the piece is sound. The game has the last word.

---

### 32

> **They ask:** Can you mend this?
>
> > *[Map of 3,323 characters, whole in the lesson itself.]*

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object STONE
{
   number_of_objects 3  /* starting stone reduced to 43 from 54 to compensate */
   number_of_groups 1
   set_tight_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    14
   max_distance_to_other_zones 5
   min_distance_group_placement 12
   avoid_forest_zone 2
   avoid_actor_area 66
}
```

The rest of the piece is sound. The game has the last word.

---

### 33

> **They ask:** Find the bug in this.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object RELIC
> {
>     if TINY_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 30
>     elseif SMALL_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 30
>     elseif MEDIUM_MAP
>    number_of_objects            5
>    temp_min_distance_group_placement 40
>     elseif LARGE_MAP
>    number_of_objects            7
>    temp_min_distance_group_placement 40
>     elseif HUGE_MAP
>    number_of_objects            8
>    temp_min_distance_group_placement 40
>     elseif GIGANTIC_MAP
>    number_of_objects            999
>    temp_min_distance_group_placement 45
>     elseif LUDIKRIS_MAP
>    number_of_objects            999
>    temp_min_distance_group_placement 60
>     endif
>    set_gaia_object_only
>    avoid_forest_zone 1
>    min_distance_to_players 30
>    terrain_to_place_on DLC_DRYGRASS
> }
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
>   base_terrain      GRASS2
>   number_of_clumps     999999
>   number_of_tiles               999999
>   spacing 2
> }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. Whether it plays well is another question, and that one the game must answer.

---

### 34

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <LAND_GENERATION>
>   create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>
>     if LUDIKRIS_MAP
>       number_of_tiles 256
>     else
>       number_of_tiles 192
>     endif
>
>     base_size 4
>     clumping_factor 15
>     other_zone_avoidance_distance 2
>
>     if TINY_MAP
>       circle_radius 32 0
>     elseif SMALL_MAP
>       circle_radius 34 0
>     elseif MEDIUM_MAP
>       circle_radius 35 0
>     elseif LARGE_MAP
>       circle_radius 37 0
>     elseif HUGE_MAP
>       circle_radius 38 0
>     elseif GIGANTIC_MAP
>       circle_radius 39 0
>     elseif LUDIKRIS_MAP
>       circle_radius 40 0
>     endif
>   }
>
> <ELEVATION_GENERATION>
>
>   create_elevation 5
>   {
>     enable_balanced_elevation
>     base_terrain BASE_TERRAIN
>
>     if TINY_MAP
>       number_of_tiles 1434
>       number_of_clumps 67
>     elseif SMALL_MAP
>       number_of_tiles 2150
>       number_of_clumps 101
>     elseif MEDIUM_MAP
>       Number_Of_Tiles 2867
>       number_of_clumps 134
>     elseif LARGE_MAP
>       number_of_tiles 4096
>       number_of_clumps 192
>     elseif HUGE_MAP
>       number_of_tiles 4915
>       number_of_clumps 230
>     elseif GIGANTIC_MAP
>       number_of_tiles 5939
>       number_of_clumps 278
>     elseif LUDIKRIS_MAP
>       number_of_tiles 23552
>       number_of_clumps 1104
>     endif
>   }
> ```

**Vitruvius:** Commands are written in small letters only. `Number_Of_Tiles` is not the same word as `number_of_tiles`, so the game does not know it.

Here it is as it should be:

```rms
create_elevation 5
{
  enable_balanced_elevation
  base_terrain BASE_TERRAIN

  if TINY_MAP
    number_of_tiles 1434
    number_of_clumps 67
  elseif SMALL_MAP
    number_of_tiles 2150
    number_of_clumps 101
  elseif MEDIUM_MAP
    number_of_tiles 2867
    number_of_clumps 134
  elseif LARGE_MAP
    number_of_tiles 4096
    number_of_clumps 192
  elseif HUGE_MAP
    number_of_tiles 4915
    number_of_clumps 230
  elseif GIGANTIC_MAP
    number_of_tiles 5939
    number_of_clumps 278
  elseif LUDIKRIS_MAP
    number_of_tiles 23552
    number_of_clumps 1104
  endif
}
```

The rest is in order. I take for granted that `SPAWN_TERRAIN`, `BASE_TERRAIN` are defined in a part you did not send.

---

### 35

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <ELEVATION_GENERATION>
>   create_elevation 0
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>
>     if 2_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 3_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 4_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 5_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 6_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     elseif 7_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     else if 8_PLAYER_GAME
>       number_of_tiles 0
>       number_of_clumps 0
>     endif
>   }
>
> <TERRAIN_GENERATION>
>   if THEME_AMERICAN
>     color_correction CC_JUNGLE
>   elseif THEME_COLD
>     color_correction CC_WINTER
>   elseif THEME_AFRICAN
>     color_correction CC_DESERT
>   elseif THEME_EASTERN
>     color_correction CC_DESERT
>   elseif THEME_TROPICAL
>     color_correction CC_JUNGLE
>   elseif THEME_MANGROVE
>     color_correction CC_JUNGLE
>   elseif THEME_AUTUMN
>     color_correction CC_AUTUMN
>   elseif THEME_AUTUMN_COLD
>     color_correction CC_WINTER
>   endif
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain FISH_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 4
>   }
>
>   create_terrain PLACEHOLDER_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 3
>   }
>
>   create_terrain FISH_TERRAIN
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     terrain_mask 1
>   }
>
>   create_terrain BASE_TERRAIN
>   {
>     base_terrain PLACEHOLDER_TERRAIN
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>   }
>
>   create_terrain WATER_TERRAIN
>   {
>     base_terrain FISH_TERRAIN
>
>     if LARGE_MAP
>       number_of_tiles 94
>       number_of_clumps 94
>     elseif HUGE_MAP
>       number_of_tiles 94
>       number_of_clumps 94
>     elseif GIGANTIC_MAP
>       number_of_tiles 82
>       number_of_clumps 82
>     elseif LUDIKRIS_MAP
>       number_of_tiles 42
>       number_of_clumps 42
>     else
>       number_of_tiles 64
>       number_of_clumps 64
>     endif
>
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>   }
> ```

**Vitruvius:** Wrong:

```rms
else if 8_PLAYER_GAME
```

Right:

```rms
elseif 8_PLAYER_GAME
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 36

> **They ask:** More than one thing is wrong here. Mend them.
>
> > *[Map of 3,359 characters, whole in the lesson itself.]*

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** `land_percent` and `number_of_tiles` exclude each other, and `create_terrain WOODIES_B` has both. Keep one. I kept the percentage, for that grows with the size of the map.

```rms
create_terrain WOODIES_B
{
  base_terrain                   SNOW
  land_percent                   100
  number_of_clumps               1000
}
```

**2.** Count the braces at `create_terrain WOODIES_B`: one is opened and two are closed.

```rms
create_terrain WOODIES_B
{
  base_terrain                   SNOW
  land_percent                   100
  number_of_clumps               1000
}
```

**3.** The block of `create_terrain VODA` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_terrain VODA
{
  base_terrain                   LAYER_A
  number_of_clumps               12
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_groups
  set_flat_terrain_only
  height_limits 0 0
if EMPIRE_WARS
  set_avoid_player_start_areas
endif
}
```

Everything else may stay as it is. Generate the map and see.

---

### 37

> **They ask:** Is a comment able to break a map?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object ELEPHANT
> {
>   number_of_groups 9999
>   number_of_objects 1
>   group_placement_radius 3
>   set_loose_grouping
>   set_gaia_object_only
>   terrain_to_place_on SAVANNAH
>   temp_min_distance_group_placement 22
>   avoid_forest_zone 2
>   min_distance_group_placement 2
> }
>
> /* distant gold and stone done per island*/
>
> create_object GOLD
> {
> if TINY_MAP
>   number_of_groups 4
>   number_of_objects 4
> elseif SMALL_MAP
>   number_of_groups 6
>   number_of_objects 4
> elseif MEDIUM_MAP
>   number_of_groups 8
>   number_of_objects 4
> elseif LARGE_MAP
>   number_of_groups 12
>   number_of_objects 4
> elseif HUGE_MAP
>   number_of_groups 16
>   number_of_objects 4
> elseif GIGANTIC_MAP
>   number_of_groups 18
>   number_of_objects 4
> else
>   number_of_groups 80
>   number_of_objects 4
> endif
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 557
>   temp_min_distance_group_placement 16
>   min_distance_group_placement 3
>   max_distance_to_other_zones 6
>   avoid_forest_zone 3
> }
>
> create_object GOLD
> {
> if TINY_MAP
>   number_of_groups 4
>   number_of_objects 4
> elseif SMALL_MAP
>   number_of_groups 6
>   number_of_objects 4
> elseif MEDIUM_MAP
>   number_of_groups 8
>   number_of_objects 4
> elseif LARGE_MAP
>   number_of_groups 12
>   number_of_objects 4
> elseif HUGE_MAP
>   number_of_groups 16
>   number_of_objects 4
> elseif GIGANTIC_MAP
>   number_of_groups 18
>   number_of_objects 4
> else
>   number_of_groups 80
>   number_of_objects 4
> endif
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 558
>   temp_min_distance_group_placement 16
>   min_distance_group_placement 3
>   max_distance_to_other_zones 6
>   avoid_forest_zone 3
> }
> ```

**Vitruvius:** `*/` sticks to the word before it, so the game does not see where the remark ends, and goes on treating the script as remark.

Put this in its place:

```rms
/* distant gold and stone done per island */
```

The rest of the piece is sound. The game has the last word. I take for granted that `ELEPHANT`, `SAVANNAH` are defined in a part you did not send.

---

### 38

> **They ask:** I deleted a number by mistake, I think. Where?
>
> ```rms
> <TERRAIN_GENERATION>
> #include_drs F_ColorCorrection.inc
>
> /* PRIMARY FOREST */
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   land_percent                   100
> }
>
> /* CENTRAL FOREST */
>
> create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 4
>   land_percent                   5
>   number_of_clumps               24
>   clumping_factor 100
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain WOODIES
> {
>   base_terrain                   WOODIES_B
>   land_percent                   2
>   number_of_clumps               140
>   terrain_mask 2
> }
>
>   create_terrain WOODIES_B
> {
>   base_terrain                   LAYER_A
>   spacing_to_other_terrain_types 1
>   land_percent                   4
>   number_of_clumps               54
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> /*
> create_terrain VODA
> {
>   base_terrain                   LAYER_C
>   spacing_to_other_terrain_types 1
>   number_of_tiles    100
>   number_of_clumps               4
>   set_scale_by_groups
> }
>
> #define WMASK_VODA
> #include_drs F_WaterMasking.inc
>
> */
>
> /* VISUAL PATCH 1 */
>
>    create_terrain LAYER_B
> {
>   base_terrain                   LAYER_A
>   number_of_clumps               18
>   spacing_to_other_terrain_types 0
>   land_percent                   8
>   set_scale_by_size
> }
>
>    create_terrain DLC_ROCK
> {
>   base_terrain                   LAYER_B
>   number_of_clumps
>   spacing_to_other_terrain_types 2
>   land_percent                   100
>   set_scale_by_size
> }
>
>    create_terrain LAYER_A
> {
>   base_terrain                   LAYER_B
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> terrain_mask 1
> }
>
>    create_terrain LAYER_B
> {
>   base_terrain                   DLC_ROCK
>   number_of_clumps               1000
>   spacing_to_other_terrain_types 0
>   land_percent                   100
>   set_scale_by_size
> }
> ```

**Vitruvius:** The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1000 is my choice and not my knowledge.

The piece mended:

```rms
create_terrain DLC_ROCK
{
  base_terrain                   LAYER_B
  number_of_clumps               1000
  spacing_to_other_terrain_types 2
  land_percent                   100
  set_scale_by_size
}
```

I have read it, not played it: generate it once and look.

---

### 39

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement  /* note this is only currently valid entry */
>
> /* ****************************************************** */
> <LAND_GENERATION>
> base_terrain MED_WATER
>
> create_player_lands
> {
>   land_id 8
> terrain_type                     GRASS
> land_percent                     15
> base_size                        12
> other_zone_avoidance_distance    16
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain GRASS2
> {
> base_terrain                   MED_WATER
> number_of_clumps               8
> spacing_to_other_terrain_types 1
> land_percent 100
> }
>
> /* PRIMARY FOREST */
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   16
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> // PRIMARY PATCH
>
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               16
>   spacing_to_other_terrain_types 1
>   land_percent                   400
>   set_scale_by_size
> }
>
> /* SECONDARY FOREST */
>
> create_terrain FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

```rms
create_player_lands
{
terrain_type                     GRASS
land_percent                     15
base_size                        12
other_zone_avoidance_distance    16
}
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* PRIMARY PATCH */
```

**3.** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 4. If you meant another share, write that.

```rms
create_terrain GRASS3
{
  base_terrain                   GRASS
  number_of_clumps               16
  spacing_to_other_terrain_types 1
  land_percent                   4
  set_scale_by_size
}
```

I found nothing else wrong in what you sent.

---

### 40

> **They ask:** Everything below a comment is ignored.
>
> > *[Map of 3,851 characters, whole in the lesson itself.]*

**Vitruvius:** The `*/` at the end of this remark is missing, and the remark swallows what comes after it. A later `*/` does not save you, for remarks may stand inside one another, and each needs its own end.

So it should stand:

```rms
/* PRIMARY FOREST */
```

I have read it, not played it: generate it once and look.

---

### 41

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <TERRAIN_GENERATION>
> /* outside forest */
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terraain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
> create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
>
> create_terrain GRASS { base_terrain LEAVES land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 4 terrain_mask 2 }
>
> /* small forests */
> create_terrain FOREST {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 1
>   number_of_clumps 3
>   set_scale_by_groups
>   set_avoid_player_start_areas 32
> }
>
> /* cosmetic terrain mixing */
> create_terrain UNDERBRUSH {
>   base_terrain GRASS
>   land_percent 6
>   number_of_clumps 4
>   set_scale_by_groups
>   terrain_mask 2
>   set_avoid_player_start_areas 30
> }
> create_terrain UNDERBRUSH {
>   base_terrain UNDERBRUSH
>   base_layer GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
>
> create_terrain LEAVES {
>   base_terrain GRASS
>   land_percent 4
>   number_of_clumps 3
>   set_scale_by_groups
>   terrain_mask 2
>   set_avoid_player_start_areas 30
> }
> create_terrain LEAVES {
>   base_terrain LEAVES
>   base_layer GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
>   set_avoid_player_start_areas 30
> }
>
> create_terrain GRASS3 {
>   base_terrain GRASS
>   land_percent 2
>   number_of_clumps 2
>   set_scale_by_groups
>   terrain_mask 2
>   set_avoid_player_start_areas 30
> }
> create_terrain GRASS3 {
>   base_terrain GRASS3
>   base_layer GRASS
>   land_percent 100
>   number_of_clumps 9320
>   set_scale_by_groups
>   spacing_to_other_terrain_types 2
> }
> ```

**Vitruvius:** In `create_terrain FOREST` the word `base_terraain` is misspelt. It should be `base_terrain`. There is no error message for this, so the line simply does nothing.

So it should stand:

```rms
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
```

The rest of the piece is sound. The game has the last word.

---

### 42

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object 有好果子吃 { resource_delta rnd(-124,375) number_of_objects 6 number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object GOLD { resource_delta rnd(-799,1200) number_of_objects 8 group_placement_radius 2 number_of_groups set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object STONE { resource_delta rnd(-349,650) number_of_objects 6 number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object 有好果子吃 { resource_delta rnd(-124,1875) number_of_objects 4 number_of_groups 1 set_gaia_object_only set_tight grouping set_scaling_to_map_size min_distance_group_placement 4 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
>
> create_object 有好果子吃 { resource_delta rnd(-124,875) number_of_objects 5 number_of_groups 2 set_gaia_object_only set_scaling_to_player_number set_tight_grouping group_variance 1 min_distance_group_placement 4 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
> }
>
> create_object GOLD { resource_delta rnd(-799,1700) number_of_objects 6 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placmeent 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The value after `number_of_groups` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 1 is my choice and not my knowledge.

```rms
create_object GOLD { resource_delta rnd(-799,1200) number_of_objects 8 group_placement_radius 2 number_of_groups 1 set_scaling_to_player_number set_gaia_object_only set_tight_grouping min_distance_group_placement 6 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
```

**2.** `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

```rms
create_object 有好果子吃 { resource_delta rnd(-124,1875) number_of_objects 4 number_of_groups 1 set_gaia_object_only set_tight_grouping set_scaling_to_map_size min_distance_group_placement 4 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
```

**3.** After `create_object 有好果子吃` stands a second `}` that closes nothing. Take it out.

```rms
create_object 有好果子吃 { resource_delta rnd(-124,875) number_of_objects 5 number_of_groups 2 set_gaia_object_only set_scaling_to_player_number set_tight_grouping group_variance 1 min_distance_group_placement 4 temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
```

**4.** In `create_object GOLD` the word `min_distance_group_placmeent` is misspelt. It should be `min_distance_group_placement`. There is no error message for this, so the line simply does nothing.

```rms
create_object GOLD { resource_delta rnd(-799,1700) number_of_objects 6 number_of_groups 1 set_gaia_object_only set_tight_grouping min_distance_group_placement 5 set_scaling_to_map_size temp_min_distance_group_placement 6 min_distance_to_players 18 avoid_forest_zone 1 }
```

The rest is in order.

---

### 43

> **They ask:** One of my settings is ignored, though it is spelled right.
>
> ```rms
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_JUNGLE
>
> create_terrain DLC_ROCK { base_terrain GRASS land_percent 100 number_of_clumps 9320 height_limits 1 7 }
>
> create_terrain DLC_MANGROVESHALLOW {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 1 7
>   spacing_to_other_terrain_types 1
>   set_flat_terrain_only
> }
> create_terrain DLC_MANGROVESHALLOW {
>   base_terrain DLC_ROCK
>   land_percent 100
>   number_of_clumps 9320
>   height_limits 1 7
>   spacing_to_other_terrain_types 1
> }
> set_flat_terrain_only
>
> create_terrain RICE_FARM_66% { base_terrain DLC_MANGROVESHALLOW land_percent 100 number_of_clumps 9320 height_limits 1 7 terrain_mask 2 }
> create_terrain RICE_FARM_66% { base_terrain DLC_MANGROVESHALLOW land_percent 100 number_of_clumps 9320 height_limits 1 7 terrain_mask 2 }
> create_terrain RICE_FARM_66% { base_terrain DLC_MANGROVESHALLOW land_percent 100 number_of_clumps 9320 height_limits 1 7 terrain_mask 2 }
> create_terrain RICE_FARM_66% { base_terrain DLC_MANGROVESHALLOW land_percent 100 number_of_clumps 9320 height_limits 1 7 terrain_mask 2 }
> ```

**Vitruvius:** The block of `create_terrain DLC_MANGROVESHALLOW` is closed one line too early, and `set_flat_terrain_only` is left outside. A setting counts only between the braces.

Mended:

```rms
create_terrain DLC_MANGROVESHALLOW {
  base_terrain DLC_ROCK
  land_percent 100
  number_of_clumps 9320
  height_limits 1 7
  spacing_to_other_terrain_types 1
  set_flat_terrain_only
}
```

The rest of the piece is sound. The game has the last word.

---

### 44

> **They ask:** Is anything wrong here?
>
> > *[Map of 4,698 characters, whole in the lesson itself.]*

**Vitruvius:** I find no fault in it: every one of the 23 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 45

> **They ask:** The name I defined is not known further down.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> const ICY_PASSABLES 26
>
> create_terrain ICY_PASSABLES
> {
> base_terrain WATER
> land_percent                     2
> number_of_clumps                 10
> spacing_to_other_terrain_types   1
> set_flat_terrain_only
> terrain_mask 2
> }
>
> #define WMASK_NOSEASONS
> #include_drs F_WaterMasking.inc
>
> /*
> start_random
> percent_chance 50
> create_terrain ICE
> {
> base_terrain SNOW
> land_percent                     1
> number_of_clumps                 6
> spacing_to_other_terrain_types   1
> set_avoid_player_start_areas
> set_flat_terrain_only
> }
> end_random
> */
>
> /* FROZEN LAKES */
>
> create_terrain ICE
> {
> base_terrain SNOW
> land_percent                     1
> number_of_clumps                 8
> spacing_to_other_terrain_types   1
> set_avoid_player_start_areas
> set_flat_terrain_only
> }
> ```

**Vitruvius:** The `#` is missing. Without it `const` is no word of this language, and the name gets no number.

So it should stand:

```rms
#const ICY_PASSABLES 26
```

Everything else may stay as it is. Generate the map and see.

---

[Next page](wounds_v1_02.md)
