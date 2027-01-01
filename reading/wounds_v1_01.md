# Bug and cure: real maps, broken and mended, page 1 of 34

### 1

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 4,770 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

Here is the whole map, from its first line to its last:

> *[Map of 4,771 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 2

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 6,022 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- `start random` must be one word: `start_random`. Cut in two, no lot begins here.
- `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.
- The block of `create_elevation 7` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

Here is the whole map, from its first line to its last:

> *[Map of 6,002 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 3

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 4,420 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.
- `number_of_objects` stands there without its number. It needs one. Which you had, I cannot see; I wrote 25, so change it if you meant another.

Here is the whole map, from its first line to its last:

> *[Map of 4,420 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 4

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> ```rms
> /* ************************************ */
> /* NC17v3_Bedouins */
> /* ************************************ */
>
> <PLAYER_SETUP>
>
> random_placement
> nomad_resources
>
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands
> {
> terrain_type DIRT
> land_percent 100
> clumping_factor 15
> left_border 7
> right_border 7
> top_border 7
> bottom_border 7
> }
>
> <TERRAIN_GENERATION>
>
> create_terrain DESERT
> {
> base_terrain DIRT
> land_percent 100
> spacing_to_other_terrain_types 7
> }
>
> create_terrain FOREST
> {
> land_percent 100
> base_terrain GRASS
> }
>
> create_terrain PALM_DESERT
> {
> base_terrain DESERT
> spacing_to_other_terrain_types 2
> land_percent 8
> number_of_clumps 15
> set_avoid_player_start_areas
> set_scale_by_groups
> }
>
> create_terrain WATER
> {
> base_terrain PALM_DESERT
> land_percent 1
> number_of_clumps 15
> set_scale_by_groups
> }
> }
>
> <OBJECTS_GENERATION>
>
> create_object VILLAGER
> {
> set_place_for_every_player
> min_distance_to_players 8
> max_distance_to_players 70
> terrain_to_place_on DESERT
> }
>
> if REGICIDE
>
> create_object VILLAGER
> {
> number_of_objects 7
> set_place_for_every_player
> min_distance_to_players 6
> max_distance_to_players 7
> }
>
> create_object KING
> {
> set_place_for_every_player
> min_distance_to_players 6
> max_distance_to_players 7
> }
>
> create_object CASTLE
> {
> set_place_for_every_player
> min_distance_to_players 10
> max_distance_to_players 11
> }
>
> endif
>
> create_object SHORE_FISH
> {
> number_of_objects 200
> set_scaling_to_map_size
> Set_Gaia_Object_Only
> resource_delta 100
> }
>
> create_object SHEEP
> {
> number_of_objects 3
> number_of_groups 5
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 25
> terrain_to_place_on DESERT
> }
>
> create_object BOAR
> {
> number_of_objects 1
> number_of_groups 4
> set_loose_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 28
> terrain_to_place_on DESERT
> }
>
> create_object DEER
> {
> number_of_objects 3
> number_of_groups 3
> group_placement_radius 3
> set_loose_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 32
> terrain_to_place_on DESERT
> }
>
> create_object RELIC
> {
> number_of_objects 5
> min_distance_to_players 15
> min_distance_group_placement 5
> temp_min_distance_group_placement 25
> terrain_to_place_on DESERT
> }
>
> create_object FORAGE
> {
> number_of_objects 5
> number_of_groups 3
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 30
> min_distance_group_placement 9
> terrain_to_place_on DESERT
> }
>
> create_object GOLD
> {
> number_of_objects 6
> number_of_groups 6
> group_placement_radius 3
> set_tight_grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 22
> min_distance_group_placement 9
> terrain_to_place_on DESERT
> }
>
> create_object STONE
> {
> number_of_objects 4
> number_of_groups 4
> group_placement_radius 3
> set_tight grouping
> set_gaia_object_only
> set_scaling_to_map_size
> temp_min_distance_group_placement 25
> min_distance_group_placement 9
> terrain_to_place_on DESERT
> }
>
> <ELEVATION_GENERATION>
> ```

**Vitruvius:** Three things were wrong:

- There is one `}` too many: the block of `create_terrain WATER` is already closed when it comes.
- `Set_Gaia_Object_Only` has capitals, and this language tells large letters from small ones. Commands are written small: `set_gaia_object_only`.
- `set_tight grouping` must be one word: `set_tight_grouping`. Cut in two, it is no command, and the setting is lost.

Here is the whole map, from its first line to its last:

```rms
/* ************************************ */
/* NC17v3_Bedouins */
/* ************************************ */

<PLAYER_SETUP>

random_placement
nomad_resources

<LAND_GENERATION>

base_terrain GRASS

create_player_lands
{
terrain_type DIRT
land_percent 100
clumping_factor 15
left_border 7
right_border 7
top_border 7
bottom_border 7
}

<TERRAIN_GENERATION>

create_terrain DESERT
{
base_terrain DIRT
land_percent 100
spacing_to_other_terrain_types 7
}

create_terrain FOREST
{
land_percent 100
base_terrain GRASS
}

create_terrain PALM_DESERT
{
base_terrain DESERT
spacing_to_other_terrain_types 2
land_percent 8
number_of_clumps 15
set_avoid_player_start_areas
set_scale_by_groups
}

create_terrain WATER
{
base_terrain PALM_DESERT
land_percent 1
number_of_clumps 15
set_scale_by_groups
}

<OBJECTS_GENERATION>

create_object VILLAGER
{
set_place_for_every_player
min_distance_to_players 8
max_distance_to_players 70
terrain_to_place_on DESERT
}

if REGICIDE

create_object VILLAGER
{
number_of_objects 7
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
}

create_object KING
{
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 7
}

create_object CASTLE
{
set_place_for_every_player
min_distance_to_players 10
max_distance_to_players 11
}

endif

create_object SHORE_FISH
{
number_of_objects 200
set_scaling_to_map_size
set_gaia_object_only
resource_delta 100
}

create_object SHEEP
{
number_of_objects 3
number_of_groups 5
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 25
terrain_to_place_on DESERT
}

create_object BOAR
{
number_of_objects 1
number_of_groups 4
set_loose_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 28
terrain_to_place_on DESERT
}

create_object DEER
{
number_of_objects 3
number_of_groups 3
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 32
terrain_to_place_on DESERT
}

create_object RELIC
{
number_of_objects 5
min_distance_to_players 15
min_distance_group_placement 5
temp_min_distance_group_placement 25
terrain_to_place_on DESERT
}

create_object FORAGE
{
number_of_objects 5
number_of_groups 3
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 30
min_distance_group_placement 9
terrain_to_place_on DESERT
}

create_object GOLD
{
number_of_objects 6
number_of_groups 6
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 22
min_distance_group_placement 9
terrain_to_place_on DESERT
}

create_object STONE
{
number_of_objects 4
number_of_groups 4
group_placement_radius 3
set_tight_grouping
set_gaia_object_only
set_scaling_to_map_size
temp_min_distance_group_placement 25
min_distance_group_placement 9
terrain_to_place_on DESERT
}

<ELEVATION_GENERATION>
```

I changed nothing else. I have read it, not played it.

---

### 5

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,660 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.
- `lad_percent` is no command; the name is `land_percent`. The game says nothing about it: it passes over the word, and the setting is lost.
- `terrain_to_place_on GRASS` has no meaning inside `create_terrain`. It belongs in `create_object`. Here the game passes over it, so I took it out.

Here is the whole map, from its first line to its last:

> *[Map of 5,636 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 6

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 6,319 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- `max_distance_to_other_zones         4` stands below the `}` of `create_object SNAPPER`, outside every block, and there it means nothing. It belongs inside.

Here is the whole map, from its first line to its last:

> *[Map of 6,321 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 7

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 4,707 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- `#const` takes no `=`. Only spaces stand between the name and its number.
- In `create_object SHEEP` the least distance, 5, is greater than the greatest, 3. The game finds no such place and lays nothing, without a word.
- `if REGICIDE` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Here is the whole map, from its first line to its last:

> *[Map of 4,711 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 8

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 3,638 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 100. If you meant another share, write that.
- That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

Here is the whole map, from its first line to its last:

> *[Map of 3,640 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 9

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 6,298 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.

Here is the whole map, from its first line to its last:

> *[Map of 6,286 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 10

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 4,090 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- You give the size of `create_terrain DLC_DRYGRASS` twice, once in percent and once in tiles. Only one of them may stand there.
- `#const` takes no `=`. Only spaces stand between the name and its number.
- `create_elevation 5` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Here is the whole map, from its first line to its last:

> *[Map of 4,089 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 11

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 4,788 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- After `create_terrain SHALLOW` stands a second `}` that closes nothing. Take it out.

Here is the whole map, from its first line to its last:

> *[Map of 4,786 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 12

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,400 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Here is the whole map, from its first line to its last:

> *[Map of 5,399 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 13

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,514 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.
- There is no `WAER`. The name is `WATER`. The game does not complain of a name it does not know, so you only see it on the map.
- `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

Here is the whole map, from its first line to its last:

> *[Map of 5,505 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 14

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,249 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

Here is the whole map, from its first line to its last:

> *[Map of 5,249 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 15

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 6,328 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.
- In `create_land` the word `borderf_uzziness` is misspelt. It should be `border_fuzziness`. There is no error message for this, so the line simply does nothing.

Here is the whole map, from its first line to its last:

> *[Map of 6,328 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 16

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,377 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- `Set_Scale_By_Groups` has capitals, and this language tells large letters from small ones. Commands are written small: `set_scale_by_groups`.
- `create_terrain DLC_DRYGRASS` has no closing `}`. That one sign keeps the commands apart.
- The block of `create_object GOLD` is closed one line too early, and `avoid_forest_zone 2` is left outside. A setting counts only between the braces.

Here is the whole map, from its first line to its last:

> *[Map of 5,381 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 17

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,347 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.
- `OAKTREE` must lie at least 5 tiles from the players and at most 4. No tile does both, so none is placed. The two numbers have changed places.

Here is the whole map, from its first line to its last:

> *[Map of 5,346 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 18

> **They ask:** This map is broken. I need the complete mended file.
>
> ```rms
> // Blind Random Expansions
>
> start_random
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
> ```

**Vitruvius:** Two things were wrong:

- That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.
- `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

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

### 19

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,165 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- `set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.
- For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Here is the whole map, from its first line to its last:

> *[Map of 5,188 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 20

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,428 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- Between `/*` and the first word a space is missing. Without it this is no remark to the game.
- `number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 1000, so change it if you meant another.

Here is the whole map, from its first line to its last:

> *[Map of 5,448 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 21

> **They ask:** This map is broken. I need the complete mended file.
>
> > *[Map of 5,714 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

Here is the whole map, from its first line to its last:

> *[Map of 5,717 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 22

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,806 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Here is the whole map, from its first line to its last:

> *[Map of 5,827 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 23

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 4,424 characters, whole in the lesson itself.]*

**Vitruvius:** Two things were wrong:

- In `create_terrain FOREST` stands `min_distance_to_players 12`, a word for `create_object`. `create_terrain` does not know it.
- There is no `GRAS3`. The name is `GRASS3`. The game does not complain of a name it does not know, so you only see it on the map.

Here is the whole map, from its first line to its last:

> *[Map of 4,396 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 24

> **They ask:** Repair this script, and send me all of it, not only the changes.
>
> > *[Map of 5,689 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- The `endif` that belongs to `if TINY_MAP` is gone. Each `if` needs one, however many `elseif` stand between.

Here is the whole map, from its first line to its last:

> *[Map of 5,695 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 25

> **They ask:** Mend this map and give me the whole file back.
>
> ```rms
> /* ************ MONGOLIA ************ */
> /* 21 DEC 99 */
>
> #include_drs random_map.def 54000
>
> /* ****************************************************** */
> <PLAYER_SETUP>
>   random_placement  /* note this is only currently valid entry */
>
> /* ****************************************************** */
> <LAND_GENERATION>
>
> base_terrain                     DIRT
>
> create_player_lands
> {
>   land_id 9
>   terrain_type                     DIRT
>   land_percent                       25
>   base_size                           9
>   border_fuzziness                   15
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> /* PRIMARY FOREST */
>
> create_terrain PINE_FOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               20
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
>
> create_terrain SNOW_FOREST
> {
>   base_terrain                   PINE_FOREST
>   land_percent                   3
>   number_of_clumps               30
>   set_scale_by_groups
> }
>
> /* PRIMARY PATCH */
>
> create_terrain DIRT3
> {
>   base_terrain                   DIRT
>   number_of_clumps               50
>   spacing_to_other_terrain_types 1
>   land_percent                   14
>   set_scale_by_size
> }
>
> /* SECONDARY PATCH */
>
>  create_terrain DIRT_SNOW
> {
>   base_terrain                   DIRT
>   number_of_clumps               8
>   spacing_to_other_terrain_types 1
>   land_percent                   5
>   set_scale_by_size
> }
>
> create_terrain DIRT_SNOW
> {
>   base_terrain                   DIRT
>   number_of_clumps               12
>   spacing_to_other_terrain_types 1
>   land_percent                   3
>   set_scale_by_size
> }
>
> /* TERTIARY PATCH */
>
>  create_terrain GRASS3
> {
>   base_terrain                   DIRT
>   number_of_clumps               10
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <OBJECTS_GENERATION>
>
> #include_drs land_resources.inc 54103
>
> create_object DEER
> {
>    number_of_objects 4
>    group_variance 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
> }
>
> create_object PINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
>
> create_object STONE
> {
>   number_of_groups           2
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players       40
>   min_distance_group_placement  9
> }
>
> /* ****************************************************** */
>
>
> create_elevation        7
> {
>   base_terrain                DIRT
>   number_of_clumps     15
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 30
> max_number_of_cliffs 60
> min_length_of_cliff  5
> max_length_of_cliff  20
> ```

**Vitruvius:** Two things were wrong:

- You gave the lands of the players a `land_id`. That cuts the tie between land and player, and `set_place_for_every_player` finds nobody. Take the line out.
- `create_elevation 7` has no business in the section before it. Its own heading, `<ELEVATION_GENERATION>`, has been lost.

Here is the whole map, from its first line to its last:

> *[Map of 3,003 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 26

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 6,261 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- `#const` takes no `=`. Only spaces stand between the name and its number.

Here is the whole map, from its first line to its last:

> *[Map of 6,259 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 27

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 4,334 characters, whole in the lesson itself.]*

**Vitruvius:** One thing was wrong:

- `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

Here is the whole map, from its first line to its last:

> *[Map of 4,337 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 28

> **They ask:** Mend this map and give me the whole file back.
>
> > *[Map of 3,898 characters, whole in the lesson itself.]*

**Vitruvius:** Three things were wrong:

- `start random` must be one word: `start_random`. Cut in two, no lot begins here.
- The value after `number_of_clumps` is missing. A word that waits for a number may not stand alone. The number itself is lost, so 100 is my choice and not my knowledge.
- Commands are written in small letters only. `Set_scale_by_size` is not the same word as `set_scale_by_size`, so the game does not know it.

Here is the whole map, from its first line to its last:

> *[Map of 3,916 characters, whole in the lesson itself.]*

I changed nothing else. I have read it, not played it.

---

### 29

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> <OBJECTS_GENERATION>
> /* =================================================================================================== */
> /* inconsistent lowlands */
>
> create_object LOWLAND_FORAGE {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 3
>   group_variance 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> create_object GOLD {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects 3
>   group_variance 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
>
> create_object LOWLAND_SHEEP {
>   number_of_groups 2
>   set_scaling_to_map_size
>   number_of_objects rnd(1, 3)
>   group_variance 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 15
>   terrain_to_place_on LOW_MAP_BASE_TERRAIN
> }
> ```

**Vitruvius:** Wrong:

```rms
number_of_objects rnd(1, 3)
```

Right:

```rms
number_of_objects rnd(1,3)
```

The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

---

### 30

> **They ask:** I want 1 to 3 of these by lot, and it does not work.
>
> > *[Map of 4,057 characters, whole in the lesson itself.]*

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Put this in its place:

```rms
create_object SHEEP /* secondary */
{
     number_of_objects rnd(1,3)
  number_of_groups 5
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    12
     max_distance_to_players    18
}
```

Everything else may stay as it is. Generate the map and see.

---

### 31

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <OBJECTS_GENERATION>
> /* =========================== LARGE */
> if LARGE_MAP
>
>   if INFINITE_RESOURCES
>   else
>
> create_object GOLD
> {
>   number_of_objects          5
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 20
> }
>
> create_object GOLD
> {
>   number_of_objects          5
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 21
> }
>
> create_object STONE
> {
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 23
> }
>
> create_object STONE
> {
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 24
> }
>
>   endif
> endif
>
> /* ====================== HUGE */
> if HUGE_MAP
>
>   if INFINITE_RESOURCES
>   else
>
> create_object GOLD
> {
>   number_of_objects          5
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 20
> }
>
> create_object GOLD
> {
>   number_of_objects          5
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 21
>
> create_object GOLD
> {
>   number_of_objects          5
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 22
> }
>
> create_object STONE
> {
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 23
> }
>
> create_object STONE
> {
>   number_of_objects          6
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   place_on_specific_land_id 24
> }
>
>   endif
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object STONE
{
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 23
}
```

**2.** The block of `create_object GOLD` is opened and never closed: its `}` is missing. What follows is then read as if it still belonged to that block.

```rms
create_object GOLD
{
  number_of_objects          5
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  place_on_specific_land_id 21
}
```

Everything else may stay as it is. Generate the map and see.

---

### 32

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <OBJECTS_GENERATION>
> if LR_BORDERDISPUTE
>
> if TINY_MAP
> create_object BOAR
> {
>      number_of_objects 4
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if SMALL_MAP
> create_object BOAR
> {
>      number_of_objects 6
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if MEDIUM_MAP
> create_object BOAR
> {
>      number_of_objects 8
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if LARGE_MAP
> create_object BOAR
> {
>      number_of_objects 12
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if HUGE_MAP
> create_object BOAR
> {
>      number_of_objects 16
>      set_gaia_object_only
> terrain_to_place_on LEAVES
> }
> endif
> if GIGANTIC_MAP
> create_object BOAR
> {
>      number_of_objects 16
>      set_gaia_object_only
> terrain_o_place_on LEAVES
> }
> endif
>
> endif
>
> create_object OAKTREE
> {
>   number_of_objects 2
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 5
>   min_distance_group_placement 2
> }
>
> create_object OAKTREE
> {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** In `create_object BOAR` the word `terrain_o_place_on` is misspelt. It should be `terrain_to_place_on`. There is no error message for this, so the line simply does nothing.

So it should stand:

```rms
create_object BOAR
{
     number_of_objects 16
     set_gaia_object_only
terrain_to_place_on LEAVES
}
```

Nothing else here troubles me. Try it in the game.

---

### 33

> **They ask:** Does this hold together?
>
> ```rms
> <ELEVATION_GENERATION>
> create_elevation 4
> {
>   base_terrain DESERT
>   number_of_tiles 100000
>   spacing 2
> }
>
> <TERRAIN_GENERATION>
> create_terrain GRASS
> {
>   base_terrain DIRT
>   land_percent 100
>   spacing_to_other_terrain_types 8
> }
> create_terrain BAMBOO
> {
>   base_terrain GRASS
>   land_percent 5
>   number_of_clumps 16
>   set_scale_by_groups
>   set_avoid_player_start_areas
> }
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 7
>   number_of_clumps 16
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> create_terrain DIRT
> {
>   base_terrain GRASS
>   land_percent 10
>   number_of_clumps 24
>   set_scale_by_groups
> }
> create_terrain BEACH
> {
>   base_terrain DESERT
>   land_percent 100
>   height_limits 4 4
> }
> create_terrain PALM_DESERT
> {
>   base_terrain BEACH
>   land_percent 1
>   number_of_clumps 32
>   set_scale_by_groups
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 7 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 34

> **They ask:** Debug this piece of a random map script.
>
> > *[Map of 4,513 characters, whole in the lesson itself.]*

**Vitruvius:** `else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

Put this in its place:

```rms
create_land
{
  terrain_type BEACH_TERRAIN
  land_percent 100
  base_size 4

  if MAPSIZE_MINI
    top_border 4
    left_border 4
    right_border 5
    bottom_border 5
  elseif MAPSIZE_TINY
    top_border 4
    left_border 4
    right_border 5
    bottom_border 5
  elseif MAPSIZE_SMALL
    top_border 4
    left_border 4
    right_border 5
    bottom_border 5
  elseif MAPSIZE_MEDIUM
    top_border 3
    left_border 3
    right_border 4
    bottom_border 4
  elseif MAPSIZE_NORMAL
    top_border 3
    left_border 3
    right_border 3
    bottom_border 3
  elseif MAPSIZE_LARGE
    top_border 3
    left_border 3
    right_border 3
    bottom_border 3
  elseif MAPSIZE_HUGE
    top_border 3
    left_border 3
    right_border 3
    bottom_border 3
  elseif MAPSIZE_GIANT
    top_border 3
    left_border 3
    right_border 3
    bottom_border 3
  elseif MAPSIZE_MASSIVE
    top_border 3
    left_border 3
    right_border 3
    bottom_border 3
  elseif MAPSIZE_ENORMOUS
    top_border 2
    left_border 2
    right_border 2
    bottom_border 2
  elseif MAPSIZE_COLOSSAL
    top_border 2
    left_border 2
    right_border 2
    bottom_border 2
  elseif MAPSIZE_INCREDIBLE
    top_border 2
    left_border 2
    right_border 2
    bottom_border 2
  elseif MAPSIZE_MONSTROUS
    top_border 2
    left_border 2
    right_border 2
    bottom_border 2
  elseif MAPSIZE_LUDICROUS
    top_border 2
    left_border 2
    right_border 2
    bottom_border 2
  endif

  land_position 50 50
  land_id 420
}
```

The rest is in order. I take for granted that `TREE_BAMBOO`, `TREE_JUNGLE`, `TREE_OAK_FOREST`, `OUTSIDE_TERRAIN`, `BEACH_TERRAIN` are defined in a part you did not send.

---

### 35

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
>    number_of_groups 2
>    number_of_objects 2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    14
>    max_distance_to_players    24
> }
>
> create_object DEER
> {
>   number_of_objects          4
>   group_variance             1
>   group_placement_radius     3
>   set_loose grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    14
>   max_distance_to_players    30
> }
>
> create_object BOAR
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
>
> create_object BOAR
> {
>   number_of_objects          1
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    16
>   max_distance_to_players    22
> }
> ```

**Vitruvius:** Wrong:

```rms
set_loose grouping
```

Right:

```rms
set_loose_grouping
```

`set_loose grouping` must be one word: `set_loose_grouping`. Cut in two, it is no command, and the setting is lost.

---

### 36

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <LAND_GENERATION>
> if TINY_MAP
> create_land
> {
>   terrain_type                     WAER
>   land_percent                     100
>   base_size                        3
>   border_fuzziness                 100
>   land_id                          21
>   right_border                      18
>   left_border                      18
>   top_border                      18
>   bottom_border                     18
>   other_zone_avoidance_distance    1
> zone 61
> }
> endif
>
> if SMALL_MAP
> create_land
> {
>   terrain_type                     WATER
>   land_percent                     100
>   base_size                        7
>   border_fuzziness                 100
>   land_id                          21
>   right_border                      18
>   left_border                      18
>   top_border                      18
>   bottom_border                     18
>   other_zone_avoidance_distance    1
> zone 61
> }
> }
> endif
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `WAER` is a slip for `WATER`. Names must be right to the last letter, and the game gives no warning.

```rms
create_land
{
  terrain_type                     WATER
  land_percent                     100
  base_size                        3
  border_fuzziness                 100
  land_id                          21
  right_border                      18
  left_border                      18
  top_border                      18
  bottom_border                     18
  other_zone_avoidance_distance    1
zone 61
}
```

**2.** Count the braces at `create_land`: one is opened and two are closed.

```rms
create_land
{
  terrain_type                     WATER
  land_percent                     100
  base_size                        7
  border_fuzziness                 100
  land_id                          21
  right_border                      18
  left_border                      18
  top_border                      18
  bottom_border                     18
  other_zone_avoidance_distance    1
zone 61
}
```

The rest of the piece is sound. The game has the last word.

---

### 37

> **They ask:** This is out of a real map, and I spoiled it. Find out how.
>
> > *[Map of 3,177 characters, whole in the lesson itself.]*

**Vitruvius:** Between `/*` and the first word a space is missing. Without it this is no remark to the game.

Put this in its place:

```rms
/* extra stone */
```

I found nothing else wrong in what you sent. I take for granted that `STRAGGLER_A`, `STRAGGLER_B`, `FALCON` are defined in a part you did not send.

---

### 38

> **They ask:** Please find the mistake.
>
> ```rms
> <LAND_GENERATION>
> base_terrain WATER
>
> create_player_lands
> {
>   terrain_type                     GRASS3
>   land_percent                     95
>   number_of_tiles 200
>   set_zone_randomly
>   base_size                        13
>   other_zone_avoidance_distance    6
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   30
>   number_of_clumps               30
>   set_avoid_player_start_areas
> }
>
> create_terrain JUNGLE
> {
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   1
>   number_of_clumps               20
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_player_lands` has both. Keep one. I kept the percentage, for that grows with the size of the map.

Put this in its place:

```rms
create_player_lands
{
  terrain_type                     GRASS3
  land_percent                     95
  set_zone_randomly
  base_size                        13
  other_zone_avoidance_distance    6
}
```

The rest of the piece is sound. The game has the last word.

---

### 39

> **They ask:** I made a mess of this. What must I change?
>
> ```rms
> <OBJECTS_GENERATION>
> /* extra stone */
> create_object STONE
> {
>     number_of_groups 9320
>   if TINY_MAP      number_of_objects 2
>   elseif SMALL_MAP  number_of_objects 3
>   elseif MEDIUM_MAP  number_of_objects 3
>   elseif LARGE_MAP  number_of_objects 4
>   else        number_of_objects 4
>   endif
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>     min_distance_to_players 36
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 56
>   avoid_forest_zone 1
> }
>
> /* extra berries */
> create_object BERRY_TYPE
> {
>     number_of_groups 9320
>     number_of_objects 5
>   group_variance 1
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
>   min_distance_to_players 40
>   set_circular_placement
>   min_distance_group_placement 4
>     temp_min_distance_group_placement 70
>   avoid_forest_zone 1
> }
>
> /* scattered stragglers
> create_object STRAGGLER_A
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
> }
> avoid_forest_zone 1
> create_object STRAGGLER_B
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
> create_object STRAGGLER_C
> {
>   number_of_objects 8
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 8
>   set_circular_placement
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 12
>   avoid_forest_zone 1
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* scattered stragglers */
```

**2.** `avoid_forest_zone 1` stands below the `}` of `create_object STRAGGLER_A`, outside every block, and there it means nothing. It belongs inside.

```rms
create_object STRAGGLER_A
{
  number_of_objects 8
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
}
```

The rest is in order. I take for granted that `BERRY_TYPE`, `STRAGGLER_A`, `STRAGGLER_B`, `STRAGGLER_C` are defined in a part you did not send.

---

### 40

> **They ask:** The STONE near each town is missing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_scaling_to_map_size
>   min_distance_to_players 64
>   max_distance_to_players 65
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 65
>   max_distance_to_players 66
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 66
>   max_distance_to_players 67
>   set_circular_placement
>   resource_delta -25
> }
> create_object GOLD
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 67
>   max_distance_to_players 68
>   set_circular_placement
>   resource_delta -700
> }
> create_object STONE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 68
>   max_distance_to_players 69
>   set_circular_placement
>   resource_delta -250
> }
> create_object REED_TREE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 69
>   max_distance_to_players 70
>   set_circular_placement
>   resource_delta 50
> }
> create_object FORAGE
> {
>   number_of_objects 9320
>   set_place_for_every_player
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players 70
>   max_distance_to_players 71
>   set_circular_placement
>   resource_delta -25
> }
> ```

**Vitruvius:** For things that belong to nobody, such as STONE, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

Put this in its place:

```rms
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 64
  max_distance_to_players 65
  set_circular_placement
  resource_delta -250
}
```

I found nothing else wrong in what you sent. I take for granted that `REED_TREE` is defined in a part you did not send.

---

### 41

> **They ask:** Look at my numbers, please. Is one impossible?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_CRACKED { base_terrain DLC_QUICKSAND number_of_tiles 300 terrain_mask 1 spacing_to_other_terrain_types 1 set_flat_terrain_only }
> create_terrain DLC_NEWSHALLOW { base_layer DLC_CRACKED land_percent 100 terrain_mask 1 }
> create_terrain SHALLOW { base_layer DLC_NEWSHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 1 }
> create_terrain WATER_GREEN { base_layer SHALLOW land_percent 1000 terrain_mask 1 spacing_to_other_terrain_types 2 }
>
> create_terrain DLC_CRACKED { base_terrain DLC_QUICKSAND number_of_tiles 300 terrain_mask 1 spacing_to_other_terrain_types 1 set_flat_terrain_only }
> create_terrain DLC_NEWSHALLOW { base_layer DLC_CRACKED land_percent 100 terrain_mask 1 }
> create_terrain SHALLOW { base_layer DLC_NEWSHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 1 }
> create_terrain WATER_GREEN { base_layer SHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 2 }
>
> /* remove anything not in the depression */
> create_terrain DESERT { base_terrain DLC_QUICKSAND land_percent 100 number_of_clumps 9320 height_limits 1 1 }
>
> /* terrain mixing on the player lands and on the outside */
> create_terrain DLC_SAVANNAH { base_terrain DESERT land_percent 10 number_of_clumps 9320 terrain_mask 2 }
>
> create_terrain DLC_CRACKED { base_terrain DIRT land_percent 100 number_of_clumps 9320 terrain_mask 1 spacing_to_other_terrain_types 1 set_flat_terrain_only }
>
> create_terrain DLC_BEACH4 { base_terrain DESERT land_percent 10 number_of_clumps 9320 terrain_mask 1 }
>
> create_terrain DLC_DESERTGRAVEL { base_terrain DESERT land_percent 10 number_of_clumps 9320 terrain_mask 2 }
>
> create_terrain MUD { base_terrain DESERT land_percent 10 number_of_clumps 9320 terrain_mask 2 }
> ```

**Vitruvius:** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

Mended:

```rms
create_terrain WATER_GREEN { base_layer SHALLOW land_percent 100 terrain_mask 1 spacing_to_other_terrain_types 2 }
```

I found nothing else wrong in what you sent. I take for granted that `MUD` is defined in a part you did not send.

---

### 42

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> // PRIMARY FOREST
>
> if DESERT_MAP
>   create_terrain PALM_DESERT
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> else
> create_terrain FOREST
> {
>   terrain_to_place_on GRASS
>   base_terrain                   GRASS3
>   spacing_to_other_terrain_types 5
>   land_percent                   12
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
>
> /* PRIMARY PATCH */
>
> if DESERT_MAP
>    create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               16
>   spacing_to_other_terrain_types 0
>   land_percent                   20
>   set_scale_by_size
> }
> else
> create_terrain DIRT
> {
>   base_terrain                   GRASS3
>   number_of_clumps               26
>   spacing_to_other_terrain_types 1
>   land_percent                   9
>   set_scale_by_size
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* PRIMARY FOREST */
```

**2.** A `}` has been lost at the end of `create_terrain PALM_DESERT`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**3.** In `create_terrain FOREST` stands `terrain_to_place_on GRASS`, a word for `create_object`. `create_terrain` does not know it.

```rms
create_terrain FOREST
{
  base_terrain                   GRASS3
  spacing_to_other_terrain_types 5
  land_percent                   12
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

**4.** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
if DESERT_MAP
   create_terrain DESERT
{
  base_terrain                   DIRT
  number_of_clumps               16
  spacing_to_other_terrain_types 0
  land_percent                   20
  set_scale_by_size
}
else
create_terrain DIRT
{
  base_terrain                   GRASS3
  number_of_clumps               26
  spacing_to_other_terrain_types 1
  land_percent                   9
  set_scale_by_size
}
endif
```

I have read it, not played it: generate it once and look.

---

### 43

> **They ask:** Can you mend this?
>
> ```rms
> <OBJECTS_GENERATION>
> #const HERDABLE_B 1245
> #const KERICEK 59
>
> #define GNR_GIVEHERD_A
> #define GNR_GIVEHERD_B
> #define GNR_HERD4CLASSIC_A
> #define GNR_HERD23_B
> #define GNR_HERDBDIST_CL
> #define GNR_4KER
>
> #define GNR_STARTINGGOLD
> #define GNR_STARTINGSTONE
>
> #define GNR_STARTGOLD444M
> #define GNR_STARTSTONE33M
> #define GNR_SPLITSTARTGOLDS
> #define GNR_SPLITSTARTSTONES
>
> #const STRAGGLER 349
> #define GNR_HOMESTRAGGLE
>
> #include_drs GeneratingObjects.inc
>
> if BATTLE_ROYALE
> elseif EMPIRE_WARS
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object BOAR
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    26
>    find_closest
>    avoid_actor_area 6157
>    min_distance_group_placement 7
>
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> }
>
> create_object BOAR
> {
>   number_of_objects          1
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>    min_distance_to_players    10
>    max_distance_to_players    26
>    find_closest
>    avoid_actor_area 6157
>    min_distance_group_placement 7
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> }
>
> endif
>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object DLC_IBEX
> {
>   number_of_objects          6
>   number_of_groups 1
>   group_placement_radius     4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
> start random
> percent_chance 50
>    min_distance_to_players    14
>    max_distance_to_players    30
>    avoid_actor_area 6159
> percent_chance 50
>    min_distance_to_players    18
>    max_distance_to_players    30
>    avoid_actor_area 6161
> end_random
>   find_closest
>   temp_min_distance_group_placement  6
> if SNOW_ON
> terrain_to_place_on SNOW
> elseif SNOW_OFF
> terrain_to_place_on DLC_DRYGRASS
> endif
> }
>
> endif
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Put this in its place:

```rms
create_object DLC_IBEX
{
  number_of_objects          6
  number_of_groups 1
  group_placement_radius     4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
start_random
percent_chance 50
   min_distance_to_players    14
   max_distance_to_players    30
   avoid_actor_area 6159
percent_chance 50
   min_distance_to_players    18
   max_distance_to_players    30
   avoid_actor_area 6161
end_random
  find_closest
  temp_min_distance_group_placement  6
if SNOW_ON
terrain_to_place_on SNOW
elseif SNOW_OFF
terrain_to_place_on DLC_DRYGRASS
endif
}
```

Everything else may stay as it is. Generate the map and see.

---

### 44

> **They ask:** Is anything wrong here?
>
> ```rms
> <LAND_GENERATION>
> create_land {
>   terrain_type WATER
>   land_percent 1
>   zone 3
>   other_zone_avoidance_distance 10
>   land_id 3
> }
> create_land {
>   terrain_type WATER
>   land_percent 1
>   zone 4
>   other_zone_avoidance_distance 10
>   land_id 4
> }
> create_land {
>   terrain_type WATER
>   land_percent 1
>   zone 5
>   other_zone_avoidance_distance 10
>   land_id 5
> }
> if TINY_MAP
> elseif SMALL_MAP
> else
>   create_land {
>     terrain_type WATER
>     land_percent 1
>     zone 6
>     other_zone_avoidance_distance 10
>     land_id 6
>   }
> endif
> if TINY_MAP
> elseif SMALL_MAP
> elseif MEDIUM_MAP
> elseif LARGE_MAP
> else
>   create_land {
>     terrain_type WATER
>     land_percent 1
>     zone 7
>     other_zone_avoidance_distance 10
>     land_id 7
>   }
> endif
> if LUDIKRIS_MAP
>   create_land {
>     terrain_type WATER
>     land_percent 1
>     zone 8
>     other_zone_avoidance_distance 10
>     land_id 8
>   }
>     create_land {
>     terrain_type WATER
>     land_percent 1
>     zone 9
>     other_zone_avoidance_distance 10
>     land_id 9
>   }
> endif
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 3 {
>   base_terrain LAND_A1
>   base_layer HILL_A
>   if TINY_MAP number_of_tiles 2000
>   elseif SMALL_MAP number_of_tiles 3000
>   elseif MEDIUM_MAP number_of_tiles 4000
>   elseif LARGE_MAP number_of_tiles 5712
>   elseif HUGE_MAP number_of_tiles 6854
>   elseif GIGANTIC_MAP number_of_tiles 8282
>   elseif LUDIKRIS_MAP number_of_tiles 32844
>   endif
>   number_of_clumps 12
>   set_scale_by_groups
>   enable_balanced_elevation
> }
> ```

**Vitruvius:** Nothing is broken here: every one of the 8 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `LAND_A1`, `HILL_A` are defined in a part you did not send. Leave it as it is. If something looks odd in the game, tell me what you see and show me the rest.

---

[Next page](wounds_v1_02.md)
