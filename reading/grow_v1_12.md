# For the next class: a finished map grows, piece by piece, page 12 of 34

### 240

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Each player needs more to mine at home.
>
> The script has 232,604 characters in 8,994 lines. What stands where:
> 1-1890 before the first section: 0 blocks, 75 `if`
> 1891-2209 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2210-2792 <LAND_GENERATION>: 16 blocks, 5 `if`
> 2793-2823 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2824-5654 <TERRAIN_GENERATION>: 279 blocks, 12 `if`
> 5655-5665 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 5666-8994 <OBJECTS_GENERATION>: 113 blocks, 51 `if`
>   ... more ...
>     6883 if DEATH_MATCH
>     6884 elseif INFINITE_RESOURCES
>     6885 else
>       6886-6915 create_object S_STRAGGLER for every player
>       6917-6943 create_object S_STRAGGLER for every player
>     6944 endif of DEATH_MATCH
>     6946 if INFINITE_RESOURCES
>     6947 else
>       6948-6969 create_object PH_GENERIC_OFF for every player
>       6972-7005 create_object GOLD for every player
>       7007-7052 if EW_FEUDAL / else: PH_GENERIC_OFF
>       7056-7077 create_object PH_GENERIC_OFF for every player
>       7080-7115 create_object STONE for every player
>       7117-7162 if EW_FEUDAL / else: PH_GENERIC_OFF
>       7166-7187 create_object PH_GENERIC_OFF for every player
>       7190-7227 create_object GOLD for every player
>       7229-7274 if EW_FEUDAL / else: PH_GENERIC_OFF
>       7278-7299 create_object PH_GENERIC_OFF for every player
>       7302-7341 create_object STONE for every player
>       7343-7388 if EW_FEUDAL / else: PH_GENERIC_OFF
>       7391-7432 create_object GOLD for every player
>       7434-7479 if EW_FEUDAL / else: PH_GENERIC_OFF
>     7483 endif of INFINITE_RESOURCES
>     7485 if DEATH_MATCH
>     7486 elseif INFINITE_RESOURCES
>     7487 else
>       7488 if EMPIRE_WARS
>         7489-7504 create_object PH_GENERIC_OFF for every player
>         7506-7523 create_object PH_GENERIC_OFF for every player
>         7525-7541 create_object PH_GENERIC_OFF for every player
>         7543-7559 create_object PH_GENERIC_OFF for every player
>       7560 endif of EMPIRE_WARS
>       7562-7581 if EMPIRE_WARS: PH_GENERIC_ON, PH_GENERIC_OFF
>       7583-7601 create_object HERDABLE_A for every player
>       7603-7618 create_object HERDABLE_A for every player
>       7620-7635 create_object HERDABLE_A for every player
>       7637-7658 if FAT_HERDABLE / else: HERDABLE_A
>       7660-7719 if EW_FEUDAL / else: HERDABLE_A
>       7721-7759 create_object PH_GENERIC_OFF for every player
>       7761-7779 create_object LUREABLE_A for every player
>     7780 endif of DEATH_MATCH
>     7782-7812 if DEATH_MATCH / else: O_STRAGGLER
>     7814-7859 if LEGACY_RELICS: RELIC
>     7861-7871 create_object PH_GENERIC_ON
>     7873-7921 if PREVIOUS_VERSION: MIDDLE_PLACEHOLDER
>   ... more ...
>
> Names that exist: SPAWN_TERRAIN = 76, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, MIDDLE_PLACEHOLDER = 278.
>
> Actor areas that are taken: 1130 (PH_GENERIC_ON), 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 7482:
```rms
      /* Extra Gold */
      create_object GOLD
      {
        set_place_for_every_player
        set_gaia_object_only
        number_of_objects 7
        set_tight_grouping
        group_placement_radius 1
        find_closest
        terrain_to_place_on SPAWN_TERRAIN

        min_distance_group_placement 2
        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2

        actor_area 110
        actor_area_radius 12

        avoid_actor_area 70 /* Primary Shrubbery */
        avoid_actor_area 80 /* Primary Gold */
        avoid_actor_area 81 /* Secondary Gold */
        avoid_actor_area 82 /* Tertiary Gold */
        avoid_actor_area 90 /* Primary Stone */
        avoid_actor_area 91 /* Secondary Stone */
        avoid_actor_area 110 /* Extra Gold */
        avoid_actor_area 821 /* Far Tertiary Gold Spacer */

        avoid_actor_area 5000 /* Resource Distributor */
        avoid_actor_area 5020 /* Map Edge */

        if SMALL_MAP
          avoid_actor_area 6036 /* Minimum Player Distance */
        elseif MEDIUM_MAP
          avoid_actor_area 6034 /* Minimum Player Distance */
        else
          avoid_actor_area 6040 /* Minimum Player Distance */
        endif
      }

      /* Extra Stone */
      create_object STONE
      {
        set_place_for_every_player
        set_gaia_object_only
        number_of_objects 3
        set_tight_grouping
        group_placement_radius 1
        find_closest
        terrain_to_place_on SPAWN_TERRAIN

        min_distance_group_placement 2
        max_distance_to_other_zones 4
        avoid_forest_zone 2
        avoid_cliff_zone 2

        actor_area 120
        actor_area_radius 12

        avoid_actor_area 70 /* Primary Shrubbery */
        avoid_actor_area 80 /* Primary Gold */
        avoid_actor_area 81 /* Secondary Gold */
        avoid_actor_area 82 /* Tertiary Gold */
        avoid_actor_area 90 /* Primary Stone */
        avoid_actor_area 91 /* Secondary Stone */
        avoid_actor_area 110 /* Extra Gold */
        avoid_actor_area 120 /* Extra Stone */

        avoid_actor_area 5000 /* Resource Distributor */
        avoid_actor_area 5020 /* Map Edge */

        if SMALL_MAP
          avoid_actor_area 6036 /* Minimum Player Distance */
        elseif MEDIUM_MAP
          avoid_actor_area 6034 /* Minimum Player Distance */
        else
          avoid_actor_area 6040 /* Minimum Player Distance */
        endif
      }
```

---

### 241

> **They ask:** Make the sky alive. I think of this: hawk: 4.
>
> > *[Map of 13,918 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object HAWK {
   number_of_objects  4
   set_scaling_to_map_size
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. I have read it, not played it.

---

### 242

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_land`. Make this fit for every map size.
>
> The script has 195,431 characters in 6,976 lines. What stands where:
> 1-1987 before the first section: 0 blocks, 81 `if`
> 1988-2276 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2277-2469 <LAND_GENERATION>: 6 blocks, 0 `if`
>   2278 base_terrain BASE_TERRAIN
>   2279 enable_waves 0
>   2281-2293 create_land
>   2295-2329 create_land
>   2331-2365 create_land
>   2367-2401 create_land
>   2403-2437 create_land
>   2439-2468 create_player_lands
> 2470-2529 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2530-3102 <TERRAIN_GENERATION>: 62 blocks, 2 `if`
> 3103-3113 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 3114-6976 <OBJECTS_GENERATION>: 122 blocks, 55 `if`
>
> Names that exist: MIDDLE_FOREST = 10, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, SYMBIOSIS_D.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Lines 2281 to 2293:
> ```rms
> create_land
>   {
>     terrain_type MIDDLE_FOREST
>     land_percent 100
>       top_border 41
>       bottom_border 41
>       right_border 41
>       left_border 41
>       border_fuzziness 2
>
>     land_position 50 50
>     land_id 420
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2281 to 2293:
```rms
  create_land
  {
    terrain_type MIDDLE_FOREST
    land_percent 100

    if LUDIKRIS_MAP
      top_border 39
      bottom_border 39
      right_border 39
      left_border 39
    else
      top_border 41
      bottom_border 41
      right_border 41
      left_border 41
    endif

    if TINY_MAP
      border_fuzziness 3
    elseif SMALL_MAP
      border_fuzziness 3
    elseif LUDIKRIS_MAP
      border_fuzziness 1
    else
      border_fuzziness 2
    endif

    land_position 50 50
    land_id 420
  }
```

---

### 243

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I am tired of always the same ground. Let it change from game to game.
>
> The script has 28,118 characters in 1,278 lines. What stands where:
> 1-41 before the first section: 0 blocks, 1 `if`
> 42-50 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 51-345 <LAND_GENERATION>: 10 blocks, 1 `if`
>   53 base_terrain GRASS
>   56-67 create_land
>   71-124 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>   126-151 create_land
>   153-178 create_land
>   180-205 create_land
>   206-231 create_land
>   233-254 create_land
>   256-277 create_land
>   280-291 create_land
>   294-318 create_land
>   319-343 create_land
> 346-350 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 351-614 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 615-729 <CONNECTION_GENERATION>: 9 blocks, 0 `if`
> 730-1278 <OBJECTS_GENERATION>: 41 blocks, 5 `if`
>
> Names that exist: ASSIGN_LAND_8, ASSIGN_LAND_7, ASSIGN_LAND_4, ASSIGN_LAND_6, ASSIGN_LAND_2, ASSIGN_LAND_5, ASSIGN_LAND_3, ASSIGN_LAND_1, WET_GRAVEL = 81, GRAVEL = 70, BOTTOM, MIDDLE, TOP, REEDTREE = 1350, FALCON = 1056, BLANKOBJECT = 647.
>
> Actor areas that are taken: 1337 (SEA_ROCKS_1), 1030 (TOWN_CENTER), 6 (DLC_LLAMA), 7 (SHEEP), 8 (DLC_COW).
>
> Lines 126 to 151:
> ```rms
> create_land {
>   terrain_type GRAVEL
>   land_percent 100
> if TINY_MAP base_size 12
> else base_size 14
> endif
>
>   land_position 61 15
>   bottom_border 70
>   right_border 12
>   left_border 33
>   top_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 1
>   other_zone_avoidance_distance 2
>   base_elevation 12
> if 2_PLAYER_GAME assign_to_player 1
> elseif 2V2_VERTICAL assign_to AT_TEAM 1 0 0
> elseif 3V3 assign_to AT_TEAM 1 0 0
> elseif 4V4 assign_to AT_TEAM 1 0 0
> elseif ASSIGN_LAND_1 assign_to AT_TEAM -10 0 0
> else land_id 12
> endif
>
> }
> ```
>
> Lines 153 to 178:
> ```rms
> create_land {
>   terrain_type WET_GRAVEL
>   land_percent 100
> if TINY_MAP base_size 12
> else base_size 14
> endif
>
>   land_position 85 41
>   left_border 70
>   top_border 12
>   bottom_border 33
>   right_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 2
>   other_zone_avoidance_distance 2
>   base_elevation 12
> if 2_PLAYER_GAME assign_to_player 2
> elseif 2V2_VERTICAL assign_to AT_TEAM 2 0 0
> elseif 3V3 assign_to AT_TEAM 2 0 0
> elseif 4V4 assign_to AT_TEAM 2 0 0
> elseif ASSIGN_LAND_2 assign_to AT_TEAM -10 0 0
> else land_id 12
> endif
>
> }
> ```
>
> Lines 180 to 205:
> ```rms
> create_land {
>   terrain_type DIRT3
>   land_percent 100
>   base_size 12
>   land_position 35 35
>   bottom_border 50
>   right_border 20
>   left_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 1
>   other_zone_avoidance_distance 2
>   base_elevation 6
> if 2_PLAYER_GAME assign_to_player 1
> elseif 2V2_HORIZONTAL
> if PICK_POSITIONS_2V2 assign_to AT_COLOR 1 -1 0
> else assign_to AT_TEAM 1 0 0
> endif
>
> elseif 3V3 assign_to AT_TEAM 1 0 0
> elseif 4V4 assign_to AT_TEAM 1 0 0
> elseif ASSIGN_LAND_3 assign_to AT_TEAM -10 0 0
> else land_id 3478
> endif
>
> }
> ```
>
> Lines 206 to 231:
> ```rms
> create_land {
>   terrain_type DIRT
>   land_percent 100
>   base_size 12
>   land_position 65 65
>   left_border 50
>   top_border 20
>   bottom_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 2
>   other_zone_avoidance_distance 2
>   base_elevation 6
> if 2_PLAYER_GAME assign_to_player 2
> elseif 2V2_HORIZONTAL
> if PICK_POSITIONS_2V2 assign_to AT_COLOR 2 -1 0
> else assign_to AT_TEAM 2 0 0
> endif
>
> elseif 3V3 assign_to AT_TEAM 2 0 0
> elseif 4V4 assign_to AT_TEAM 2 0 0
> elseif ASSIGN_LAND_4 assign_to AT_TEAM -10 0 0
> else land_id 3478
> endif
>
> }
> ```
>
> Lines 233 to 254:
> ```rms
> create_land {
>   terrain_type GRASS2
>   land_percent 100
>   base_size 14
>   land_position 15 61
>   top_border 50
>   right_border 50
>   left_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 1
>   other_zone_avoidance_distance 2
>   base_elevation 0
> if 2_PLAYER_GAME assign_to_player 1
> elseif 2V2_VERTICAL assign_to AT_TEAM 1 0 0
> elseif 3V3 assign_to AT_TEAM 1 0 0
> elseif 4V4 assign_to AT_TEAM 1 0 0
> elseif ASSIGN_LAND_5 assign_to AT_TEAM -10 0 0
> else land_id 56
> endif
>
> }
> ```
>
> Lines 256 to 277:
> ```rms
> create_land {
>   terrain_type GRASS2
>   land_percent 100
>   base_size 14
>   land_position 41 85
>   top_border 50
>   right_border 50
>   bottom_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 2
>   other_zone_avoidance_distance 2
>   base_elevation 0
> if 2_PLAYER_GAME assign_to_player 2
> elseif 2V2_VERTICAL assign_to AT_TEAM 2 0 0
> elseif 3V3 assign_to AT_TEAM 2 0 0
> elseif 4V4 assign_to AT_TEAM 2 0 0
> elseif ASSIGN_LAND_6 assign_to AT_TEAM -10 0 0
> else land_id 56
> endif
>
> }
> ```
>
> Lines 294 to 318:
> ```rms
> create_land {
>   terrain_type DIRT3
>   land_percent 100
>   base_size 8
>   land_position 15 15
>   bottom_border 50
>   right_border 50
>   left_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 1
>   other_zone_avoidance_distance 2
>   base_elevation 6
>   land_id 7
> if 4V4 assign_to AT_TEAM 1 0 0
> elseif 2V2_HORIZONTAL
> if PICK_POSITIONS_2V2 assign_to AT_COLOR 3 -1 0
> else assign_to AT_TEAM 1 0 0
> endif
>
> elseif ASSIGN_LAND_7 assign_to AT_TEAM -10 0 0
> else land_id 3478
> endif
>
> }
> ```
>
> Lines 319 to 343:
> ```rms
> create_land {
>   terrain_type DIRT
>   land_percent 100
>   base_size 8
>   land_position 85 85
>   left_border 50
>   top_border 50
>   bottom_border -10
>   border_fuzziness 10
>   clumping_factor 5
>   zone 2
>   other_zone_avoidance_distance 2
>   base_elevation 6
>   land_id 8
> if 4V4 assign_to AT_TEAM 2 0 0
> elseif 2V2_HORIZONTAL
> if PICK_POSITIONS_2V2 assign_to AT_COLOR 4 -1 0
> else assign_to AT_TEAM 2 0 0
> endif
>
> elseif ASSIGN_LAND_8 assign_to AT_TEAM -10 0 0
> else land_id 3478
> endif
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 69:
```rms
start_random
  percent_chance 50 #define T1_LEFT
  percent_chance 50 #define T1_RIGHT
end_random
```

Instead of lines 126 to 151:
```rms
create_land {
  terrain_type GRAVEL
  land_percent 100
  if TINY_MAP base_size 12
  else base_size 14
  endif
  land_position 61 15
  bottom_border 70
  right_border 12
  left_border 33
  top_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 1
  other_zone_avoidance_distance 2
  base_elevation 12
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 1
    elseif T1_RIGHT assign_to_player 2
    endif
  elseif 2V2_VERTICAL
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif ASSIGN_LAND_1 assign_to AT_TEAM -10 0 0
  else land_id 12
  endif
}
```

Instead of lines 153 to 178:
```rms
create_land {
  terrain_type WET_GRAVEL
  land_percent 100
  if TINY_MAP base_size 12
  else base_size 14
  endif
  land_position 85 41
  left_border 70
  top_border 12
  bottom_border 33
  right_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 2
  other_zone_avoidance_distance 2
  base_elevation 12
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 2
    elseif T1_RIGHT assign_to_player 1
    endif
  elseif 2V2_VERTICAL
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif ASSIGN_LAND_2 assign_to AT_TEAM -10 0 0
  else land_id 12
  endif
}
```

Instead of lines 180 to 205:
```rms
create_land {
  terrain_type DIRT3
  land_percent 100
  base_size 12
  land_position 35 35
  bottom_border 50
  right_border 20
  left_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 1
  other_zone_avoidance_distance 2
  base_elevation 6
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 1
    elseif T1_RIGHT assign_to_player 2
    endif
  elseif 2V2_HORIZONTAL
    if T1_LEFT if PICK_POSITIONS_2V2 assign_to AT_COLOR 1 -1 0 else assign_to AT_TEAM 1 0 0 endif
    elseif T1_RIGHT if PICK_POSITIONS_2V2 assign_to AT_COLOR 2 -1 0 else assign_to AT_TEAM 2 0 0 endif
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif ASSIGN_LAND_3 assign_to AT_TEAM -10 0 0
  else land_id 3478
  endif
}
```

Instead of lines 206 to 231:
```rms
create_land {
  terrain_type DIRT
  land_percent 100
  base_size 12
  land_position 65 65
  left_border 50
  top_border 20
  bottom_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 2
  other_zone_avoidance_distance 2
  base_elevation 6
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 2
    elseif T1_RIGHT assign_to_player 1
    endif
  elseif 2V2_HORIZONTAL
    if T1_LEFT if PICK_POSITIONS_2V2 assign_to AT_COLOR 2 -1 0 else assign_to AT_TEAM 2 0 0 endif
    elseif T1_RIGHT if PICK_POSITIONS_2V2 assign_to AT_COLOR 1 -1 0 else assign_to AT_TEAM 1 0 0 endif
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif ASSIGN_LAND_4 assign_to AT_TEAM -10 0 0
  else land_id 3478
  endif
}
```

Instead of lines 233 to 254:
```rms
create_land {
  terrain_type GRASS2
  land_percent 100
  base_size 14
  land_position 15 61
  top_border 50
  right_border 50
  left_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 1
  other_zone_avoidance_distance 2
  base_elevation 0
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 1
    elseif T1_RIGHT assign_to_player 2
    endif
  elseif 2V2_VERTICAL
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif ASSIGN_LAND_5 assign_to AT_TEAM -10 0 0
  else land_id 56
  endif
}
```

Instead of lines 256 to 277:
```rms
create_land {
  terrain_type GRASS2
  land_percent 100
  base_size 14
  land_position 41 85
  top_border 50
  right_border 50
  bottom_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 2
  other_zone_avoidance_distance 2
  base_elevation 0
  if 2_PLAYER_GAME
    if T1_LEFT assign_to_player 2
    elseif T1_RIGHT assign_to_player 1
    endif
  elseif 2V2_VERTICAL
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif 3V3
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif 4V4
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif ASSIGN_LAND_6 assign_to AT_TEAM -10 0 0
  else land_id 56
  endif
}
```

Instead of lines 294 to 318:
```rms
create_land {
  terrain_type DIRT3
  land_percent 100
  base_size 8
  land_position 15 15
  bottom_border 50
  right_border 50
  left_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 1
  other_zone_avoidance_distance 2
  base_elevation 6
  land_id 7
  if 4V4
    if T1_LEFT assign_to AT_TEAM 1 0 0
    elseif T1_RIGHT assign_to AT_TEAM 2 0 0
    endif
  elseif 2V2_HORIZONTAL
    if T1_LEFT if PICK_POSITIONS_2V2 assign_to AT_COLOR 3 -1 0 else assign_to AT_TEAM 1 0 0 endif
    elseif T1_RIGHT if PICK_POSITIONS_2V2 assign_to AT_COLOR 4 -1 0 else assign_to AT_TEAM 2 0 0 endif
    endif
  elseif ASSIGN_LAND_7 assign_to AT_TEAM -10 0 0
  else land_id 3478
  endif
}
```

Instead of lines 319 to 343:
```rms
create_land {
  terrain_type DIRT
  land_percent 100
  base_size 8
  land_position 85 85
  left_border 50
  top_border 50
  bottom_border -10
  border_fuzziness 10
  clumping_factor 5
  zone 2
  other_zone_avoidance_distance 2
  base_elevation 6
  land_id 8
  if 4V4
    if T1_LEFT assign_to AT_TEAM 2 0 0
    elseif T1_RIGHT assign_to AT_TEAM 1 0 0
    endif
  elseif 2V2_HORIZONTAL
    if T1_LEFT if PICK_POSITIONS_2V2 assign_to AT_COLOR 4 -1 0 else assign_to AT_TEAM 2 0 0 endif
    elseif T1_RIGHT if PICK_POSITIONS_2V2 assign_to AT_COLOR 3 -1 0 else assign_to AT_TEAM 1 0 0 endif
    endif
  elseif ASSIGN_LAND_8 assign_to AT_TEAM -10 0 0
  else land_id 3478
  endif
}
```

---

### 244

> **They ask:** I want relics on this map, out in the open.
>
> > *[Map of 12,308 characters, whole in the lesson itself.]*

**Vitruvius:** After the first block `create_object SHORE_FISH`, put this in:

```rms
create_object RELIC
{
   number_of_objects            5
   min_distance_to_players     25
   temp_min_distance_group_placement 20
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 245

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees.
>
> The script has 15,400 characters in 680 lines. What stands where:
> 1-13 before the first section: 0 blocks, 0 `if`
> 14-19 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 20-50 <LAND_GENERATION>: 2 blocks, 0 `if`
> 51-211 <TERRAIN_GENERATION>: 23 blocks, 0 `if`
> 212-269 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 270-680 <OBJECTS_GENERATION>: 27 blocks, 1 `if`
>   274-277 create_object TOWN_CENTER for every player
>   279-285 create_object VILLAGER for every player
>   287-293 create_object SCOUT for every player
>   295-317 if REGICIDE: KING, VILLAGER, CASTLE
>   320-326 create_object PLANT for every player
>   328-334 create_object DORADO
>   335-341 create_object SNAPPER
>   342-348 create_object SALMON
>   349-355 create_object DORADO
>   356-362 create_object MARLIN1
>   363-369 create_object DORADO
>   371-379 create_object RELIC for every player
>   382-393 create_object DLC_ORANGEBUSH for every player
>   397-409 create_object GOLD for every player
>   412-430 create_object GOLD for every player
>   433-451 create_object GOLD for every player
>   454-466 create_object STONE for every player
>   469-487 create_object STONE for every player
>   490-498 create_object TURKEY for every player
>   499-523 create_object DLC_GOOSE for every player
>   525-553 create_object DEER for every player
>   555-563 create_object DLC_RHINO for every player
>   566-595 create_object GOLD
>   598-625 create_object STONE
>   627-645 create_object DLC_TIGER for every player
>   648-661 create_object DLC_TIGER
>   664-674 create_object DLC_RAINTREE
>   677-680 create_object MACAW
>
> Names that exist: UNDERBRUSH_LEAVES = 71, UNDERBRUSH_JUNGLE = 77, GRASS_JUNGLE = 83, GRAVEL_DESERT = 102, GRAVEL_DRY = 70, GRAVEL_WET = 81, BEACH_WET = 80, BEACH_DRY = 79, GRASS_CLIFFS = 16.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 394:
```rms
/* straggler trees */
create_object DLC_RAINTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}
create_object DLC_RAINTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  set_circular_placement
  min_distance_group_placement 1
}
```

---

### 246

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is too safe out there. Add wild beasts. I think of this: wolf: 2 for every player, at least 30 tiles from the players.
>
> The script has 18,173 characters in 808 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-115 <LAND_GENERATION>: 2 blocks, 7 `if`
> 116-134 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 135-246 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 247-258 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 259-808 <OBJECTS_GENERATION>: 37 blocks, 2 `if`
>   261 #const REED_TREE 1350
>   262-268 create_object REED_TREE
>   271-275 create_object TOWN_CENTER for every player
>   277-283 create_object VILLAGER for every player
>   285-292 create_object SCOUT for every player
>   294-302 if REGICIDE: KING
>   304-306 if EMPIRE_WARS
>   309-323 create_object DLC_ORANGEBUSH for every player
>   326-338 create_object GOLD for every player
>   341-353 create_object GOLD for every player
>   356-368 create_object GOLD for every player
>   371-383 create_object STONE for every player
>   386-398 create_object STONE for every player
>   402-411 create_object SHEEP for every player
>   412-424 create_object DLC_GOAT for every player
>   426-437 create_object GAZELLE for every player
>   439-451 create_object BOAR for every player
>   454-462 create_object PALMTREE for every player
>   464-489 create_object RELIC
>   491-494 create_object DLC_VULTURE
>   496-510 create_object WOLF
>   512-516 create_object FISH
>   517-522 create_object SHORE_FISH
>   525-557 create_object GOLD
>   560-596 create_object STONE
>   598-610 create_object GOLD
>   612-624 create_object STONE
>   627-636 create_object DLC_ACACIATREE
>   637-646 create_object DLC_DEADTREE
>   650-667 create_object DLC_ORANGEBUSH
>   669-684 create_object DLC_GOAT
>   686-703 create_object GAZELLE
>   705-720 create_object BOAR
>   722-737 create_object WOLF
>   741-752 create_object PYRAMID
>   754-763 create_object MOUNTAIN_3
>   765-774 create_object MOUNTAIN_4
>   776-788 create_object DLC_BOULDER_A
>   790-798 create_object SKELETON
>   800-808 create_object CACTUS
>
> Names that exist: REED_TREE = 1350, OASIS_8, OASIS_7, OASIS_6, OASIS_5, OASIS_4, OASIS_3.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 452:
```rms
create_object WOLF {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 30
  max_distance_to_players 40
  set_circular_placement
  min_distance_group_placement 1
}
```

---

### 247

> **They ask:** Add mines near every town. I think of this: gold: 3 for every player, at least 12 tiles from the players; stone: 2 for every player, at least 12 tiles from the players.
>
> > *[Map of 9,585 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object SHORE_FISH`, put this in:

```rms
create_object GOLD /* primary */
{
    number_of_objects          3
    group_placement_radius     3
    set_tight_grouping
    set_gaia_object_only
    set_place_for_every_player
    min_distance_to_players    12
    max_distance_to_players    12
    min_distance_group_placement  7
}
create_object STONE /* primary */
{
  number_of_objects 2
  group_placement_radius 3
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players    12
    max_distance_to_players    12
  min_distance_group_placement  7
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 248

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play Antiquity Mode on it. Add what is missing.
>
> The script has 38,027 characters in 1,948 lines. What stands where:
> 1-99 before the first section: 0 blocks, 6 `if`
> 100-113 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 114-1347 <LAND_GENERATION>: 60 blocks, 1 `if`
> 1348-1471 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 1472-1927 <OBJECTS_GENERATION>: 21 blocks, 3 `if`
>   1474-1490 if EMPIRE_WARS / else: VILLAGER
>   1492-1515 if EMPIRE_WARS / else: TRANSPORT_SHIP
>   1533-1548 create_object RELIC
>   1550-1565 create_object RELIC
>   1567-1572 create_object RELIC
>   1574-1590 if REGICIDE: KING, VILLAGER
>   1592 #const GOATEE 1060
>   1594-1602 create_object GOATEE for every player
>   1620 #const ZEBRA 1019
>   1621 #const OSTRICH 1026
>   1623-1634 create_object OSTRICH
>   1636-1648 create_object GOATEE
>   1650 #const ELEPHANT 1301
>   1652-1663 create_object ELEPHANT
>   1667-1699 create_object GOLD
>   1701-1733 create_object GOLD
>   1735-1767 create_object STONE
>   1769-1801 create_object STONE
>   1803 #const STORK 1028
>   1805-1809 create_object STORK
>   1811 #const ORANGEBUSH 1059
>   1813-1824 create_object ORANGEBUSH
>   1826 #const ACCACIASTUMP 1063
>   1828-1836 create_object ACCACIASTUMP for every player
>   1837-1845 create_object ACCACIASTUMP for every player
>   1847-1856 create_object ACCACIASTUMP
>   1858 #const AFROBOULDER_A 1048
>   1859 #const AFROBOULDER_B 1049
>   1860 #const AFROBOULDER_C 1050
>   1861 #const AFROBUSH 1053
>   1879-1886 create_object DORADO
>   1888-1894 create_object SHORE_FISH
>   1896-1904 create_object AFROBOULDER_A
>   1906-1914 create_object AFROBOULDER_B
>   1916-1924 create_object AFROBOULDER_C
> 1928-1937 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 1938-1948 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: GNRELEV_LAY_D, GNRELEV_INTENSITY_H, GNRELEV_HEIGHT02, LAYER_D = 41, AFROBUSH = 1053, AFROBOULDER_C = 1050, AFROBOULDER_B = 1049, AFROBOULDER_A = 1048, ACCACIASTUMP = 1063, ORANGEBUSH = 1059, STORK = 1028, ELEPHANT = 1301, OSTRICH = 1026, ZEBRA = 1019, GOATEE = 1060, WMASK_NOSEASONS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** All of it stands in `if ANTIQUITY_MODE`, so every other game stays as it was. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1894:
```rms
if ANTIQUITY_MODE
create_object OYSTERS
{
number_of_objects 2
number_of_groups 25
terrain_to_place_on MED_WATER
temp_min_distance_group_placement 20
set_scaling_to_map_size
}
endif
```

---

### 249

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 20,820 characters in 1,020 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-81 <LAND_GENERATION>: 8 blocks, 0 `if`
> 82-250 <TERRAIN_GENERATION>: 7 blocks, 1 `if`
> 251-252 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 253-253 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 254-263 <CLIFF_GENERATION>: 0 blocks, 0 `if`
>   255 min_number_of_cliffs 15
>   256 max_number_of_cliffs 20
>   257 min_length_of_cliff 3
>   258 max_length_of_cliff 10
>   259 min_distance_cliffs 4
>   260 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 264-1020 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: JUNGLE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 254 to 259:
> ```rms
> <CLIFF_GENERATION>
> min_number_of_cliffs 15
> max_number_of_cliffs 20
> min_length_of_cliff  3
> max_length_of_cliff  10
> min_distance_cliffs 4
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 254 to 259:
```rms
if TINY_MAP
elseif SMALL_MAP
elseif MEDIUM_MAP
<CLIFF_GENERATION>
min_number_of_cliffs 15
max_number_of_cliffs 20
min_length_of_cliff  3
max_length_of_cliff  10
min_distance_cliffs 4
else

min_number_of_cliffs 25
max_number_of_cliffs 35
min_length_of_cliff 7
max_length_of_cliff 15
min_distance_cliffs 5
endif
```

---

### 250

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods. I think of this: palm desert, 1 percent in 12 clumps.
>
> The script has 16,519 characters in 684 lines. What stands where:
> 4-71 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 72-244 <LAND_GENERATION>: 1 blocks, 8 `if`
> 245-247 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 248-367 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
>   250-255 create_terrain DLC_MANGROVESHALLOW
>   257-262 create_terrain DLC_JUNGLEGRASS
>   264-269 create_terrain BEACH_SAND
>   270-275 create_terrain DESERT
>   277-282 create_terrain DESERT
>   283-288 create_terrain DIRT2
>   289-295 create_terrain DIRT2
>   297-303 create_terrain WET_BEACH
>   305-311 create_terrain DLC_MANGROVEFOREST
>   314-320 create_terrain WATER
>   321-326 create_terrain WATER
>   327-333 create_terrain MED_WATER
>   334-339 create_terrain MED_WATER
>   340-346 create_terrain DEEP_WATER
>   347-352 create_terrain DEEP_WATER
>   353-359 create_terrain DLC_WATER4
>   360-365 create_terrain DLC_WATER4
> 368-377 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 378-684 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>
> Names that exist: BEACH_SAND = 79, ISLAND4, ISLAND3, ISLAND2, ISLAND1, 4ISLANDS, 2OR4ISLANDS, OFFSET90, OFFSET80, OFFSET70, OFFSET60, OFFSET50, OFFSET40, OFFSET30, OFFSET20, OFFSET10.
>
> Actor areas that are taken: 4 (ONGRID_PLACEHOLDER), 5 (ONGRID_PLACEHOLDER), 6 (ONGRID_PLACEHOLDER), 12 (ONGRID_PLACEHOLDER), 11 (ONGRID_PLACEHOLDER), 3 (SEA_TOWER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 275:
```rms
create_terrain PALM_DESERT {
  base_terrain BEACH_SAND
  land_percent 1
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 3
  terrain_mask 2
}
```

---

### 251

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Scatter some herds for the scouts to find.
>
> The script has 21,152 characters in 1,017 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-105 <LAND_GENERATION>: 3 blocks, 0 `if`
> 106-499 <TERRAIN_GENERATION>: 31 blocks, 2 `if`
> 500-1017 <OBJECTS_GENERATION>: 29 blocks, 13 `if`
>   500 #define TCMODE
>   501-507 create_object TOWN_CENTER for every player
>   507 #define INGENTING #define NORMALVILLS
>   508-513 create_object VILLAGER for every player
>   514-533 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   534 #define NIC
>   535-539 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   540 #define HOVINKO
>   544-551 create_object TOWN_CENTER for every player
>   553-559 create_object SCOUT for every player
>   561-572 create_object SHEEP for every player
>   574-584 create_object SHEEP for every player
>   586-597 create_object FORAGE for every player
>   599-615 create_object GOLD for every player
>   617-627 create_object STONE for every player
>   630-641 create_object FORAGE
>   643-654 create_object DEER
>   656-664 create_object BOAR
>   666-674 create_object SHEEP
>   675 if TINY_MAP
>     676-686 create_object GOLD
>     688-698 create_object STONE
>   699 else
>     700-713 create_object GOLD for every player
>     715-728 create_object STONE for every player
>     730-741 create_object GOLD for every player
>     743-754 create_object STONE for every player
>   755 endif of TINY_MAP
>   757-762 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   764 #const STORMY_DOG 862
>   765-789 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   791-797 create_object DORADO
>   798-804 create_object TUNA
>   805-811 create_object SNAPPER
>   812-829 dice: 2 chances
>   831-837 create_object SHORE_FISH
>   838-843 create_object RELIC
>   844-847 dice: AMERICANSTYLE, EUROPEANSTYLE
>   849-857 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   859-861 if SPLITNOMAD / STANDARD_RESOURCES
>   863-878 if DEATH_MATCH / else
>   880-882 if SPLITNOMAD / STANDARD_RESOURCES
>   884-907 if DEATH_MATCH / else
>   909-911 if SPLITNOMAD / STANDARD_RESOURCES
>   913-927 if DEATH_MATCH / else
>   ... more ...
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 628:
```rms
create_object SHEEP
{
  number_of_groups      44
  number_of_objects       2
  set_loose_grouping
  set_gaia_object_only
  terrain_to_place_on    GRASS
temp_min_distance_group_placement      17
}
```

---

### 252

> **They ask:** Make fishing worth the boats.
>
> > *[Map of 5,805 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<OBJECTS_GENERATION>`, put this in:

```rms
create_object SNAPPER {
  number_of_objects 1
  number_of_groups 999
  group_placement_radius 1
  temp_min_distance_group_placement 9
  min_distance_group_placement 3
  set_gaia_object_only
  terrain_to_place_on WATER
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 253

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There are no relics yet. Give monks something to do.
>
> The script has 51,179 characters in 1,497 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-98 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 99-170 <LAND_GENERATION>: 2 blocks, 0 `if`
> 171-180 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 181-184 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 185-451 <TERRAIN_GENERATION>: 57 blocks, 0 `if`
> 452-453 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 454-1497 <OBJECTS_GENERATION>: 23 blocks, 6 `if`
>   ... more ...
>       558 #const GOLD_PRIMARY_CLIFF_DISTANCE 2
>       559 #const GOLD_PRIMARY_EDGE_DISTANCE 4
>       561-628 create_object GOLD for every player
>       630-675 if EMPIRE_WARS_MODE / else: PLACEHOLDER_GENERIC
>       678 #const FORAGE_BUSH_PRIMARY_SIZE 4
>       679 #const FORAGE_BUSH_PRIMARY_RADIUS 1
>       680 #const FORAGE_BUSH_PRIMARY_DISTANCE 6
>       682 #const FORAGE_BUSH_PRIMARY_ZONE_DISTANCE 4
>       683 #const FORAGE_BUSH_PRIMARY_FOREST_DISTANCE 2
>       684 #const FORAGE_BUSH_PRIMARY_CLIFF_DISTANCE 2
>       685 #const FORAGE_BUSH_PRIMARY_EDGE_DISTANCE 4
>       687-755 create_object FORAGE_BUSH for every player
>       757-802 if EMPIRE_WARS_MODE / else: PLACEHOLDER_GENERIC
>       804 #include_drs includes/starting_resources.inc
>       806-822 if DEATH_MATCH / INFINITE_RESOURCES / else
>     823 endif of NOMAD_START
>     825 if INFINITE_RESOURCES
>     826 else
>       827-845 create_object FORAGE_BUSH
>       847-865 create_object FORAGE_BUSH
>       867-885 create_object FORAGE_BUSH
>       887-895 create_object PLACEHOLDER_GENERIC
>       897-963 create_object GOLD
>       965-973 create_object PLACEHOLDER_GENERIC
>       975-1041 create_object GOLD
>       1043-1051 create_object PLACEHOLDER_GENERIC
>       1053-1144 create_object STONE
>       1146-1154 create_object PLACEHOLDER_GENERIC
>       1156-1229 create_object HUNTABLE_SMALL_B
>       1231-1304 create_object HUNTABLE_SMALL_B
>       1306-1379 create_object HUNTABLE_SMALL_B
>       1381-1445 create_object LUREABLE_B
>     1446 endif of INFINITE_RESOURCES
>     1448-1452 if DEATH_MATCH / else
>     1454 #include_drs includes/neritic.inc
>     1455 #include_drs includes/oysters.inc
>     1457 #const FRESHWATER_COUNT 0
>     1459 #include_drs includes/aquatic_freshwater.inc
>     1461 #const SALTWATER_COUNT 0
>     1463 #include_drs includes/aquatic_saltwater.inc
>     1465-1470 if DEATH_MATCH / else
>     1473 #include_drs includes/remote_resources.inc
>     1475 #define EXTRA_STUFF
>     1476-1496 if EXTRA_STUFF
>   1497 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, BUILDING_DISTANCE = 6, LUMBER_CAMP_CAA_A = 7001, EMPIRE_WARS_WOOD_IGNORE, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 12, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, FORAGE_BUSH_PRIMARY_EDGE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_CLIFF_DISTANCE = 2, FORAGE_BUSH_PRIMARY_FOREST_DISTANCE = 2, FORAGE_BUSH_PRIMARY_ZONE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_DISTANCE = 6.
>
> Actor areas that are taken: 10200 (PLACEHOLDER_GENERIC), 10201 (PLACEHOLDER_GENERIC), 100 (FORAGE_BUSH), 10102 (PLACEHOLDER_GENERIC), 10100 (PLACEHOLDER_GENERIC), 10101 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1050 (LUREABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1471:
```rms
    create_object RELIC
    {
      place_on_specific_land_id 420
      set_gaia_object_only

      if MAPSIZE_MINI
        number_of_objects 3
      elseif MAPSIZE_TINY
        number_of_objects 5
      elseif MAPSIZE_SMALL
        number_of_objects 6
      elseif MAPSIZE_MEDIUM
        number_of_objects 7
      elseif MAPSIZE_NORMAL
        number_of_objects 8
      elseif MAPSIZE_LARGE
        number_of_objects 9
      elseif MAPSIZE_HUGE
        number_of_objects 10
      elseif MAPSIZE_GIANT
        number_of_objects 10
      elseif MAPSIZE_MASSIVE
        number_of_objects 11
      elseif MAPSIZE_ENORMOUS
        number_of_objects 12
      elseif MAPSIZE_COLOSSAL
        number_of_objects 13
      elseif MAPSIZE_INCREDIBLE
        number_of_objects 14
      elseif MAPSIZE_MONSTROUS
        number_of_objects 16
      elseif MAPSIZE_LUDICROUS
        number_of_objects 19
      endif

      max_distance_to_players 16
      set_circular_placement
      temp_min_distance_group_placement 6

      actor_area 1500
      actor_area_radius 1

      avoid_actor_area 10102 /* Minimum Primary Forage Bush Distance */
      avoid_actor_area 10202 /* Minimum Primary Gold Distance */
      avoid_actor_area 10302 /* Minimum Primary Stone Distance */
    }
```

---

### 254

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hunting for each player.
>
> The script has 25,700 characters in 936 lines. What stands where:
> 1-25 before the first section: 0 blocks, 0 `if`
> 26-56 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 57-90 <LAND_GENERATION>: 5 blocks, 0 `if`
> 91-108 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 109-203 <TERRAIN_GENERATION>: 10 blocks, 0 `if`
> 204-936 <OBJECTS_GENERATION>: 40 blocks, 12 `if`
>   ... more ...
>     618 set_place_for_every_player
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
>   805-820 create_object WOLF for every player
>   823-830 create_object DLC_DEADTREE for every player
>   832-843 create_object DLC_DEADTREE for every player
>   845-850 create_object DLC_DEADTREE
>   852-859 create_object GRAVE
>   861-868 create_object SKELETON
>   870-876 create_object RUINS
>   878-884 create_object RUINED_TEMPLE
>   886-891 create_object DLC_DEADTREE
>   893-900 create_object RELIC
>   902-911 create_object GOLD
>   913-922 create_object STONE
>   924-930 create_object DLC_ANIMALSKELETON
>   933-936 create_object DLC_VULTURE
>
> Names that exist: EQUALITY_C, EQUALITY_B, EQUALITY_A, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_REVEALER = 851, EW_DARK, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285, PH_PLAYER_OFF = 647, PH_NEUTRAL_OFF = 346, S_STRAGGLER = 1250.
>
> Actor areas that are taken: 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1035 (ONGRID_PLACEHOLDER_2), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (HERDABLE_A), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (LUREABLE_A), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 6 (SHEEP), 10012 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 803:
```rms
create_object DEER {
  start_random
    percent_chance 50  number_of_objects 4
    percent_chance 50  number_of_objects 3
  end_random
  number_of_groups 1
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  avoid_forest_zone 2
  start_random
    percent_chance 25
      avoid_actor_area 1014
      max_distance_to_players 18
    percent_chance 25
      avoid_actor_area 1018
      max_distance_to_players 22
    percent_chance 25
      avoid_actor_area 1022
      max_distance_to_players 26
    percent_chance 25
      avoid_actor_area 1026
      max_distance_to_players 30
  end_random
  min_distance_group_placement 2
  avoid_actor_area 11 /* forage */
}
```

---

### 255

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees.
>
> The script has 30,505 characters in 1,533 lines. What stands where:
> 1-17 before the first section: 0 blocks, 2 `if`
> 18-79 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 80-1058 <LAND_GENERATION>: 38 blocks, 2 `if`
> 1059-1080 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1081-1155 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 1156-1198 <CONNECTION_GENERATION>: 0 blocks, 2 `if`
> 1199-1533 <OBJECTS_GENERATION>: 23 blocks, 5 `if`
>     1201 #const SEA_TOWER 785
>     1202 #const JUNK_SHIP 15
>     1203 #const PERCH_FISH 53
>     1204 #const OUTLAW 158
>     1205 #const ICE_PATCH 728
>     1206 #const FLAT_BOAT 438
>     1209 #const REED_TREE 1350
>     1210-1219 if DE_AVAILABLE: REED_TREE
>     1221-1234 if DE_AVAILABLE / else: DLC_COW, TOWN_CENTER
>     1236-1244 create_object SEA_TOWER for every player
>     1246-1252 create_object VILLAGER for every player
>     1255-1260 create_object ABGAL for every player
>     1263-1269 create_object RELIC for every player
>     1272-1280 if REGICIDE: KING
>     1283 if DE_AVAILABLE
>       1284-1293 create_object FORAGE for every player
>       1294-1303 create_object GOLD for every player
>       1304-1313 create_object STONE for every player
>     1314 elseif UP_EXTENSION
>       1315-1323 create_object FORAGE for every player
>       1324-1332 create_object GOLD for every player
>       1333-1341 create_object STONE for every player
>     1342 else
>       1343-1353 create_object FORAGE for every player
>       1354-1367 create_object GOLD for every player
>       1368-1379 create_object STONE for every player
>     1380 endif of DE_AVAILABLE
>     1383-1392 create_object SHEEP for every player
>     1395-1403 create_object BOAR for every player
>     1407-1413 create_object DORADO
>     1414-1420 create_object MARLIN1
>     1423-1428 create_object MAP_REVEALER for every player
>     1429 #const ROCK_KOTH 40
>     1430-1435 create_object MAP_REVEALER for every player
>     1436-1447 create_object GOLD
>     1448-1458 if NO_CENTER / else: OUTLAW
>     1461-1465 create_object MACAW
>     1469-1481 create_object SEA_ROCKS_1
>     1483-1495 create_object SEA_ROCKS_2
>     1497-1533 if DE_AVAILABLE / else: SEA_ROCKS_2, SEA_ROCKS_1, SHIPWRECK, SHIPWRECK2
>   1533 endif of DE_AVAILABLE
>
> Names that exist: ROCK_KOTH = 40, REED_TREE = 1350, FLAT_BOAT = 438, ICE_PATCH = 728, OUTLAW = 158, PERCH_FISH = 53, JUNK_SHIP = 15, SEA_TOWER = 785, DLC_WETBEACH = 107, NO_CENTER, 2v2v2v2, 4v4, 2v2v2, 3v3, 12%_H, 12%_G.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 1313:
```rms
create_object OAKTREE
{
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 3
  min_distance_group_placement 1
  resource_delta 30000
  second_object HAY_STACK
  find_closest
}
```

---

### 256

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 15,812 characters in 785 lines. What stands where:
> 2-48 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 49-60 <LAND_GENERATION>: 1 blocks, 0 `if`
> 61-119 <TERRAIN_GENERATION>: 4 blocks, 2 `if`
> 120-785 <OBJECTS_GENERATION>: 25 blocks, 28 `if`
>
> Names that exist: GROUND = 12, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 59:
```rms
<ELEVATION_GENERATION>
create_elevation 2
{
  base_terrain GROUND
  number_of_tiles 2500
  number_of_clumps 24
  set_scale_by_groups
}
```

---

### 257

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more. I think of this: placeholder forest, 100 percent in 512 clumps.
>
> The script has 228,634 characters in 8,359 lines. What stands where:
> 1-1922 before the first section: 0 blocks, 75 `if`
> 1923-2235 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2236-2338 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2339-2369 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2370-2404 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2405-4629 <TERRAIN_GENERATION>: 193 blocks, 20 `if`
>   2406-2422 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   2424-2431 create_terrain PLACEHOLDER_FOREST
>   2433-2440 create_terrain SPAWN_TERRAIN
>   2442-2448 create_terrain TRANSITION_TERRAIN
>   2451-2458 create_terrain SPAWN_TERRAIN
>   2460-2467 create_terrain TRANSITION_TERRAIN
>   2469-2476 create_terrain MANGROVE_TERRAIN
>   2478-2486 create_terrain BASE_FOREST
>   2488 #define INDEPENDENT_FOREST
>   2491 #define AVOID_SPAWN_SPECIFIC
>   2498 if SECURE_FOREST
>     2499-2543 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>     2545-2578 if INDEPENDENT_FOREST / else
>     2580-2596 if ONE_GENERATION: REPLACE_A
>     2598-2614 if TWO_GENERATION: REPLACE_B
>     2616-2632 if THREE_GENERATION: REPLACE_C
>     2634-2650 if FOUR_GENERATION: REPLACE_D
>     2652-2668 if FIVE_GENERATION: REPLACE_E
>     2670-2686 if SIX_GENERATION: REPLACE_F
>     2688-2704 if SEVEN_GENERATION: REPLACE_G
>     2706-2722 if EIGHT_GENERATION: REPLACE_H
>     2724-2730 create_terrain ORIGIN_PLACEHOLDER
>     2732-2738 create_terrain ORIGIN_PLACEHOLDER
>     2740-2746 create_terrain ORIGIN_PLACEHOLDER
>     2748-2754 create_terrain ORIGIN_PLACEHOLDER
>     2756-2762 create_terrain ORIGIN_PLACEHOLDER
>     2764-2770 create_terrain ORIGIN_PLACEHOLDER
>     2772-2778 create_terrain ORIGIN_PLACEHOLDER
>     2780-2786 create_terrain ORIGIN_PLACEHOLDER
>     2788-2794 create_terrain ORIGIN_PLACEHOLDER
>     2796-2802 create_terrain ORIGIN_PLACEHOLDER
>     2804-2810 create_terrain ORIGIN_PLACEHOLDER
>     2812-2818 create_terrain ORIGIN_PLACEHOLDER
>     2820-2826 create_terrain ORIGIN_PLACEHOLDER
>     2828-2834 create_terrain ORIGIN_PLACEHOLDER
>     2836-2842 create_terrain ORIGIN_PLACEHOLDER
>     2844-2850 create_terrain ORIGIN_PLACEHOLDER
>     2852-2858 create_terrain ORIGIN_PLACEHOLDER
>     2860-2866 create_terrain ORIGIN_PLACEHOLDER
>     2868-2874 create_terrain ORIGIN_PLACEHOLDER
>     2876-2882 create_terrain ORIGIN_PLACEHOLDER
>     2884-2890 create_terrain ORIGIN_PLACEHOLDER
>     2892-2898 create_terrain ORIGIN_PLACEHOLDER
>     2900-2906 create_terrain ORIGIN_PLACEHOLDER
>     2908-2914 create_terrain ORIGIN_PLACEHOLDER
>   ... more ...
> 4630-8359 <OBJECTS_GENERATION>: 119 blocks, 64 `if`
>
> Names that exist: PLACEHOLDER_FOREST = 65, TRANSITION_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF.
>
> Actor areas that are taken: 1010 (PH_GENERIC_OFF), 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 2449:
```rms
  create_terrain PLACEHOLDER_FOREST
  {
    base_terrain TRANSITION_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    spacing_to_other_terrain_types 3
  }
```

---

[Next page](grow_v1_13.md)
