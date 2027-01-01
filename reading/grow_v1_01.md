# For the next class: a finished map grows, piece by piece, page 1 of 34

### 1

> **They ask:** On Medium it is right, but it does not change with the size of the map. Mend that.
>
> > *[Map of 12,174 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_terrain GROUND
{
  base_terrain WOODS
  land_percent 100
  number_of_clumps 1000
    spacing_to_other_terrain_types 62

}
```

and put this in its place:

```rms
create_terrain GROUND
{
  base_terrain WOODS
  land_percent 100
  number_of_clumps 1000
if TINY_MAP
    spacing_to_other_terrain_types 40
elseif SMALL_MAP
    spacing_to_other_terrain_types 51
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 62
elseif LARGE_MAP
    spacing_to_other_terrain_types 73
elseif HUGE_MAP
    spacing_to_other_terrain_types 84
elseif GIGANTIC_MAP
    spacing_to_other_terrain_types 95
endif

}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 2

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: grass3, 7 percent in 9 clumps; leaves, 3 percent in 26 clumps; leaves, 1 percent in 40 clumps.
>
> The script has 15,228 characters in 725 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-42 <LAND_GENERATION>: 3 blocks, 0 `if`
> 43-55 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
>   45-53 create_terrain PINE_FOREST
> 56-70 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 71-725 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 54:
```rms
create_terrain GRASS3
{
  base_terrain          GRASS
  spacing_to_other_terrain_types 1
  land_percent                   7
  number_of_clumps               9
  set_avoid_player_start_areas
}

create_terrain LEAVES
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 1
  land_percent                   3
  number_of_clumps               26
}

create_terrain LEAVES
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 1
  land_percent                   1
  number_of_clumps               40
}
```

---

### 3

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There are no relics yet. Give monks something to do.
>
> The script has 21,292 characters in 782 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-108 <LAND_GENERATION>: 6 blocks, 0 `if`
> 109-128 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 129-220 <TERRAIN_GENERATION>: 40 blocks, 1 `if`
> 221-239 <CONNECTION_GENERATION>: 0 blocks, 1 `if`
> 240-782 <OBJECTS_GENERATION>: 36 blocks, 4 `if`
>   ... more ...
>   248-254 create_object DLC_ELEPHANT
>   257-260 create_object TOWN_CENTER for every player
>   262-271 create_object BLANKOBJECT for every player
>   272-281 create_object BLANKOBJECT for every player
>   282-291 create_object BLANKOBJECT for every player
>   292-301 create_object BLANKOBJECT for every player
>   302-311 create_object BLANKOBJECT for every player
>   312-321 create_object BLANKOBJECT for every player
>   323-331 create_object BLANKOBJECT for every player
>   333-339 create_object VILLAGER for every player
>   341-347 create_object SCOUT for every player
>   349-371 if REGICIDE: KING, VILLAGER, CASTLE
>   373-375 if EMPIRE_WARS
>   377-379 if INFINITE_RESOURCES / DEFEND_WONDER
>   382-395 create_object DLC_ORANGEBUSH for every player
>   398-417 create_object GOLD for every player
>   418-426 create_object BLANKOBJECT for every player
>   428-448 create_object GOLD for every player
>   450-472 create_object GOLD for every player
>   474-495 create_object STONE for every player
>   497-519 create_object STONE for every player
>   521 if DEATH_MATCH
>   522 else
>     525-535 create_object DLC_GOAT for every player
>     536-542 create_object DLC_GOAT for every player
>     545-556 create_object DLC_GOAT for every player
>     558-574 create_object DLC_OSTRICH for every player
>     576-592 create_object DLC_LION for every player
>   594 endif of DEATH_MATCH
>   601-605 create_object SHORE_FISH
>   606-611 create_object SALMON
>   614-643 create_object GOLD
>   646-679 create_object STONE
>   681 if DEATH_MATCH
>   682 else
>     684-707 if TINY_MAP / else: DLC_GOAT, DLC_OSTRICH
>     710-723 create_object DLC_LION
>     726-734 create_object PALMTREE for every player
>     735-743 create_object PALMTREE for every player
>   744 endif of DEATH_MATCH
>   747-757 create_object TREE_F
>   758-768 create_object TREE_I
>   771-774 create_object DLC_VULTURE
>   775-778 create_object HAWK
>   779-782 create_object FALCON
>
> Names that exist: DEATH_MATCH, BLANKOBJECT = 647, ONGRID_PLACEHOLDER_2 = 1613, FALCON = 1056, DRY_BUSH = 1365, REED_TREE = 1350, SAND = 79, PLACEHOLDER_1 = 16.
>
> Actor areas that are taken: 6009 (BLANKOBJECT), 6011 (BLANKOBJECT), 6013 (BLANKOBJECT), 6015 (BLANKOBJECT), 6017 (BLANKOBJECT), 6020 (BLANKOBJECT), 6023 (BLANKOBJECT), 14 (DLC_ORANGEBUSH), 12 (GOLD), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 598:
```rms
create_object RELIC {
  max_distance_to_other_zones 2
  avoid_forest_zone 2
  actor_area 6023
  min_distance_group_placement 1
  min_distance_to_players 25
  set_circular_placement
  if TINY_MAP
    number_of_objects 5
    temp_min_distance_group_placement 36
  elseif SMALL_MAP
    number_of_objects 5
    temp_min_distance_group_placement 39
  elseif MEDIUM_MAP
    number_of_objects 5
    temp_min_distance_group_placement 39
  elseif LARGE_MAP
    number_of_objects 7
    temp_min_distance_group_placement 49
  elseif HUGE_MAP
    number_of_objects 8
    temp_min_distance_group_placement 53
  else
    number_of_objects 999
    temp_min_distance_group_placement 53
  endif
}
```

---

### 4

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more. I think of this: pine forest, 9 percent in 25 clumps.
>
> The script has 17,641 characters in 878 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-36 <LAND_GENERATION>: 1 blocks, 0 `if`
> 37-63 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
>   39-46 create_terrain GRASS3
>   47-52 dice: 2 chances
>   54 {
>   55 land_percent 4
>   56 number_of_clumps 30
>   57 clumping_factor 100
>   58 spacing_to_other_terrain_types 4
>   59 set_avoid_player_start_areas
>   60 set_scale_by_groups
>   61 }
> 64-94 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 95-878 <OBJECTS_GENERATION>: 24 blocks, 30 `if`
>
> Names that exist: FOREST__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 62:
```rms
  create_terrain PINE_FOREST
  {
  base_terrain GRASS3
    land_percent 9
    number_of_clumps 25
    clumping_factor 100
    spacing_to_other_terrain_types 2
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

---

### 5

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It is too safe out there. Add wild beasts. I think of this: wolf: 2 for every player, at least 32 tiles from the players.
>
> The script has 6,978 characters in 435 lines. What stands where:
> 5-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-59 <LAND_GENERATION>: 3 blocks, 1 `if`
> 60-103 <TERRAIN_GENERATION>: 2 blocks, 1 `if`
> 104-421 <OBJECTS_GENERATION>: 21 blocks, 2 `if`
>   106-166 if DESERT_MAP / else: PALMTREE, OAKTREE
>   168-174 create_object TOWN_CENTER for every player
>   176-181 create_object VILLAGER for every player
>   183-189 create_object SCOUT for every player
>   191-215 if REGICIDE: VILLAGER, KING, CASTLE
>   217-225 create_object SHEEP for every player
>   227-237 create_object SHEEP for every player
>   239-248 create_object DEER for every player
>   250-259 create_object BOAR for every player
>   261-269 create_object BOAR for every player
>   271-281 create_object FORAGE for every player
>   283-294 create_object GOLD for every player
>   296-307 create_object GOLD for every player
>   309-320 create_object GOLD for every player
>   322-333 create_object STONE for every player
>   335-346 create_object STONE for every player
>   348-358 create_object GOLD
>   360-370 create_object STONE
>   372-378 create_object RELIC
>   381-387 create_object SHORE_FISH
>   389-396 create_object DORADO
>   398-408 create_object SHEEP for every player
>   410-420 create_object WOLF
> 422-435 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: DESERT_MAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 379:
```rms
create_object WOLF
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 32
max_distance_to_players 45
temp_min_distance_group_placement 10
}
```

---

### 6

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hills, so that high ground counts.
>
> The script has 44,619 characters in 1,273 lines. What stands where:
> 1-69 before the first section: 0 blocks, 2 `if`
> 70-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-235 <LAND_GENERATION>: 1 blocks, 9 `if`
> 236-239 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 240-373 <TERRAIN_GENERATION>: 31 blocks, 0 `if`
> 374-390 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 391-1273 <OBJECTS_GENERATION>: 23 blocks, 4 `if`
>
> Names that exist: BASE_TERRAIN = 76, AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, PREDATOR_GROUPS = 0, STONE_SECONDARY, STONE_PRIMARY, GOLD_TERTIARY, GOLD_SECONDARY, GOLD_PRIMARY, FORAGE_BUSH_PRIMARY, CAPTURE_RANDOM, REGICIDE_SAFE, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20, RESOURCE_SPACING_DEFAULT = 12.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1021 (STONE), 11021 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 234:
```rms
<ELEVATION_GENERATION>
  create_elevation 5
  {
    enable_balanced_elevation
    base_terrain BASE_TERRAIN

    number_of_tiles (6144 * MAPSCALE_AREA)
    number_of_clumps (32 * MAPSCALE_AREA)
  }
```

---

### 7

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the land some height.
>
> The script has 15,252 characters in 758 lines. What stands where:
> 2-24 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 25-48 <LAND_GENERATION>: 2 blocks, 0 `if`
> 49-97 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
> 98-758 <OBJECTS_GENERATION>: 24 blocks, 28 `if`
>
> Names that exist: GROUND = 6, PALM__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 47:
```rms
<ELEVATION_GENERATION>
create_elevation 3
{
  base_terrain GROUND
  number_of_tiles 10000
  number_of_clumps 10000
  set_scale_by_groups
}
create_elevation 7
{
  base_terrain GROUND
  number_of_tiles 10000
  number_of_clumps 48
  set_scale_by_groups
if TINY_MAP
    spacing 2
elseif SMALL_MAP
    spacing 3
elseif MEDIUM_MAP
    spacing 4
elseif LARGE_MAP
    spacing 5
elseif HUGE_MAP
    spacing 6
elseif GIGANTIC_MAP
    spacing 7
endif

}
```

---

### 8

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more.
>
> The script has 258,321 characters in 9,351 lines. What stands where:
> 1-1919 before the first section: 0 blocks, 75 `if`
> 1920-2232 <PLAYER_SETUP>: 0 blocks, 8 `if`
> 2233-2262 <LAND_GENERATION>: 1 blocks, 0 `if`
> 2263-2322 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 2323-2363 <CLIFF_GENERATION>: 0 blocks, 2 `if`
> 2364-5075 <TERRAIN_GENERATION>: 256 blocks, 20 `if`
>   ... more ...
>         3145-3151 create_terrain PLACEHOLDER_TERRAIN
>         3153-3159 create_terrain PLACEHOLDER_TERRAIN
>         3161-3167 create_terrain PLACEHOLDER_TERRAIN
>         3169-3175 create_terrain PLACEHOLDER_TERRAIN
>         3177-3183 create_terrain PLACEHOLDER_TERRAIN
>         3185-3191 create_terrain PLACEHOLDER_TERRAIN
>         3193-3199 create_terrain PLACEHOLDER_TERRAIN
>         3201-3207 create_terrain PLACEHOLDER_TERRAIN
>         3209-3215 create_terrain PLACEHOLDER_TERRAIN
>         3217-3223 create_terrain PLACEHOLDER_TERRAIN
>         3225-3231 create_terrain PLACEHOLDER_TERRAIN
>         3233-3239 create_terrain PLACEHOLDER_TERRAIN
>         3241-3247 create_terrain PLACEHOLDER_TERRAIN
>         3249-3255 create_terrain PLACEHOLDER_TERRAIN
>         3257-3263 create_terrain PLACEHOLDER_TERRAIN
>         3265-3271 create_terrain PLACEHOLDER_TERRAIN
>         3273-3279 create_terrain PLACEHOLDER_TERRAIN
>         3281-3287 create_terrain PLACEHOLDER_TERRAIN
>         3289-3295 create_terrain PLACEHOLDER_TERRAIN
>         3297-3303 create_terrain PLACEHOLDER_TERRAIN
>       3304 endif of INVALID_FOREST
>       3306 if VALID_FOREST
>         3308-3327 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3329-3372 create_terrain SPAWN_FOREST
>         3374-3393 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3395-3438 create_terrain SPAWN_FOREST
>         3440-3459 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3461-3504 create_terrain SPAWN_FOREST
>         3506-3525 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3527-3570 create_terrain SPAWN_FOREST
>         3572-3591 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3593-3636 create_terrain SPAWN_FOREST
>         3638-3657 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3659-3702 create_terrain SPAWN_FOREST
>         3704-3723 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>         3725-3768 create_terrain SPAWN_FOREST
>         3770-3789 if ENABLE_EXTRA_CLUMP: EXTRA_CLUMP_TERRAIN
>       3790 else
>         3791-3829 create_terrain SPAWN_FOREST
>       3830 endif of VALID_FOREST
>       3832 if DEBUG_MODE
>       3833 else
>         3834-3839 create_terrain SPAWN_TERRAIN
>         3841-3846 create_terrain SPAWN_TERRAIN
>         3848-3853 create_terrain SPAWN_TERRAIN
>   ... more ...
> 5076-9351 <OBJECTS_GENERATION>: 138 blocks, 62 `if`
>
> Names that exist: AVOID_SPAWN_SPECIFIC, REPLACE_A = 84, SPAWN_FOREST = 48, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 501 (PH_GENERIC_ON), 502 (PH_GENERIC_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 3306:
```rms
        create_terrain SPAWN_FOREST
        {
          base_terrain REPLACE_A

          if TEAMS_CONNECTED
            number_of_tiles 549
            number_of_clumps 9
            set_scale_by_groups
          else
            if DYNAMIC_SIZE
              if MEDIUM_MAP
                number_of_tiles 730
                number_of_clumps 12
              elseif LARGE_MAP
                number_of_tiles 691
                number_of_clumps 12
              elseif HUGE_MAP
                number_of_tiles 653
                number_of_clumps 11
              elseif LUDIKRIS_MAP
                number_of_tiles 3072
                number_of_clumps 48
              else
                number_of_tiles 768
                number_of_clumps 12
              endif
            else
              number_of_tiles 768
              number_of_clumps 12
            endif
          endif

          if AVOID_SPAWN
            set_avoid_player_start_areas
          endif

          if AVOID_SPAWN_SPECIFIC
            set_avoid_player_start_areas 12
          endif

          if ENABLE_AVOIDANCE
            spacing_to_other_terrain_types 0
          endif
        }
```

---

### 9

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: placeholder terrain, 100 percent in 512 clumps; base terrain, 2 percent in 32 clumps; first transition, 100 percent in 512 clumps; placeholder terrain, 100 percent in 512 clumps; base terrain, 2 percent in 32 clumps.
>
> The script has 219,440 characters in 7,913 lines. What stands where:
> 1-1927 before the first section: 0 blocks, 75 `if`
> 1928-2240 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2241-2891 <LAND_GENERATION>: 14 blocks, 0 `if`
> 2892-2957 <ELEVATION_GENERATION>: 3 blocks, 0 `if`
> 2958-2992 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 2993-3800 <TERRAIN_GENERATION>: 84 blocks, 1 `if`
>   2994-3010 if THEME_AMERICAN / THEME_COLD / THEME_AFRICAN / THEME_EASTERN / THEME_TROPICAL / ...
>   3012-3019 create_terrain PLACEHOLDER_TERRAIN
>   3021-3028 create_terrain BASE_TERRAIN
>   3030-3036 create_terrain MIDDLE_TERRAIN
>   3038-3045 create_terrain PLACEHOLDER_TERRAIN
>   3047-3054 create_terrain BASE_TERRAIN
>   3056-3063 create_terrain MIDDLE_TERRAIN
>   3066-3072 create_terrain FIRST_TRANSITION
>   3074-3096 create_terrain SECOND_TRANSITION
>   3098-3105 create_terrain PLACEHOLDER_TERRAIN
>   3107-3114 create_terrain FIRST_TRANSITION
>   3116-3122 create_terrain SECOND_TRANSITION
>   3124-3131 create_terrain PLACEHOLDER_TERRAIN
>   3133-3140 create_terrain FIRST_TRANSITION
>   3142-3148 create_terrain SECOND_TRANSITION
>   3150-3172 create_terrain OUTSIDE_TERRAIN
>   3174-3181 create_terrain PLACEHOLDER_TERRAIN
>   3183-3190 create_terrain SECOND_TRANSITION
>   3192-3198 create_terrain OUTSIDE_TERRAIN
>   3200-3207 create_terrain PLACEHOLDER_TERRAIN
>   3209-3216 create_terrain SECOND_TRANSITION
>   3218-3224 create_terrain OUTSIDE_TERRAIN
>   3226-3233 create_terrain BASE_TERRAIN
>   3235-3242 create_terrain OUTSIDE_TERRAIN
>   3244-3252 create_terrain POND_TERRAIN
>   3254-3262 create_terrain POND_TERRAIN
>   3264-3272 create_terrain POND_TERRAIN
>   3274-3282 create_terrain POND_TERRAIN
>   3284 if COLLAPSE
>     3285-3292 create_terrain POND_OVERLAY
>     3294-3301 create_terrain POND_OVERLAY
>     3303-3310 create_terrain POND_OVERLAY
>     3312-3319 create_terrain POND_OVERLAY
>     3321-3328 create_terrain POND_OVERLAY
>     3330-3337 create_terrain POND_OVERLAY
>     3339-3346 create_terrain POND_OVERLAY
>     3348-3355 create_terrain POND_OVERLAY
>     3357-3364 create_terrain POND_OVERLAY
>     3366-3373 create_terrain POND_OVERLAY
>     3375-3382 create_terrain POND_OVERLAY
>     3384-3391 create_terrain POND_OVERLAY
>     3393-3400 create_terrain POND_OVERLAY
>     3402-3409 create_terrain POND_OVERLAY
>     3411-3418 create_terrain POND_OVERLAY
>     3420-3427 create_terrain POND_OVERLAY
>   ... more ...
> 3801-7913 <OBJECTS_GENERATION>: 135 blocks, 62 `if`
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, WATER_A = 1, MIDDLE_TERRAIN = 76, FIRST_TRANSITION = 3, BASE_TERRAIN = 0, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B.
>
> Actor areas that are taken: 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 501 (PH_LAND_ON), 503 (PH_WATER_ON), 504 (PH_WATER_ON), 505 (MOUNTAIN_GRASS_A), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 3064:
```rms
  create_terrain WATER_A
  {
    base_terrain MIDDLE_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups

    if TINY_MAP
      spacing_to_other_terrain_types 8
    elseif SMALL_MAP
      spacing_to_other_terrain_types 10
    elseif MEDIUM_MAP
      spacing_to_other_terrain_types 12
    elseif LARGE_MAP
      spacing_to_other_terrain_types 14
    elseif HUGE_MAP
      spacing_to_other_terrain_types 15
    elseif GIGANTIC_MAP
      spacing_to_other_terrain_types 17
    elseif LUDIKRIS_MAP
      spacing_to_other_terrain_types 34
    endif
  }

  create_terrain PLACEHOLDER_TERRAIN
  {
    base_terrain FIRST_TRANSITION
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    spacing_to_other_terrain_types 3
  }

  create_terrain BASE_TERRAIN
  {
    base_terrain FIRST_TRANSITION
    land_percent 2
    number_of_clumps 32
    set_scale_by_groups
    terrain_mask 1
  }

  create_terrain FIRST_TRANSITION
  {
    base_terrain PLACEHOLDER_TERRAIN
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
  }

  create_terrain PLACEHOLDER_TERRAIN
  {
    base_terrain FIRST_TRANSITION
    land_percent 100
    number_of_clumps 512
    set_scale_by_groups
    spacing_to_other_terrain_types 5
  }

  create_terrain BASE_TERRAIN
  {
    base_terrain FIRST_TRANSITION
    land_percent 2
    number_of_clumps 32
    set_scale_by_groups
    terrain_mask 1
  }
```

---

### 10

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The players have too little gold or stone at home. Help them, all alike. I think of this: gold, as many as find room for every player, at least 35 tiles from the players; stone, as many as find room for every player, at least 36 tiles from the players.
>
> The script has 18,732 characters in 918 lines. What stands where:
> 1-5 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 6-19 <LAND_GENERATION>: 1 blocks, 0 `if`
> 20-918 <OBJECTS_GENERATION>: 89 blocks, 1 `if`
>   ... more ...
>   130-139 create_object REED_TREE for every player
>   140-149 create_object FORAGE for every player
>   150-159 create_object GOLD for every player
>   160-169 create_object STONE for every player
>   170-179 create_object REED_TREE for every player
>   180-189 create_object FORAGE for every player
>   190-199 create_object GOLD for every player
>   200-209 create_object STONE for every player
>   210-219 create_object REED_TREE for every player
>   220-229 create_object FORAGE for every player
>   230-239 create_object GOLD for every player
>   240-249 create_object STONE for every player
>   250-259 create_object REED_TREE for every player
>   260-269 create_object FORAGE for every player
>   270-279 create_object GOLD for every player
>   280-289 create_object STONE for every player
>   290-299 create_object REED_TREE for every player
>   300-309 create_object FORAGE for every player
>   310-319 create_object GOLD for every player
>   320-329 create_object STONE for every player
>   330-339 create_object REED_TREE for every player
>   340-349 create_object FORAGE for every player
>   350-359 create_object REED_TREE for every player
>   360-369 create_object FORAGE for every player
>   370-379 create_object GOLD for every player
>   380-389 create_object STONE for every player
>   390-399 create_object REED_TREE for every player
>   400-409 create_object FORAGE for every player
>   410-419 create_object GOLD for every player
>   420-429 create_object STONE for every player
>   430-439 create_object REED_TREE for every player
>   440-449 create_object FORAGE for every player
>   450-459 create_object GOLD for every player
>   460-469 create_object STONE for every player
>   470-479 create_object REED_TREE for every player
>   480-489 create_object FORAGE for every player
>   490-499 create_object GOLD for every player
>   500-509 create_object STONE for every player
>   510-519 create_object REED_TREE for every player
>   520-529 create_object FORAGE for every player
>   530-539 create_object GOLD for every player
>   540-549 create_object STONE for every player
>   550-559 create_object REED_TREE for every player
>   560-569 create_object FORAGE for every player
>   570-579 create_object GOLD for every player
>   ... more ...
>
> Names that exist: REED_TREE = 1350.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 349:
```rms
create_object GOLD
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 35
  max_distance_to_players 35
  resource_delta -700
}
create_object STONE
{
  number_of_objects 9320
  set_place_for_every_player
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players 36
  max_distance_to_players 36
  resource_delta -250
}
```

---

### 11

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The early food is thin. Add game near every town. I think of this: ibex: 2 groups of 2 for every player, at least 15 tiles from the players.
>
> The script has 24,670 characters in 954 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-487 <LAND_GENERATION>: 19 blocks, 2 `if`
> 488-512 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 513-615 <TERRAIN_GENERATION>: 45 blocks, 0 `if`
> 616-671 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 672-954 <OBJECTS_GENERATION>: 25 blocks, 1 `if`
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
>   823-831 create_object DLC_DEADTREE for every player
>   835-846 create_object STONE
>   848-856 create_object STONE
>   858-868 create_object GOLD
>   870-876 create_object RELIC
>   878-888 create_object GOLD
>   890-895 create_object DLC_BEAR
>   897-903 create_object DEER
>   906-914 create_object OLIVE_TREE
>   915-923 create_object CYPRESS_TREE
>   924-932 create_object ITALIAN_PINETREE
>   934-937 create_object DLC_STORK
>   942-947 create_object DLC_BOXTURTLE
>   948-954 create_object FISH_PERCH
>
> Names that exist: ASSIGN_LAND_9, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_8, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, BALANCED_TEAMS, T1_DOWN, T1_UP, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 821:
```rms
create_object DLC_IBEX {
  number_of_objects 2
  number_of_groups 2
  group_placement_radius 3
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_group_placement 2
  temp_min_distance_group_placement 10
  avoid_actor_area 14 /* berries */
  terrain_to_place_on DESERT
  min_distance_to_players 15
  find_closest
  set_circular_placement
}
```

---

### 12

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every player should have a herd. I think of this: sheep: 4 for every player, at least 4 tiles from the players; sheep: 2 groups of 2 for every player, at least 13 tiles from the players.
>
> The script has 13,499 characters in 574 lines. What stands where:
> 1-37 before the first section: 0 blocks, 1 `if`
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-81 <LAND_GENERATION>: 2 blocks, 0 `if`
> 82-173 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 174-574 <OBJECTS_GENERATION>: 23 blocks, 3 `if`
>   176-179 create_object TOWN_CENTER for every player
>   181 #const WALL_TYPE 72
>   183-192 create_object WALL_TYPE for every player
>   194-200 create_object VILLAGER for every player
>   202-208 create_object SCOUT for every player
>   210-233 if REGICIDE: KING, VILLAGER, CASTLE
>   235-258 if LUDIKRIS_MAP / else: RELIC
>   261-274 create_object FORAGE for every player
>   277-291 create_object GOLD for every player
>   294-308 create_object GOLD for every player
>   311-326 create_object GOLD for every player
>   329-345 create_object STONE for every player
>   348-365 create_object STONE for every player
>   368-377 create_object BOAR for every player
>   379-394 create_object DEER for every player
>   397-405 create_object STRAGGLER_A for every player
>   406-414 create_object STRAGGLER_B for every player
>   416-423 create_object STRAGGLER_A for every player
>   425-432 create_object STRAGGLER_B for every player
>   437-450 if 2_PLAYER_GAME / else: FORAGE
>   453-490 create_object GOLD
>   493-530 create_object STONE
>   532-535 create_object HAWK
>   537-545 create_object WOLF
>   547-560 create_object WOLF
>   562-567 create_object STRAGGLER_A
>   569-574 create_object STRAGGLER_B
>
> Names that exist: WALL_TYPE = 72, TERTIARY_LAND_PATCH = 3, SECONDARY_LAND_PATCH = 9, PRIMARY_LAND_PATCH = 6, CENTER_TERRAIN_TYPE = 0, LAND_BASE_TILE = 9, STRAGGLER_B = 349, FOREST_PATCH = 10, STRAGGLER_A = 349, BASE_FOREST = 10, UNDERBRUSH = 71, GRASS_OTHER = 16, ALPINE_MAP, ASIAN_MAP.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 366:
```rms
/* starting sheep */
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 6
  set_circular_placement
}

/* other sheep */
create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 17
  avoid_forest_zone 2
  min_distance_group_placement 1
}
```

---

### 13

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if NOMAD_START / else`. Let this follow the number of players.
>
> The script has 28,890 characters in 949 lines. What stands where:
> 1-83 before the first section: 0 blocks, 2 `if`
> 84-102 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 103-185 <LAND_GENERATION>: 3 blocks, 0 `if`
> 186-222 <ELEVATION_GENERATION>: 4 blocks, 0 `if`
> 223-226 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 227-592 <TERRAIN_GENERATION>: 104 blocks, 0 `if`
> 593-949 <OBJECTS_GENERATION>: 11 blocks, 6 `if`
>   594 if TERRAIN_DEBUGGING
>   595 else
>     596 #define PRELIMINARIES
>     597-644 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     646 #include_drs includes/town_centres.inc
>     647 #include_drs includes/villagers.inc
>     648 #include_drs includes/scouts.inc
>     649 #include_drs includes/walls.inc
>     651 #include_drs includes/defend_wonder.inc
>     652 #include_drs includes/regicide.inc
>     653 #include_drs includes/capture_relic.inc
>     655-701 if NOMAD_START / else
>     703-726 if INFINITE_RESOURCES / else: FORAGE_BUSH
>     728-734 if DEATH_MATCH / else
>     736 #include_drs includes/neritic.inc
>     737 #include_drs includes/oysters.inc
>     739-758 create_object PLACEHOLDER_WATER_TILE
>     760-778 create_object PLACEHOLDER_WATER_TILE
>     780 #const SALTWATER_COUNT 0
>     782 #include_drs includes/aquatic_saltwater.inc
>     784-789 if DEATH_MATCH / else
>     791 #define RELIC_TYPE_UNRESTRICTED
>     792 #const RELIC_ZONE_DISTANCE 4
>     793 #const RELIC_FOREST_DISTANCE 2
>     794 #const RELIC_CLIFF_DISTANCE 2
>     795 #const RELIC_EDGE_DISTANCE 4
>     796 #const RELIC_ACTOR_AREA_RADIUS 2
>     798-830 create_object RELIC
>     832 #include_drs includes/remote_resources.inc
>     834 #define EXTRA_STUFF
>     835 if EXTRA_STUFF
>       836-846 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       848 #define AESTHETICS
>       849 if AESTHETICS
>         850-854 create_object BIRD_A
>         856-860 create_object BIRD_B
>         862-875 create_object SEA_ROCKS_A
>         877-890 create_object SEA_ROCKS_B
>         892-904 create_object PLANT_BUSH
>         906-918 create_object PLANT_FLOWERS
>         920-932 create_object PLANT_LAVENDER
>         934-946 create_object PLANT_SHRUB
>       947 endif of AESTHETICS
>     948 endif of EXTRA_STUFF
>   949 endif of TERRAIN_DEBUGGING
>
> Names that exist: HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 5, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 2, HERDABLE_STARTING_COUNT_FOUR, STONE_ADDITIONAL, STONE_ADDITIONAL_CAA_A = 7000, STONE_ADDITIONAL_DISTANCE = 36, STONE_SECONDARY, STONE_SECONDARY_CAA_A = 7000, STONE_PRIMARY, GOLD_ADDITIONAL, GOLD_ADDITIONAL_CAA_A = 7000, GOLD_ADDITIONAL_DISTANCE = 36, GOLD_TERTIARY, GOLD_TERTIARY_CAA_A = 7000, GOLD_SECONDARY, GOLD_SECONDARY_CAA_A = 7000, GOLD_PRIMARY, FORAGE_BUSH_PRIMARY.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 1230 (PLACEHOLDER_WATER_TILE), 1500 (RELIC), 8000 (SEA_ROCKS_A), 8001 (PLANT_BUSH).
>
> Lines 655 to 701:
> ```rms
> if NOMAD_START
> else
>       #include_drs includes/stragglers.inc
>
>       #define FORAGE_BUSH_PRIMARY
>       #define GOLD_PRIMARY
>
>       #const GOLD_SECONDARY_CAA_A 7000 /* Map Centre */
>       #define GOLD_SECONDARY
>
>       #const GOLD_TERTIARY_CAA_A 7000 /* Map Centre */
>       #define GOLD_TERTIARY
>         #const GOLD_ADDITIONAL_DISTANCE 36
>         #const GOLD_ADDITIONAL_CAA_A 7000
>
>       #define GOLD_ADDITIONAL
>
>       #define STONE_PRIMARY
>
>       #const STONE_SECONDARY_CAA_A 7000 /* Map Centre */
>       #define STONE_SECONDARY
>         #const STONE_ADDITIONAL_DISTANCE 36
>         #const STONE_ADDITIONAL_CAA_A 7000
>
>       #define STONE_ADDITIONAL
>
>       #include_drs includes/starting_resources.inc
> if DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>         #define HERDABLE_STARTING_COUNT_FOUR
>
>         #include_drs includes/herdable_starting.inc
>         #include_drs includes/herdable.inc
>
>         #const HUNTABLE_COUNT 2
>         #const HUNTABLE_GROUPS 1
>
>         #const HUNTABLE_SMALL_COUNT 5
>         #const HUNTABLE_SMALL_GROUPS 1
>
>         #include_drs includes/huntable.inc
>         #include_drs includes/lureable.inc
>         #include_drs includes/furbearers.inc
> endif
>
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 655 to 701:
```rms
    if NOMAD_START
    else
      #include_drs includes/stragglers.inc

      #define FORAGE_BUSH_PRIMARY
      #define GOLD_PRIMARY

      #const GOLD_SECONDARY_CAA_A 7000 /* Map Centre */
      #define GOLD_SECONDARY

      #const GOLD_TERTIARY_CAA_A 7000 /* Map Centre */
      #define GOLD_TERTIARY

      if 2_PLAYER_GAME
        #define GOLD_ADDITIONAL_DISTANCE 4
        #const GOLD_ADDITIONAL_PLACEMENT_ID 7001
        #const GOLD_ADDITIONAL_CAA_A 7002
      else
        #const GOLD_ADDITIONAL_DISTANCE 36
        #const GOLD_ADDITIONAL_CAA_A 7000
      endif

      #define GOLD_ADDITIONAL

      #define STONE_PRIMARY

      #const STONE_SECONDARY_CAA_A 7000 /* Map Centre */
      #define STONE_SECONDARY

      if 2_PLAYER_GAME
        #define STONE_ADDITIONAL_DISTANCE 4
        #const STONE_ADDITIONAL_PLACEMENT_ID 7001
        #const STONE_ADDITIONAL_CAA_A 7002
      else
        #const STONE_ADDITIONAL_DISTANCE 36
        #const STONE_ADDITIONAL_CAA_A 7000
      endif

      #define STONE_ADDITIONAL

      #include_drs includes/starting_resources.inc

      if DEATH_MATCH
      elseif INFINITE_RESOURCES
      else
        #define HERDABLE_STARTING_COUNT_FOUR

        #include_drs includes/herdable_starting.inc
        #include_drs includes/herdable.inc

        #const HUNTABLE_COUNT 2
        #const HUNTABLE_GROUPS 1

        #const HUNTABLE_SMALL_COUNT 5
        #const HUNTABLE_SMALL_GROUPS 1

        #include_drs includes/huntable.inc
        #include_drs includes/lureable.inc
        #include_drs includes/furbearers.inc
      endif
    endif
```

---

### 14

> **They ask:** Add woods.
>
> > *[Map of 3,797 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain FOREST
{
base_terrain LEAVES
land_percent 100
spacing_to_other_terrain_types 2
}

create_terrain FOREST
{
base_terrain LEAVES
land_percent 100
spacing_to_other_terrain_types 2
}

create_terrain FOREST
{
base_terrain LEAVES
land_percent 100
spacing_to_other_terrain_types 2
}

create_terrain FOREST
{
base_terrain LEAVES
land_percent 100
spacing_to_other_terrain_types 2
}

create_terrain FOREST
{
base_terrain GRASS
land_percent 7
number_of_clumps 14
clumping_factor 100
spacing_to_other_terrain_types 5
set_avoid_player_start_areas
set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** Now this: Every player should have a herd. I think of this: sheep: 4 for every player, at least 9 tiles from the players; sheep: 2 groups of 2 for every player, at least 14 tiles from the players.

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

```rms
create_object SHEEP
{
number_of_objects 4
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 9
max_distance_to_players 10
}

create_object SHEEP
{
number_of_objects 2
number_of_groups  2
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 14
max_distance_to_players 21
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Good. The water is empty. Put fish into it. I think of this: shore fish: 25; salmon: 20.

**Vitruvius:** After the block `create_object RELIC`, put this in:

```rms
create_object SHORE_FISH
{
number_of_objects 25
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 4
min_distance_group_placement 3
}

create_object SALMON
{
number_of_objects 20
set_scaling_to_map_size
set_gaia_object_only
temp_min_distance_group_placement 5
min_distance_group_placement 3
terrain_to_place_on MED_WATER
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Good. Give the players something in the field to fight for. I think of this: gold: 2 groups of 3, at least 36 tiles from the players; stone: 3, at least 36 tiles from the players.

**Vitruvius:** After the block `create_object STONE`, put this in:

```rms
create_object GOLD
{
number_of_objects 3
number_of_groups 2
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 36
set_scaling_to_map_size
temp_min_distance_group_placement 22
min_distance_group_placement 10
}

create_object STONE
{
number_of_objects 3
number_of_groups 1
group_placement_radius 2
set_tight_grouping
set_gaia_object_only
min_distance_to_players 36
set_scaling_to_map_size
temp_min_distance_group_placement 26
min_distance_group_placement 10
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with the woods, the herds of the players, fish and mines in the field in their places:

> *[Map of 5,564 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 15

> **They ask:** Connect the players.
>
> > *[Map of 12,406 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 7`, put this in:

```rms
<CONNECTION_GENERATION>
create_connect_all_players_land
{
replace_terrain MED_WATER     GRASS
replace_terrain BEACH       GRASS
terrain_cost    MED_WATER     2
terrain_cost    BEACH    2
terrain_size    MED_WATER     3       0
terrain_size    BEACH    3       0
}
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 16

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 18,402 characters in 909 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-34 <LAND_GENERATION>: 2 blocks, 0 `if`
>   8 base_terrain WATER
>   10-20 create_land
>   22-32 create_player_lands
> 35-118 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 119-909 <OBJECTS_GENERATION>: 26 blocks, 29 `if`
>
> Names that exist: MUSTEKJOJO, MUSTEKNENE, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH.
>
> Lines 22 to 32:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 85
>   base_size 14
>   border_fuzziness 15
>   clumping_factor 8
>   set_zone_by_team
>     other_zone_avoidance_distance 18
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 22 to 32:
```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 85
  base_size 14
  border_fuzziness 15
  clumping_factor 8
  set_zone_by_team
if MEDIUM_MAP
    other_zone_avoidance_distance 18
elseif LARGE_MAP
    other_zone_avoidance_distance 22
elseif HUGE_MAP
    other_zone_avoidance_distance 24
elseif GIGANTIC_MAP
    other_zone_avoidance_distance 26
else
    other_zone_avoidance_distance 12
endif

}
```

---

### 17

> **They ask:** The herds are missing. Add them for every player.
>
> > *[Map of 4,960 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object SCOUT`, put this in:

```rms
create_object DLC_PIG
{
  number_of_objects             100
  number_of_groups 1
  set_place_for_every_player
   set_loose_grouping
   set_gaia_object_only
  min_distance_to_players       5
  max_distance_to_players       11
 }
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 18

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add hunting for each player. I think of this: boar: 2 for every player, at least 15 tiles from the players.
>
> The script has 187,575 characters in 11,972 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11283 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
> 11284-11294 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11295-11972 <OBJECTS_GENERATION>: 38 blocks, 12 `if`
>   ... more ...
>   11322-11326 create_object PH_NEUTRAL_OFF for every player
>   11327-11331 create_object PH_NEUTRAL_OFF for every player
>   11332-11336 create_object PH_NEUTRAL_OFF for every player
>   11337-11341 create_object PH_NEUTRAL_OFF for every player
>   11342-11346 create_object PH_NEUTRAL_OFF for every player
>   11347-11351 create_object PH_NEUTRAL_OFF for every player
>   11352-11356 create_object PH_NEUTRAL_OFF for every player
>   11360-11371 create_object ROCK2
>   11373-11377 create_object DLC_DEADTREE
>   11379-11387 create_object DLC_GRANARY for every player
>   11388-11394 create_object SHEEP for every player
>   11395-11397 create_object SHORE_FISH
>   11398 #const GRASS_PATCH_GREEN 301
>   11399-11405 create_object PLANT
>   11407-11413 if EW_DARK: EW_REVEALER
>   11415-11418 create_object TOWN_CENTER for every player
>   11420-11427 create_object SCOUT for every player
>   11429-11437 if EW_DARK / else: VILLAGER
>   11438-11462 if REGICIDE: KING, VILLAGER, CASTLE
>   11464-11510 if EW_DARK: PH_NEUTRAL_OFF
>   11512-11538 if EW_DARK: PH_NEUTRAL_OFF, HERDABLE_A
>   11540-11560 create_object HERDABLE_B for every player
>   11563-11616 if EW_DARK: PH_PLAYER_OFF
>   11618-11630 if EW_DARK: S_STRAGGLER
>   11632 if EW_DARK
>     11633-11635 dice: EQUALITY_A
>     11636-11638 dice: EQUALITY_B
>     11639-11641 dice: EQUALITY_C
>     11642-11644 if EQUALITY_A / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11645 {
>     11646 set_place_for_every_player
>     11647 actor_area_to_place_in 11
>     11648 place_on_forest_zone
>     11649 actor_area 2
>     11650 actor_area_radius 0
>     11651 avoid_actor_area 2
>     11652 }
>     11653-11655 if EQUALITY_B / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11656 {
>     11657 set_place_for_every_player
>     11658 actor_area_to_place_in 11
>     11659 place_on_forest_zone
>     11660 actor_area 2
>     11661 actor_area_radius 0
>     11662 avoid_actor_area 2
>   ... more ...
>
> Names that exist: FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218, LAZY_VILLAGER = 1285.
>
> Actor areas that are taken: 6010 (PH_NEUTRAL_OFF), 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 11561:
```rms
create_object BOAR
{
  set_place_for_every_player
  set_gaia_object_only
  number_of_objects 2
  find_closest
  temp_min_distance_group_placement 14
  min_distance_group_placement 1
  max_distance_to_other_zones 4
  avoid_forest_zone 2
  actor_area 30
  actor_area_radius 8
  min_distance_to_players 15
  set_circular_placement
  avoid_actor_area 7016 /* middle */
}
```

---

### 19

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 230,809 characters in 8,854 lines. What stands where:
> 1-1909 before the first section: 0 blocks, 75 `if`
> 1910-2212 <PLAYER_SETUP>: 0 blocks, 6 `if`
> 2213-2319 <LAND_GENERATION>: 4 blocks, 0 `if`
> 2320-2321 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2322-5405 <TERRAIN_GENERATION>: 290 blocks, 20 `if`
> 5406-8854 <OBJECTS_GENERATION>: 126 blocks, 49 `if`
>
> Names that exist: BEACH = 2, SLOPE_TERRAIN = 76, BASE_TERRAIN = 111, SPAWN_TERRAIN = 83, BEACH_TERRAIN = 109, AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (FLOWERS_A), 501 (PLANT_SHRUB_GREEN), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 5404:
```rms
<CONNECTION_GENERATION>

  create_connect_all_lands
  {
    terrain_size SLOPE_TERRAIN 1000 0
    terrain_size BASE_TERRAIN 1000 0
    terrain_size SPAWN_TERRAIN 1000 0

    replace_terrain BEACH BEACH_TERRAIN
    terrain_cost BEACH 1
    terrain_size BEACH 1000 0
  }
```

---

### 20

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add mines near every town. I think of this: stone: 3 for every player.
>
> The script has 36,991 characters in 922 lines. What stands where:
> 1-26 before the first section: 0 blocks, 0 `if`
> 27-53 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 54-254 <LAND_GENERATION>: 159 blocks, 1 `if`
> 255-258 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 259-409 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 410-448 <CONNECTION_GENERATION>: 3 blocks, 0 `if`
> 449-922 <OBJECTS_GENERATION>: 40 blocks, 4 `if`
>   ... more ...
>   500-506 create_object ONGRID_PLACEHOLDER_2 for every player
>   507-513 create_object ONGRID_PLACEHOLDER_2 for every player
>   514-520 create_object ONGRID_PLACEHOLDER_2 for every player
>   521-527 create_object ONGRID_PLACEHOLDER_2 for every player
>   528-534 create_object ONGRID_PLACEHOLDER_2 for every player
>   535-541 create_object ONGRID_PLACEHOLDER_2 for every player
>   542-548 create_object ONGRID_PLACEHOLDER_2 for every player
>   549-555 create_object ONGRID_PLACEHOLDER_2 for every player
>   556-562 create_object ONGRID_PLACEHOLDER_2 for every player
>   564-571 create_object VILLAGER for every player
>   572-574 if REGICIDE / else: KING, SCOUT
>   575 {
>   576 set_place_for_every_player
>   577 actor_area_to_place_in 1006
>   578 avoid_actor_area 777
>   579 max_distance_to_players 20
>   580 set_circular_placement
>   581 }
>   582-600 if REGICIDE: VILLAGER, CASTLE
>   602-645 if SINGLE_EYE / else: VILLAGER, KING, SCOUT, CASTLE
>   647-649 if EMPIRE_WARS
>   651-657 create_object MARLIN1
>   658-667 create_object DLC_MANGROVE_TREE for every player
>   668-677 create_object DLC_MANGROVE_TREE for every player
>   679-692 create_object DLC_ORANGEBUSH for every player
>   694-707 create_object GOLD for every player
>   709-723 create_object GOLD for every player
>   725-740 create_object STONE for every player
>   742-759 create_object STONE for every player
>   762-773 create_object GOLD for every player
>   776-786 create_object ONGRID_PLACEHOLDER_2 for every player
>   788-797 create_object DLC_ELEPHANT for every player
>   799-809 create_object DLC_IBEX for every player
>   811-823 create_object DLC_GOAT for every player
>   824-830 create_object DLC_GOAT for every player
>   833-844 create_object DLC_GOAT for every player
>   846-855 create_object WOLF
>   857-862 create_object SALMON
>   863-871 create_object SHORE_FISH
>   874-881 create_object STRAGGLER_A for every player
>   882-889 create_object STRAGGLER_A for every player
>   892-901 create_object STRAGGLER_A
>   904-907 create_object DLC_VULTURE
>   910-916 create_object DLC_ANIMALSKELETON
>   917-922 create_object SKELETON
>
> Names that exist: PROJ = 676, INVIS_COMBATANT = 94, BLACK_TILE = 306, FLAME4 = 1336, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, STRAGGLER_A = 1250, GRAVEL = 70, MUD = 76, WET_ROCK = 82, UNDERBRUSH_LEAVES = 71, EVIL_FOG = 69, WATER_BROWN = 96, SINGLE_EYE, DOUBLE_EYE.
>
> Actor areas that are taken: 1010 (ONGRID_PLACEHOLDER_2), 1012 (ONGRID_PLACEHOLDER_2), 1015 (ONGRID_PLACEHOLDER_2), 1020 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1036 (ONGRID_PLACEHOLDER_2), 777 (VILLAGER), 778 (VILLAGER), 20 (DLC_ORANGEBUSH), 21 (GOLD), 22 (GOLD), 23 (STONE), 25 (STONE), 10 (ONGRID_PLACEHOLDER_2), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 786:
```rms
create_object STONE {
  set_gaia_object_only
  set_place_for_every_player
  number_of_objects 3
  set_tight_grouping
  actor_area_to_place_in 10
}
```

---

### 21

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add patches of other ground. I think of this: snow light, 100 percent in 9320 clumps; snow light, 100 percent in 9320 clumps; snow light, 100 percent in 9320 clumps; snow light, 100 percent in 9320 clumps; snow light, 100 percent in 9320 clumps.
>
> The script has 31,226 characters in 1,270 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-29 <LAND_GENERATION>: 1 blocks, 0 `if`
> 30-62 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 63-104 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 105-222 <TERRAIN_GENERATION>: 60 blocks, 0 `if`
>   107 color_correction CC_WINTER
>   110-118 create_terrain SNOW_FOREST
>   119-127 create_terrain DLC_FORESTSNOWAUTUMN
>   131 create_terrain SNOW_HEAVY
>   132 create_terrain SNOW_FOREST
>   133 create_terrain SNOW_FOREST
>   134 create_terrain SNOW_LIGHT
>   135 create_terrain SNOW_LIGHT
>   136 create_terrain SNOW_LIGHT
>   137 create_terrain SNOW_LIGHT
>   138 create_terrain SNOW_LIGHT
>   140 create_terrain SNOW_HEAVY
>   141 create_terrain SNOW_FOREST
>   142 create_terrain SNOW_LIGHT
>   143 create_terrain SNOW_LIGHT
>   144 create_terrain SNOW_LIGHT
>   145 create_terrain SNOW_LIGHT
>   146 create_terrain SNOW_LIGHT
>   148 create_terrain SNOW_HEAVY
>   149 create_terrain SNOW_FOREST
>   150 create_terrain SNOW_LIGHT
>   151 create_terrain SNOW_LIGHT
>   152 create_terrain SNOW_LIGHT
>   153 create_terrain SNOW_LIGHT
>   154 create_terrain SNOW_LIGHT
>   156 create_terrain SNOW_HEAVY
>   157 create_terrain SNOW_FOREST
>   158 create_terrain SNOW_LIGHT
>   159 create_terrain SNOW_LIGHT
>   160 create_terrain SNOW_LIGHT
>   161 create_terrain SNOW_LIGHT
>   162 create_terrain SNOW_LIGHT
>   164 create_terrain SNOW_HEAVY
>   165 create_terrain SNOW_FOREST
>   166 create_terrain SNOW_LIGHT
>   167 create_terrain SNOW_LIGHT
>   168 create_terrain SNOW_LIGHT
>   169 create_terrain SNOW_LIGHT
>   170 create_terrain SNOW_LIGHT
>   172 create_terrain SNOW_HEAVY
>   173 create_terrain SNOW_FOREST
>   174 create_terrain SNOW_LIGHT
>   175 create_terrain SNOW_LIGHT
>   176 create_terrain SNOW_LIGHT
>   177 create_terrain SNOW_LIGHT
>   ... more ...
> 223-1270 <OBJECTS_GENERATION>: 44 blocks, 15 `if`
>
> Names that exist: SNOW_HEAVY = 74, SNOW_LIGHT = 73, DEATH_MATCH, BLANKOBJECT = 647, UNDERBRUSH_SNOW = 72.
>
> Actor areas that are taken: 8 (LUMBER_CAMP), 71 (VILLAGER), 9 (LUMBER_CAMP), 72 (VILLAGER), 99 (LUMBER_CAMP), 73 (VILLAGER), 80 (BLACKSMITH), 51 (BARRACKS), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 1409 (BLANKOBJECT), 66 (GOLD), 67 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 132:
```rms
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }
create_terrain SNOW_LIGHT { base_terrain SNOW_HEAVY land_percent 100 number_of_clumps 9320 }

create_terrain SNOW_HEAVY { base_terrain ICE land_percent 100 }
```

---

[Next page](grow_v1_02.md)
