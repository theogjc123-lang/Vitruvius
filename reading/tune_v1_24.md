# For the next class: small wishes about a real map, number by number, page 24 of 30

### 504

> **They ask:** Every player should have 3 deer here, not 4. The wolves eat my villagers in the first minute. Keep them away from the towns. The relics must lie at least 30 tiles from every town.
>
> > *[Map of 5,802 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object DEER`:** `number_of_objects` was 4 and is now 3. `set_place_for_every_player` gives it to all alike, so the game stays fair.
- **`create_object WOLF`:** `min_distance_to_players` was 40 and is now 55. They begin that far away; they may still walk nearer. The number is my choice; change it as you like.
- **`create_object RELIC`:** `min_distance_to_players` was 22 and is now 30. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play.

**1.** This goes out:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 24
}
```

and this comes in:

```rms
create_object DEER
{
number_of_objects 3
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 24
}
```

**2.** This goes out:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 40
}
```

and this comes in:

```rms
create_object WOLF
{
number_of_groups 2
number_of_objects 1
set_loose_grouping
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 10
min_distance_to_players 55
}
```

**3.** This goes out:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 22
min_distance_group_placement 5
temp_min_distance_group_placement 15
terrain_to_place_on ICE
}
```

and this comes in:

```rms
create_object RELIC
{
number_of_objects 5
min_distance_to_players 30
min_distance_group_placement 5
temp_min_distance_group_placement 15
terrain_to_place_on ICE
}
```

All else stays as it was. I have read it, not played it.

---

### 505

> **They ask:** Give the lands of the players 26 percent of the map, not 20. The relics lie too near the towns. Push them out.
>
> > *[Map of 12,247 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_player_lands`:** `land_percent` was 20 and is now 26. That is for all players together: with eight, each has an eighth of it.
- **`create_object RELIC`:** `min_distance_to_players` was 25 and is now 33. It is measured from the middle of each player's land. On a small map, too great a distance leaves no room and relics go missing, so count them on the smallest size you play. The number is my choice; change it as you like.

**1.** This goes out:

```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 20
  base_size 12
  zone 10
  border_fuzziness 100
}
```

and this comes in:

```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 26
  base_size 12
  zone 10
  border_fuzziness 100
}
```

**2.** This goes out:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

and this comes in:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     33
   temp_min_distance_group_placement 20
}
```

All else stays as it was. I have read it, not played it.

---

### 506

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this stone should hold 300 more. I want 3 relics instead of 5.
>
> The script has 25,046 characters in 969 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-487 <LAND_GENERATION>: 19 blocks, 2 `if`
> 488-512 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 513-615 <TERRAIN_GENERATION>: 45 blocks, 0 `if`
> 616-671 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 672-969 <OBJECTS_GENERATION>: 26 blocks, 1 `if`
>   675-679 create_object DLC_DRAGONTREE
>   682-685 create_object TOWN_CENTER for every player
>   687-693 create_object VILLAGER for every player
>   695-701 create_object SCOUT for every player
>   703-711 if REGICIDE: KING
>   714-727 create_object DLC_ORANGEBUSH for every player
>   730-747 create_object GOLD for every player
>   750-767 create_object GOLD for every player
>   770-783 create_object STONE for every player
>   785-795 create_object BOAR for every player
>   797-807 create_object SHEEP for every player
>   808-820 create_object SHEEP for every player
>   822-836 create_object DLC_IBEX for every player
>   838-846 create_object DLC_DEADTREE for every player
>   850-861 create_object STONE
>   863-871 create_object STONE
>   873-883 create_object GOLD
>   885-891 create_object RELIC
>   893-903 create_object GOLD
>   905-910 create_object DLC_BEAR
>   912-918 create_object DEER
>   921-929 create_object OLIVE_TREE
>   930-938 create_object CYPRESS_TREE
>   939-947 create_object ITALIAN_PINETREE
>   949-952 create_object DLC_STORK
>   957-962 create_object DLC_BOXTURTLE
>   963-969 create_object FISH_PERCH
>
> Names that exist: ASSIGN_LAND_9, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_8, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Lines 770 to 783:
> ```rms
> create_object STONE {
>   number_of_objects 2
>   group_placement_radius 2
>   number_of_groups 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   set_circular_placement
>   find_closest
>   min_distance_group_placement 3
>   max_distance_to_other_zones 3
>   avoid_forest_zone 2
> }
> ```
>
> Lines 885 to 891:
> ```rms
> create_object RELIC {
>   number_of_objects 5
>   max_distance_to_other_zones 1
>   min_distance_group_placement 1
>   temp_min_distance_group_placement 10
>   layer_to_place_on BEACH_BUILDABLE
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object STONE`:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object RELIC`:** `number_of_objects` was 5 and is now 3.

Instead of lines 770 to 783:
```rms
create_object STONE {
  number_of_objects 2
  group_placement_radius 2
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  set_circular_placement
  find_closest
  min_distance_group_placement 3
  max_distance_to_other_zones 3
  avoid_forest_zone 2
  resource_delta 300
}
```

Instead of lines 885 to 891:
```rms
create_object RELIC {
  number_of_objects 3
  max_distance_to_other_zones 1
  min_distance_group_placement 1
  temp_min_distance_group_placement 10
  layer_to_place_on BEACH_BUILDABLE
}
```

---

### 507

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `BASE_FOREST` should stand in 24 pieces, not 12.
>
> The script has 240,796 characters in 8,983 lines. What stands where:
> 1-1912 before the first section: 0 blocks, 75 `if`
> 1913-2250 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2251-2689 <LAND_GENERATION>: 39 blocks, 3 `if`
> 2690-2749 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2750-5180 <TERRAIN_GENERATION>: 215 blocks, 21 `if`
>   2751-2767 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2769-2775 create_terrain ROCK_TERRAIN
>   2777-2784 create_terrain ROCK_TERRAIN
>   2786-2792 create_terrain SPAWN_TERRAIN
>   2794-2800 create_terrain WALL_TERRAIN_BLEND
>   2802-2811 create_terrain BASE_FOREST
>   2813-2819 create_terrain BASE_FOREST_VARIATION_A
>   2821-2827 create_terrain FALLEN_FOREST
>   2829-2835 create_terrain BASE_FOREST_VARIATION_B
>   2837-2857 if DEATH_MATCH / else: STRAGGLER_FOREST, STRAGGLER_FOREST_VARIATION
>   2859 #define INDEPENDENT_FOREST
>   2864 if SECURE_FOREST
>     2865-2909 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     2911-2944 if INDEPENDENT_FOREST / else
>     2946-2961 if ONE_GENERATION: REPLACE_A
>     2963-2978 if TWO_GENERATION: REPLACE_B
>     2980-2995 if THREE_GENERATION: REPLACE_C
>     2997-3012 if FOUR_GENERATION: REPLACE_D
>     3014-3029 if FIVE_GENERATION: REPLACE_E
>     3031-3046 if SIX_GENERATION: REPLACE_F
>     3048-3063 if SEVEN_GENERATION: REPLACE_G
>     3065-3080 if EIGHT_GENERATION: REPLACE_H
>     3082-3088 create_terrain ORIGIN_PLACEHOLDER
>     3090-3096 create_terrain ORIGIN_PLACEHOLDER
>     3098-3104 create_terrain ORIGIN_PLACEHOLDER
>     3106-3112 create_terrain ORIGIN_PLACEHOLDER
>     3114-3120 create_terrain ORIGIN_PLACEHOLDER
>     3122-3128 create_terrain ORIGIN_PLACEHOLDER
>     3130-3136 create_terrain ORIGIN_PLACEHOLDER
>     3138-3144 create_terrain ORIGIN_PLACEHOLDER
>     3146-3152 create_terrain ORIGIN_PLACEHOLDER
>     3154-3160 create_terrain ORIGIN_PLACEHOLDER
>     3162-3168 create_terrain ORIGIN_PLACEHOLDER
>     3170-3176 create_terrain ORIGIN_PLACEHOLDER
>     3178-3184 create_terrain ORIGIN_PLACEHOLDER
>     3186-3192 create_terrain ORIGIN_PLACEHOLDER
>     3194-3200 create_terrain ORIGIN_PLACEHOLDER
>     3202-3208 create_terrain ORIGIN_PLACEHOLDER
>     3210-3216 create_terrain ORIGIN_PLACEHOLDER
>     3218-3224 create_terrain ORIGIN_PLACEHOLDER
>     3226-3232 create_terrain ORIGIN_PLACEHOLDER
>     3234-3240 create_terrain ORIGIN_PLACEHOLDER
>     3242-3248 create_terrain ORIGIN_PLACEHOLDER
>     3250-3256 create_terrain ORIGIN_PLACEHOLDER
>     3258-3264 create_terrain ORIGIN_PLACEHOLDER
>   ... more ...
> 5181-5191 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 5192-8983 <OBJECTS_GENERATION>: 145 blocks, 46 `if`
>
> Names that exist: AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, INVALID_FOREST, VALID_FOREST.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 510 (FLAME_A), 514 (PLANT_DEAD), 101 (RELIC).
>
> Lines 2802 to 2811:
> ```rms
>   create_terrain BASE_FOREST
>   {
>     base_terrain BASE_TERRAIN
>     land_percent 12
>     number_of_clumps 12
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     height_limits 0 1
>     spacing_to_other_terrain_types 4
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 12 and is now 24. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 2802 to 2811:
```rms
  create_terrain BASE_FOREST
  {
    base_terrain BASE_TERRAIN
    land_percent 12
    number_of_clumps 24
    set_scale_by_groups
    set_avoid_player_start_areas
    height_limits 0 1
    spacing_to_other_terrain_types 4
  }
```

---

### 508

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 13 percent of the map, not 10.
>
> The script has 15,860 characters in 699 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-19 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 20-50 <LAND_GENERATION>: 2 blocks, 0 `if`
>   22 base_terrain GRASS
>   24-35 create_player_lands
>   38-48 create_land
> 51-211 <TERRAIN_GENERATION>: 23 blocks, 0 `if`
> 212-269 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 270-699 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>
> Names that exist: UNDERBRUSH_LEAVES = 71, UNDERBRUSH_JUNGLE = 77, GRASS_JUNGLE = 83, GRAVEL_DESERT = 102, GRAVEL_DRY = 70, GRAVEL_WET = 81, BEACH_WET = 80, BEACH_DRY = 79, GRASS_CLIFFS = 16.
>
> Lines 24 to 35:
> ```rms
> create_player_lands {
>   terrain_type GRASS_CLIFFS
>   land_percent 10
>   base_size 8
>   top_border 10
>   right_border 10
>   left_border 10
>   bottom_border 10
>   border_fuzziness 2
>   circle_radius 41 0
>   zone 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 10 and is now 13. That is for all players together: with eight, each has an eighth of it.

Instead of lines 24 to 35:
```rms
create_player_lands {
  terrain_type GRASS_CLIFFS
  land_percent 13
  base_size 8
  top_border 10
  right_border 10
  left_border 10
  bottom_border 10
  border_fuzziness 2
  circle_radius 41 0
  zone 1
}
```

---

### 509

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `JUNGLE` should stand in 11 pieces, not 35.
>
> The script has 16,936 characters in 836 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-66 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   45-54 create_terrain WATER
>   56-65 create_terrain JUNGLE
> 67-79 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 80-836 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 56 to 65:
> ```rms
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 19
>   number_of_clumps 35
>   clumping_factor 15
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 35 and is now 11. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 56 to 65:
```rms
create_terrain JUNGLE
{
  base_terrain GRASS
  land_percent 19
  number_of_clumps 11
  clumping_factor 15
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 510

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `JUNGLE` from 12 to 18 percent.
>
> The script has 14,656 characters in 709 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-21 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 22-55 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
>   23-30 create_terrain BEACH
>   31-39 create_terrain JUNGLE
>   40-48 create_terrain WATER
>   48 #define STANDARD_RESOURCES
>   49-51 if TINY_MAP / SMALL_MAP
>   52 #define TEAM_RANDOM
> 56-709 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 31 to 39:
> ```rms
> create_terrain JUNGLE
> {
>   base_terrain GRASS
>   land_percent 12
>   number_of_clumps 24
>   set_scale_by_groups
>   set_avoid_player_start_areas
>   spacing_to_other_terrain_types 3
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 12 and is now 18. It is a share of the whole map, divided among the clumps, and only ground of `GRASS` can become wood.

Instead of lines 31 to 39:
```rms
create_terrain JUNGLE
{
  base_terrain GRASS
  land_percent 18
  number_of_clumps 24
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types 3
}
```

---

### 511

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want 10 to 13 cliffs.
>
> The script has 25,869 characters in 1,223 lines. What stands where:
> 4-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-60 <LAND_GENERATION>: 1 blocks, 0 `if`
> 61-309 <TERRAIN_GENERATION>: 6 blocks, 5 `if`
> 310-1107 <OBJECTS_GENERATION>: 35 blocks, 18 `if`
> 1108-1127 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1128-1141 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   1130 min_number_of_cliffs 3
>   1131 max_number_of_cliffs 5
>   1132 min_length_of_cliff 4
>   1133 max_length_of_cliff 8
>   1134 cliff_curliness 10
>   1135 min_distance_cliffs 3
>   1139 #const ICY_SHORE 37
>   1140 #const ROAD_SNOWY 38
> 1142-1223 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: ROAD_SNOWY = 38, ICY_SHORE = 37, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, FROZEN_MAP, ALPINE_MAP, DESERT_MAP, TEAMISLANDS.
>
> Lines 1130 to 1131:
> ```rms
> min_number_of_cliffs 3
> max_number_of_cliffs 5
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Now there are 10 to 13. The second number is 14 on purpose: **the greatest number is never reached**, so one writes one more than one wants. Cliffs do not grow with the map.

Instead of lines 1130 to 1131:
```rms
min_number_of_cliffs 10
max_number_of_cliffs 14
```

---

### 512

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Change `FOREST` from 14 to 21 percent.
>
> The script has 17,244 characters in 837 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-33 <LAND_GENERATION>: 1 blocks, 0 `if`
> 34-51 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
>   35-44 create_terrain FOREST
>   45-50 create_terrain MED_WATER
> 52-55 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 56-816 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
> 817-837 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 35 to 44:
> ```rms
> create_terrain FOREST
> {
> base_terrain GRASS2
> land_percent 14
> number_of_clumps 25
> clumping_factor 100
> spacing_to_other_terrain_types 5
> set_avoid_player_start_areas
> set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 14 and is now 21. It is a share of the whole map, divided among the clumps, and only ground of `GRASS2` can become wood.

Instead of lines 35 to 44:
```rms
create_terrain FOREST
{
base_terrain GRASS2
land_percent 21
number_of_clumps 25
clumping_factor 100
spacing_to_other_terrain_types 5
set_avoid_player_start_areas
set_scale_by_groups
}
```

---

### 513

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There are too many wolves.
>
> The script has 16,763 characters in 805 lines. What stands where:
> 1-9 before the first section: 0 blocks, 0 `if`
> 10-14 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 15-74 <LAND_GENERATION>: 2 blocks, 0 `if`
> 75-254 <TERRAIN_GENERATION>: 2 blocks, 5 `if`
> 255-779 <OBJECTS_GENERATION>: 28 blocks, 12 `if`
>   259-265 create_object TOWN_CENTER for every player
>   267-272 create_object VILLAGER for every player
>   274-280 create_object SCOUT for every player
>   282 if DESERT_MAP
>     283-291 create_object PALMTREE for every player
>     292-300 create_object PALMTREE for every player
>   301 elseif ALPINE_MAP
>     302-310 create_object PINETREE for every player
>     311-319 create_object PINETREE for every player
>   320 elseif ASIAN_MAP
>     321-329 create_object BAMBOO_TREE for every player
>     330-338 create_object PINETREE for every player
>   339 else
>     340-348 create_object OAKTREE for every player
>     349-357 create_object OAKTREE for every player
>   358 endif of DESERT_MAP
>   362-384 if REGICIDE: VILLAGER, KING, CASTLE
>   388-398 create_object FORAGE for every player
>   402-411 create_object GOLD for every player
>   415-424 create_object STONE for every player
>   428-436 create_object SHEEP for every player
>   438-446 create_object SHEEP for every player
>   448-458 create_object DEER for every player
>   460-464 create_object HAWK
>   466-490 if DESERT_MAP / ALPINE_MAP / else: PALMTREE, PINETREE, OAKTREE
>   492-544 if DESERT_MAP / ALPINE_MAP / else: DORADO, SNAPPER, SALMON, TUNA
>   546-552 create_object SHORE_FISH
>   554-562 create_object MARLIN1
>   564-572 create_object MARLIN2
>   577-583 create_object RELIC
>   585-593 create_object BOAR
>   595-602 create_object SHEEP
>   604-615 create_object GOLD
>   617-628 create_object STONE
>   630-641 create_object FORAGE
>   643-651 create_object WOLF
>   655-666 if LARGE_MAP: FORAGE
>   668-679 if HUGE_MAP: FORAGE
>   681-692 if GIGANTIC_MAP: FORAGE
>   694-706 if LARGE_MAP: GOLD
>   708-720 if HUGE_MAP: GOLD
>   722-734 if GIGANTIC_MAP: GOLD
>   736-748 if LARGE_MAP: STONE
>   750-762 if HUGE_MAP: STONE
>   764-776 if GIGANTIC_MAP: STONE
> 780-797 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 798-805 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: ALPINE_MAP, DESERT_MAP.
>
> Lines 643 to 651:
> ```rms
> create_object WOLF
> {
>   number_of_objects          2
>   set_gaia_object_only
>   set_scaling_to_player_number
>   min_distance_group_placement  6
>   min_distance_to_players    25
> place_on_specific_land_id     21
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 2 and is now 1. That is for one player: `set_scaling_to_player_number` multiplies it. The number is my choice; change it as you like.

Instead of lines 643 to 651:
```rms
create_object WOLF
{
  number_of_objects          1
  set_gaia_object_only
  set_scaling_to_player_number
  min_distance_group_placement  6
  min_distance_to_players    25
place_on_specific_land_id     21
}
```

---

### 514

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: `PINE_FOREST` should stand in 24 pieces, not 12.
>
> The script has 13,259 characters in 652 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-42 <LAND_GENERATION>: 3 blocks, 0 `if`
> 43-117 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
>   45-51 create_terrain MED_WATER
>   53-59 create_terrain DEEP_WATER
>   61-67 create_terrain DEEP_WATER
>   69-75 create_terrain MED_WATER
>   77-83 create_terrain WATER
>   85-93 create_terrain PINE_FOREST
>   95-102 create_terrain GRASS2
>   103-113 dice: 1 chances
>   114 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 118-652 <OBJECTS_GENERATION>: 29 blocks, 16 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 85 to 93:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 9
>   number_of_clumps 12
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 12 and is now 24. The trees stay about as many: the same ground is divided into more pieces, so each is smaller. `set_scale_by_groups` still multiplies the number on larger maps.

Instead of lines 85 to 93:
```rms
create_terrain PINE_FOREST
{
  base_terrain GRASS
  spacing_to_other_terrain_types 5
  land_percent 9
  number_of_clumps 24
  set_avoid_player_start_areas
  set_scale_by_groups
}
```

---

### 515

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have 5 berry bushes here, not 6.
>
> The script has 35,523 characters in 717 lines. What stands where:
> 1-14 before the first section: 0 blocks, 1 `if`
> 15-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 1 blocks, 2 `if`
> 47-371 <TERRAIN_GENERATION>: 217 blocks, 2 `if`
> 372-717 <OBJECTS_GENERATION>: 24 blocks, 2 `if`
>   374-377 create_object TOWN_CENTER for every player
>   379-385 create_object VILLAGER for every player
>   387-393 create_object SCOUT for every player
>   395-417 if REGICIDE: KING, VILLAGER, CASTLE
>   420-446 create_object RELIC
>   449-471 if DEATH_MATCH / DEFEND_WONDER / EMPIRE_WARS / else: OAKTREE
>   474-486 create_object FORAGE for every player
>   489-501 create_object GOLD for every player
>   504-517 create_object GOLD for every player
>   520-532 create_object STONE for every player
>   535-547 create_object STONE for every player
>   549-559 create_object SHEEP for every player
>   560-571 create_object SHEEP for every player
>   573-584 create_object DEER for every player
>   586-595 create_object BOAR for every player
>   597-616 create_object WOLF for every player
>   620-631 create_object FORAGE
>   634-645 create_object GOLD
>   648-659 create_object STONE
>   662-669 create_object SHEEP
>   670-679 create_object DEER
>   680-687 create_object BOAR
>   689-698 create_object WOLF
>   700-704 create_object SHORE_FISH
>   706-711 create_object FISH
>   714-717 create_object HAWK
>
> Names that exist: SPECIAL_CENTER, OAK_BUSH_FOREST = 20, UNDERBRUSH = 71, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> Lines 474 to 486:
> ```rms
> create_object FORAGE
> {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_objects` was 6 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair.

Instead of lines 474 to 486:
```rms
create_object FORAGE
{
  number_of_objects 5
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 10
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 1
}
```

---

### 516

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this stone should hold 300 more. Keep the relics 26 tiles apart.
>
> The script has 27,993 characters in 557 lines. What stands where:
> 1-97 before the first section: 0 blocks, 3 `if`
> 98-128 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 129-185 <LAND_GENERATION>: 1 blocks, 0 `if`
> 186-196 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 197-206 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 207-300 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 301-324 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 325-557 <OBJECTS_GENERATION>: 23 blocks, 1 `if`
>   327-331 create_object TOWN_CENTER for every player
>   333-338 create_object VILLAGER for every player
>   340-345 create_object SCOUT for every player
>   347-358 create_object STONE for every player
>   360-372 create_object GOLD for every player
>   374-382 create_object ROCK_1
>   384-394 create_object GOLD
>   396-406 create_object STONE
>   408-418 create_object RELIC for every player
>   420-430 create_object STRAGGLER for every player
>   432-436 create_object_group HERDABLES
>   437-447 create_object HERDABLES for every player
>   449-460 create_object KERICEK for every player
>   462-467 create_object MELKARYBA
>   468-473 create_object FISH_A
>   474-479 create_object FISH_B
>   481-491 create_object HUNTABLE
>   493-502 create_object LURABLE_A for every player
>   503-512 create_object LURABLE_B for every player
>   514-521 create_object PREDATOR_A
>   522-529 create_object PREDATOR_B
>   531-535 create_object BIRDS_A
>   536-540 create_object BIRDS_B
>   543-557 if REGICIDE: KING, CASTLE
>
> Names that exist: HERDABLES, ROCK_1 = 623, LENGTH = 80, PH_EXTENDEDSEASONS, PH_ASIAN_B, PH_ASIAN, PH_AFRICAN_E, PH_AFRICAN_B, PH_TROPHICALEAST, PH_TROPHICALSOUTH, PH_FROZEN, PH_AUTUMN_B, PH_AUTUMN, PH_AFRICAN, PH_DESERT, PH_MEDISOUTH.
>
> Actor areas that are taken: 69 (ROCK_1).
>
> Lines 347 to 358:
> ```rms
> create_object STONE
> {
>   number_of_objects           4    /* How many STONE tiles per group */
>   number_of_groups           2    /* How many groups of STONE per player */
>   set_tight_grouping              /* Grouping type set to tight for this STONE */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places STONE for each player land */
>   min_distance_to_players       8    /* Minimum distance of STONE generation from player origin */
>   max_distance_to_players       16    /* Maximum distance of STONE generation from player origin */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```
>
> Lines 408 to 418:
> ```rms
> create_object RELIC
> {
>   number_of_objects           2    /* Number of RELIC per-player */
>   set_gaia_object_only            /* Required for gaia objects placed per-player */
>   set_place_for_every_player          /* Places RELIC for each player land */
>   min_distance_to_players       16    /* Minimum distance of RELIC generation from land origin */
>   max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
>   temp_min_distance_group_placement   20    /* Avoid placement of this create_object type within 20 tiles */
>   avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
>   enable_tile_shuffling            /* Increases randomness of object positions */
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object STONE`:** `resource_delta 300` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object RELIC`:** `temp_min_distance_group_placement` was 20 and is now 26. It keeps the relics apart from each other, and troubles nothing that is placed later.

Instead of lines 347 to 358:
```rms
create_object STONE
{
  number_of_objects           4    /* How many STONE tiles per group */
  number_of_groups           2    /* How many groups of STONE per player */
  set_tight_grouping              /* Grouping type set to tight for this STONE */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places STONE for each player land */
  min_distance_to_players       8    /* Minimum distance of STONE generation from player origin */
  max_distance_to_players       16    /* Maximum distance of STONE generation from player origin */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped Resource */
  enable_tile_shuffling            /* Increases randomness of object positions */
  resource_delta 300
}
```

Instead of lines 408 to 418:
```rms
create_object RELIC
{
  number_of_objects           2    /* Number of RELIC per-player */
  set_gaia_object_only            /* Required for gaia objects placed per-player */
  set_place_for_every_player          /* Places RELIC for each player land */
  min_distance_to_players       16    /* Minimum distance of RELIC generation from land origin */
  max_distance_to_players       32    /* Maximum distance of RELIC generation from land origin */
  temp_min_distance_group_placement   26    /* Avoid placement of this create_object type within 20 tiles */
  avoid_forest_zone           2    /* Avoid FOREST tile to prevent trapped RELIC */
  enable_tile_shuffling            /* Increases randomness of object positions */
}
```

---

### 517

> **They ask:** The berry bushes should lie 16 to 18 tiles from the town. A few more deer for every player. Change the shore fishs from 100 to 200.
>
> > *[Map of 7,703 characters, whole in the lesson itself.]*

**Vitruvius:** - **`create_object FORAGE`:** the ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all.
- **`create_object DEER`:** `number_of_objects` was 4 and is now 5. `set_place_for_every_player` gives it to all alike, so the game stays fair. The number is my choice; change it as you like.
- **`create_object SHORE_FISH`:** `number_of_objects` was 100 and is now 200.

**1.** This goes out:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
```

and this comes in:

```rms
create_object FORAGE
{
  number_of_objects 6
  set_tight_grouping
  group_placement_radius 4
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 16
  max_distance_to_players 18
}
```

**2.** This goes out:

```rms
create_object DEER
{
  number_of_objects 4
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 30
}
```

and this comes in:

```rms
create_object DEER
{
  number_of_objects 5
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 30
}
```

**3.** This goes out:

```rms
create_object SHORE_FISH
{
  number_of_objects 100
  temp_min_distance_group_placement 5
}
```

and this comes in:

```rms
create_object SHORE_FISH
{
  number_of_objects 200
  temp_min_distance_group_placement 5
}
```

All else stays as it was. I have read it, not played it.

---

### 518

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each pile of this stone should hold 100 more. I want 11 relics instead of 8.
>
> The script has 26,408 characters in 964 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-108 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 109-203 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 204-964 <OBJECTS_GENERATION>: 41 blocks, 12 `if`
>   ... more ...
>     619 actor_area_to_place_in 11
>     620 place_on_forest_zone
>     621 actor_area 2
>     622 actor_area_radius 0
>     623 avoid_actor_area 2
>     624 }
>     625-627 if EQUALITY_C / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     628 {
>     629 set_place_for_every_player
>     630 actor_area_to_place_in 11
>     631 place_on_forest_zone
>     632 actor_area 2
>     633 actor_area_radius 0
>     634 avoid_actor_area 2
>     635 min_distance_group_placement 3
>     636 }
>     638-653 create_object HOUSE for every player
>   654 endif of EW_DARK
>   656 if EW_DARK
>   657 else
>     660-670 create_object SHEEP for every player
>     671-675 create_object SHEEP for every player
>     677-687 create_object BOAR for every player
>     690-712 create_object SHEEP for every player
>     713-735 create_object SHEEP for every player
>   737 endif of EW_DARK
>   740-753 create_object FORAGE for every player
>   756-771 create_object GOLD for every player
>   772-786 create_object GOLD for every player
>   789-802 create_object STONE for every player
>   804-831 create_object DEER for every player
>   833-848 create_object WOLF for every player
>   851-858 create_object DLC_DEADTREE for every player
>   860-871 create_object DLC_DEADTREE for every player
>   873-878 create_object DLC_DEADTREE
>   880-887 create_object GRAVE
>   889-896 create_object SKELETON
>   898-904 create_object RUINS
>   906-912 create_object RUINED_TEMPLE
>   914-919 create_object DLC_DEADTREE
>   921-928 create_object RELIC
>   930-939 create_object GOLD
>   941-950 create_object STONE
>   952-958 create_object DLC_ANIMALSKELETON
>   961-964 create_object DLC_VULTURE
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 6 (SHEEP), 10012 (GOLD).
>
> Lines 789 to 802:
> ```rms
> create_object STONE {
>   number_of_objects 2
>   number_of_groups 2
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   avoid_actor_area 1014
>   max_distance_to_players 18
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 8
>   max_distance_to_other_zones 6
>   avoid_forest_zone 2
> }
> ```
>
> Lines 921 to 928:
> ```rms
> create_object RELIC {
>   number_of_objects 8
>   set_gaia_object_only
>   terrain_to_place_on LEAVES
>   set_scaling_to_map_size
>   min_distance_group_placement 3
>   temp_min_distance_group_placement 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** - **`create_object STONE`:** `resource_delta 100` changes what each pile holds; the number of piles stays. Look at it in a real game, for a test from the scenario editor does not show it.
- **`create_object RELIC`:** `number_of_objects` was 8 and is now 11. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`.

Instead of lines 789 to 802:
```rms
create_object STONE {
  number_of_objects 2
  number_of_groups 2
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_actor_area 1014
  max_distance_to_players 18
  min_distance_group_placement 3
  temp_min_distance_group_placement 8
  max_distance_to_other_zones 6
  avoid_forest_zone 2
  resource_delta 100
}
```

Instead of lines 921 to 928:
```rms
create_object RELIC {
  number_of_objects 11
  set_gaia_object_only
  terrain_to_place_on LEAVES
  set_scaling_to_map_size
  min_distance_group_placement 3
  temp_min_distance_group_placement 15
}
```

---

### 519

> **They ask:** In what order should I tune a map that feels wrong?

**Vitruvius:** One number at a time, from large to small: first the lands, then the woods and hills, then the mines and the food, last the relics and beasts. Make ten maps after every change. If you turn three numbers at once and it gets better, you do not know which one helped.

---

### 520

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too much land of their own.
>
> The script has 18,209 characters in 904 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-37 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain GRASS
>   10-21 create_player_lands
>   23-35 create_land
> 38-150 <TERRAIN_GENERATION>: 12 blocks, 0 `if`
> 151-904 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 10 to 21:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 16
>   base_size 14
>   other_zone_avoidance_distance 16
>   left_border 17
>   top_border 17
>   right_border 17
>   bottom_border 17
>   clumping_factor 15
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 16 and is now 11. That is for all players together: with eight, each has an eighth of it. The number is my choice; change it as you like.

Instead of lines 10 to 21:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 11
  base_size 14
  other_zone_avoidance_distance 16
  left_border 17
  top_border 17
  right_border 17
  bottom_border 17
  clumping_factor 15
}
```

---

### 521

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The hills are too low.
>
> The script has 14,702 characters in 718 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-18 <LAND_GENERATION>: 1 blocks, 0 `if`
> 19-27 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   20-26 create_elevation 1
> 28-58 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
> 59-718 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 20 to 26:
> ```rms
> create_elevation 1
> {
>   base_terrain GRASS
>   number_of_tiles 1250
>   number_of_clumps 32
>   set_scale_by_groups
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The number behind `create_elevation` is the greatest height. It was 1 and is now 3. Hills on little ground cannot rise so high, so a few stay lower. The number is my choice; change it as you like.

Instead of lines 20 to 26:
```rms
create_elevation 3
{
  base_terrain GRASS
  number_of_tiles 1250
  number_of_clumps 32
  set_scale_by_groups
}
```

---

### 522

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 58 percent of the map, not 45.
>
> The script has 14,582 characters in 708 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-21 <LAND_GENERATION>: 1 blocks, 0 `if`
>   8 base_terrain BEACH
>   9-20 create_player_lands
> 22-23 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 24-51 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 52-708 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 9 to 20:
> ```rms
> create_player_lands
> {
>   terrain_type DESERT
>   land_percent 45
>   top_border 5
>   bottom_border 5
>   right_border 5
>   left_border 5
>   base_size 9
>   set_zone_by_team
>   other_zone_avoidance_distance 23
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 45 and is now 58. That is for all players together: with eight, each has an eighth of it.

Instead of lines 9 to 20:
```rms
create_player_lands
{
  terrain_type DESERT
  land_percent 58
  top_border 5
  bottom_border 5
  right_border 5
  left_border 5
  base_size 9
  set_zone_by_team
  other_zone_avoidance_distance 23
}
```

---

### 523

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want fewer but larger woods. Look at `SPAWN_FOREST`.
>
> The script has 27,315 characters in 1,102 lines. What stands where:
> 1-86 before the first section: 0 blocks, 2 `if`
> 87-105 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 106-514 <LAND_GENERATION>: 3 blocks, 9 `if`
> 515-533 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 534-539 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 540-795 <TERRAIN_GENERATION>: 54 blocks, 0 `if`
>   541 #include_drs includes/colour.inc
>   542 color_correction COLOUR_MOOD
>   544 create_terrain RESTRICTIVE_TERRAIN
>   545 create_terrain RESTRICTIVE_TERRAIN
>   546 create_terrain RESTRICTIVE_TERRAIN
>   547 create_terrain RESTRICTIVE_TERRAIN
>   548 create_terrain RESTRICTIVE_TERRAIN
>   549 create_terrain RESTRICTIVE_TERRAIN
>   550 create_terrain RESTRICTIVE_TERRAIN
>   551 create_terrain RESTRICTIVE_TERRAIN
>   552 create_terrain RESTRICTIVE_TERRAIN
>   553 create_terrain RESTRICTIVE_TERRAIN
>   554 create_terrain RESTRICTIVE_TERRAIN
>   555 create_terrain RESTRICTIVE_TERRAIN
>   556 create_terrain RESTRICTIVE_TERRAIN
>   557 create_terrain RESTRICTIVE_TERRAIN
>   558 create_terrain RESTRICTIVE_TERRAIN
>   559 create_terrain RESTRICTIVE_TERRAIN
>   561-568 create_terrain GLACIER_TERRAIN
>   570-579 create_terrain WATER_SHALLOW
>   581-590 create_terrain WATER_SHALLOW
>   592-598 create_terrain SPAWN_TERRAIN
>   600-608 create_terrain SPAWN_FOREST
>   610-616 create_terrain SPAWN_FOREST_VARIATION
>   618-626 create_terrain RESTRICTIVE_TERRAIN
>   628-635 create_terrain RESTRICTIVE_TERRAIN_BLEND
>   637-644 create_terrain RESTRICTIVE_TERRAIN
>   646-652 create_terrain WATER_SHALLOW
>   654-661 create_terrain WATER_MEDIUM
>   663-670 create_terrain PLACEHOLDER_TERRAIN_A
>   672-679 create_terrain WATER_SHALLOW
>   681-687 create_terrain WATER_MEDIUM
>   689-696 create_terrain PLACEHOLDER_TERRAIN_A
>   698-705 create_terrain WATER_SHALLOW
>   707-713 create_terrain WATER_MEDIUM
>   715-723 create_terrain SPAWN_BLEND_A
>   725-733 create_terrain SPAWN_BLEND_B
>   735-742 create_terrain ISLAND_TERRAIN_BLEND
>   744-750 create_terrain ISLAND_TERRAIN_BLEND
>   752-759 create_terrain SPAWN_TERRAIN
>   761 create_terrain WATER_SHALLOW
>   762 create_terrain WATER_SHALLOW
>   763 create_terrain WATER_SHALLOW
>   764 create_terrain WATER_SHALLOW
>   765 create_terrain WATER_SHALLOW
>   ... more ...
> 796-1102 <OBJECTS_GENERATION>: 6 blocks, 5 `if`
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_PLAYER, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_GROUPS = 1, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_DISTANCE = 16, STONE_PRIMARY, STONE_PRIMARY_DISTANCE = 12, GOLD_TERTIARY, GOLD_TERTIARY_DISTANCE = 18, GOLD_SECONDARY, GOLD_SECONDARY_DISTANCE = 14.
>
> Actor areas that are taken: 1010 (GOLD), 1020 (STONE), 1100 (PREDATOR_A), 1200 (PLACEHOLDER_WATER_TILE), 1201 (PLACEHOLDER_WATER_TILE).
>
> Lines 600 to 608:
> ```rms
>   create_terrain SPAWN_FOREST
>   {
>     base_terrain SPAWN_TERRAIN
>     land_percent 8
>     number_of_clumps 18
>     set_scale_by_groups
>     set_avoid_player_start_areas
>     spacing_to_other_terrain_types 2
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `number_of_clumps` was 18 and is now 6. The trees stay about as many: the same ground is divided into fewer, so each wood is larger. `set_scale_by_groups` still multiplies the number on larger maps. The number is my choice; change it as you like.

Instead of lines 600 to 608:
```rms
  create_terrain SPAWN_FOREST
  {
    base_terrain SPAWN_TERRAIN
    land_percent 8
    number_of_clumps 6
    set_scale_by_groups
    set_avoid_player_start_areas
    spacing_to_other_terrain_types 2
  }
```

---

### 524

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the lands of the players 20 percent of the map, not 10.
>
> The script has 17,505 characters in 896 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-81 <LAND_GENERATION>: 3 blocks, 0 `if`
>   46 base_terrain GRASS
>   48-56 create_player_lands
>   58-68 create_land
>   70-80 create_land
> 82-114 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 115-875 <OBJECTS_GENERATION>: 29 blocks, 18 `if`
> 876-896 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT, APPLESTERRIBLE, APPLESBAD.
>
> Lines 48 to 56:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS2
>   land_percent 10
>   base_size 8
>   border_fuzziness 10
>   set_zone_by_team
>   other_zone_avoidance_distance 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** `land_percent` was 10 and is now 20. That is for all players together: with eight, each has an eighth of it.

Instead of lines 48 to 56:
```rms
create_player_lands
{
  terrain_type GRASS2
  land_percent 20
  base_size 8
  border_fuzziness 10
  set_zone_by_team
  other_zone_avoidance_distance 1
}
```

---

### 525

> **They ask:** Fewer relics, please.
>
> > *[Map of 4,711 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 5 and is now 3. The number is my choice; change it as you like.

This goes out:

```rms
create_object RELIC
{
  number_of_objects 5
  terrain_to_place_on LAND
  temp_min_distance_group_placement 30
  max_distance_to_other_zones 5
}
```

and this comes in:

```rms
create_object RELIC
{
  number_of_objects 3
  terrain_to_place_on LAND
  temp_min_distance_group_placement 30
  max_distance_to_other_zones 5
}
```

All else stays as it was. I have read it, not played it.

---

### 526

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 12 to 16 tiles from the town.
>
> The script has 14,716 characters in 619 lines. What stands where:
> 1-38 before the first section: 0 blocks, 1 `if`
> 39-45 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 46-82 <LAND_GENERATION>: 2 blocks, 0 `if`
> 83-174 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 175-619 <OBJECTS_GENERATION>: 28 blocks, 3 `if`
>   177-180 create_object TOWN_CENTER for every player
>   182-191 dice: 8 chances
>   193-202 create_object WALL_TYPE for every player
>   204-210 create_object VILLAGER for every player
>   212-218 create_object SCOUT for every player
>   220-243 if REGICIDE: KING, VILLAGER, CASTLE
>   245-268 if LUDIKRIS_MAP / else: RELIC
>   271-284 create_object FORAGE for every player
>   287-301 create_object GOLD for every player
>   304-318 create_object GOLD for every player
>   321-336 create_object GOLD for every player
>   339-355 create_object STONE for every player
>   358-375 create_object STONE for every player
>   378-386 create_object SHEEP for every player
>   389-399 create_object SHEEP for every player
>   401-410 create_object BOAR for every player
>   412-427 create_object DEER for every player
>   430-438 create_object STRAGGLER_A for every player
>   439-447 create_object STRAGGLER_B for every player
>   449-456 create_object STRAGGLER_A for every player
>   458-465 create_object STRAGGLER_B for every player
>   470-483 if 2_PLAYER_GAME / else: FORAGE
>   486-523 create_object GOLD
>   526-563 create_object STONE
>   565-573 create_object WOLF
>   575-588 create_object WOLF
>   590-595 create_object STRAGGLER_A
>   597-602 create_object STRAGGLER_B
>   604-607 create_object HAWK
>   608-611 create_object DLC_STORK
>   612-615 create_object DLC_VULTURE
>   616-619 create_object FALCON
>
> Names that exist: WALL_TYPE = 231, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, CENTER_TERRAIN_TYPE = 0, LAND_BASE_TILE = 9, STRAGGLER_B = 349, FOREST_PATCH = 10, STRAGGLER_A = 349, BASE_FOREST = 10, FALCON = 1056, UNDERBRUSH = 71, GRASS_OTHER = 16, ALPINE_MAP, ASIAN_MAP.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Lines 271 to 284:
> ```rms
> create_object FORAGE {
>   number_of_objects 6
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 13
>   set_circular_placement
>   min_distance_group_placement 4
>   avoid_forest_zone 3
>   actor_area 11
>   actor_area_radius 11
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 9 to 13 tiles and is now 12 to 16. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 271 to 284:
```rms
create_object FORAGE {
  number_of_objects 6
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
  set_circular_placement
  min_distance_group_placement 4
  avoid_forest_zone 3
  actor_area 11
  actor_area_radius 11
}
```

---

### 527

> **They ask:** There are too many jaguars.
>
> > *[Map of 8,756 characters, whole in the lesson itself.]*

**Vitruvius:** `number_of_objects` was 2 and is now 1. The number is for a map of 100 by 100 tiles and grows with the map, because of `set_scaling_to_map_size`. The number is my choice; change it as you like.

This goes out:

```rms
create_object JAGUAR
{
  number_of_objects               2
  set_scaling_to_map_size
  terrain_to_place_on      GRASS3
  set_gaia_object_only
}
```

and this comes in:

```rms
create_object JAGUAR
{
  number_of_objects               1
  set_scaling_to_map_size
  terrain_to_place_on      GRASS3
  set_gaia_object_only
}
```

All else stays as it was. I have read it, not played it.

---

### 528

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The berry bushes should lie 16 to 18 tiles from the town.
>
> The script has 16,350 characters in 795 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-21 <LAND_GENERATION>: 1 blocks, 0 `if`
> 22-68 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 69-79 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 80-98 <CLIFF_GENERATION>: 0 blocks, 2 `if`
> 99-795 <OBJECTS_GENERATION>: 22 blocks, 29 `if`
>   ... more ...
>   227-230 dice: AMERICANSTYLE, EUROPEANSTYLE
>   232-240 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   242-244 if SPLITNOMAD / STANDARD_RESOURCES
>   246-261 if DEATH_MATCH / else
>   263-265 if SPLITNOMAD / STANDARD_RESOURCES
>   267-290 if DEATH_MATCH / else
>   292-294 if SPLITNOMAD / STANDARD_RESOURCES
>   296-310 if DEATH_MATCH / else
>   312-314 if SPLITNOMAD / STANDARD_RESOURCES
>   316-330 if DEATH_MATCH / else
>   332-334 if SPLITNOMAD / STANDARD_RESOURCES
>   336-348 if DEATH_MATCH / else
>   350-352 if SPLITNOMAD / STANDARD_RESOURCES
>   354-359 create_object SCOUT for every player
>   361-370 create_object SHEEP for every player
>   372-381 create_object SHEEP for every player
>   383-392 create_object SHEEP for every player
>   394-403 create_object DEER for every player
>   405-420 create_object BOAR for every player
>   422-437 create_object BOAR for every player
>   439-450 create_object GOLD for every player
>   453-464 create_object GOLD for every player
>   466-478 create_object GOLD for every player
>   481-492 create_object STONE for every player
>   495-507 create_object STONE for every player
>   510-520 create_object FORAGE for every player
>   521-532 if TINY_MAP: GOLD
>   534-545 if SMALL_MAP: GOLD
>   547-559 if MEDIUM_MAP: GOLD
>   561-573 if LARGE_MAP: GOLD
>   575-587 if HUGE_MAP: GOLD
>   589-601 if GIGANTIC_MAP: GOLD
>   603-615 if TINY_MAP: STONE
>   617-629 if SMALL_MAP: STONE
>   631-643 if MEDIUM_MAP: STONE
>   645-657 if LARGE_MAP: STONE
>   659-671 if HUGE_MAP: STONE
>   673-685 if GIGANTIC_MAP: STONE
>   687-699 if LARGE_MAP: FORAGE
>   701-713 if HUGE_MAP: FORAGE
>   715-727 if GIGANTIC_MAP: FORAGE
>   729-734 dice: PINE__, SNOWPINE__
>   736-743 create_object PINETREE
>   745-752 create_object SNOWPINETREE
>   753-795 if PINE__ / SNOWPINE__: PINE_FOREST_TREE, SNOW_PINE_TREE
>
> Names that exist: SNOWPINE__, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 510 to 520:
> ```rms
> create_object FORAGE
> {
>   number_of_objects          6
>   group_placement_radius     3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players    10
>   max_distance_to_players    12
>   min_distance_group_placement  6
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The ring was 10 to 12 tiles and is now 16 to 18. I moved both numbers: if the least were greater than the most, nothing would be placed at all.

Instead of lines 510 to 520:
```rms
create_object FORAGE
{
  number_of_objects          6
  group_placement_radius     3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    16
  max_distance_to_players    18
  min_distance_group_placement  6
}
```

---

[Next page](tune_v1_25.md)
