# For the next class: a finished map grows, piece by piece, page 18 of 34

### 363

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Put game into the open country. I think of this: deer: 26 groups of 4, at least 22 tiles from the players.
>
> The script has 15,442 characters in 761 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 11-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-40 <LAND_GENERATION>: 2 blocks, 0 `if`
> 41-73 <TERRAIN_GENERATION>: 3 blocks, 1 `if`
> 74-761 <OBJECTS_GENERATION>: 22 blocks, 29 `if`
>   ... more ...
>   202-205 dice: AMERICANSTYLE, EUROPEANSTYLE
>   207-215 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   217-219 if SPLITNOMAD / STANDARD_RESOURCES
>   221-236 if DEATH_MATCH / else
>   238-240 if SPLITNOMAD / STANDARD_RESOURCES
>   242-265 if DEATH_MATCH / else
>   267-269 if SPLITNOMAD / STANDARD_RESOURCES
>   271-285 if DEATH_MATCH / else
>   287-289 if SPLITNOMAD / STANDARD_RESOURCES
>   291-305 if DEATH_MATCH / else
>   307-309 if SPLITNOMAD / STANDARD_RESOURCES
>   311-323 if DEATH_MATCH / else
>   325-327 if SPLITNOMAD / STANDARD_RESOURCES
>   329-334 create_object SCOUT for every player
>   336-345 create_object SHEEP for every player
>   347-356 create_object SHEEP for every player
>   358-367 create_object SHEEP for every player
>   369-378 create_object DEER for every player
>   380-389 create_object BOAR for every player
>   391-400 create_object BOAR for every player
>   402-413 create_object GOLD for every player
>   416-427 create_object GOLD for every player
>   429-441 create_object GOLD for every player
>   444-455 create_object STONE for every player
>   458-470 create_object STONE for every player
>   473-483 create_object FORAGE for every player
>   484-495 if TINY_MAP: GOLD
>   497-508 if SMALL_MAP: GOLD
>   510-522 if MEDIUM_MAP: GOLD
>   524-536 if LARGE_MAP: GOLD
>   538-550 if HUGE_MAP: GOLD
>   552-564 if GIGANTIC_MAP: GOLD
>   566-578 if TINY_MAP: STONE
>   580-592 if SMALL_MAP: STONE
>   594-606 if MEDIUM_MAP: STONE
>   608-620 if LARGE_MAP: STONE
>   622-634 if HUGE_MAP: STONE
>   636-648 if GIGANTIC_MAP: STONE
>   650-662 if LARGE_MAP: FORAGE
>   664-676 if HUGE_MAP: FORAGE
>   678-690 if GIGANTIC_MAP: FORAGE
>   694-699 dice: FOREST__, PINE__
>   701-708 create_object OAKTREE
>   710-717 create_object PINETREE
>   718-761 if FOREST__ / PINE__: OAK_FOREST_TREE, PINE_FOREST_TREE
>
> Names that exist: PINE__, FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 693:
```rms
create_object DEER
{
  set_gaia_object_only
  number_of_groups 26
  number_of_objects 4
  min_distance_group_placement 12
  min_distance_to_players 22
  terrain_to_place_on DIRT3
}
```

---

### 364

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Let this follow the number of players.
>
> The script has 15,356 characters in 655 lines. What stands where:
> 1-6 before the first section: 0 blocks, 0 `if`
> 7-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-42 <LAND_GENERATION>: 2 blocks, 0 `if`
> 43-120 <TERRAIN_GENERATION>: 17 blocks, 0 `if`
> 121-213 <CONNECTION_GENERATION>: 5 blocks, 0 `if`
>   123 accumulate_connections
>   125-129 create_connect_all_players_land
>   131-145 create_connect_all_players_land
>   147-167 create_connect_all_players_land
>   169-187 create_connect_all_players_land
>   190-211 create_connect_to_nonplayer_land
> 214-655 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>
> Names that exist: UNDERBRUSH = 71, BLANKOBJECT = 647, REED_TREE = 1350, DIRT_MUD = 76.
>
> Actor areas that are taken: 999 (BLANKOBJECT), 998 (BLANKOBJECT).
>
> Lines 169 to 187:
> ```rms
> create_connect_all_players_land {
>   replace_terrain GRASS DLC_WATER5
>   replace_terrain JUNGLE DLC_WATER5
>
>   terrain_cost UNDERBRUSH 25
>   terrain_cost LEAVES 0
>
>   terrain_cost GRASS 2
>   terrain_cost JUNGLE 2
>   terrain_cost DLC_RAINFOREST 0
>   terrain_cost WATER 0
>   terrain_cost BEACH 0
>
>   terrain_size GRASS 1 0
>   terrain_size JUNGLE 1 0
>   terrain_size DLC_DRYGRASS 0 0
>   terrain_size WATER 0 0
>   terrain_size SHALLOW 0 1
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 169 to 187:
```rms
create_connect_all_players_land {
  if 2_PLAYER_GAME
  replace_terrain GRASS SHALLOW
  replace_terrain JUNGLE SHALLOW
  else
  replace_terrain GRASS DLC_WATER5
  replace_terrain JUNGLE DLC_WATER5
  endif

  terrain_cost UNDERBRUSH 25
  terrain_cost LEAVES 0

  terrain_cost GRASS 2
  terrain_cost JUNGLE 2
  terrain_cost DLC_RAINFOREST 0
  terrain_cost WATER 0
  terrain_cost BEACH 0

  terrain_size GRASS 1 0
  terrain_size JUNGLE 1 0
  terrain_size DLC_DRYGRASS 0 0
  terrain_size WATER 0 0
  terrain_size SHALLOW 0 1
}
```

---

### 365

> **They ask:** It works, but it looks empty. Add ornaments. I think of this: flower bed: 5.
>
> > *[Map of 14,888 characters, whole in the lesson itself.]*

**Vitruvius:** After the line `#define HOVINKO`, put this in:

```rms
create_object FLOWER_BED
{
  number_of_objects 5
  set_scaling_to_map_size
  temp_min_distance_group_placement 7
  terrain_to_place_on DIRT
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 366

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: spawn terrain, 100 percent in 512 clumps.
>
> The script has 44,683 characters in 1,281 lines. What stands where:
> 1-69 before the first section: 0 blocks, 2 `if`
> 70-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-234 <LAND_GENERATION>: 1 blocks, 9 `if`
> 235-244 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 245-248 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 249-381 <TERRAIN_GENERATION>: 30 blocks, 0 `if`
>   250 #include_drs includes/colour.inc
>   251 color_correction COLOUR_MOOD
>   253-260 create_terrain SNOW_STRONG
>   262-270 create_terrain SNOW_STRONG
>   272-280 create_terrain SNOW
>   282-290 create_terrain SNOW_LIGHT
>   292 create_terrain SPAWN_TERRAIN
>   293 create_terrain SPAWN_TERRAIN
>   294 create_terrain SPAWN_TERRAIN
>   295 create_terrain SPAWN_TERRAIN
>   297-305 create_terrain SPAWN_TERRAIN
>   307-315 create_terrain SPAWN_TERRAIN
>   317-324 create_terrain MOUNTAIN_FOREST
>   326-333 create_terrain SPAWN_FOREST
>   335-343 create_terrain BASE_TERRAIN
>   345-353 create_terrain SPAWN_BLEND_A
>   355-363 create_terrain SPAWN_BLEND_B
>   365 create_terrain SNOW_STRONG
>   366 create_terrain SNOW_STRONG
>   367 create_terrain SNOW_STRONG
>   368 create_terrain SNOW_STRONG
>   369 create_terrain SNOW_STRONG
>   370 create_terrain SNOW_STRONG
>   371 create_terrain SNOW_STRONG
>   372 create_terrain SNOW_STRONG
>   374 create_terrain SPAWN_TERRAIN
>   375 create_terrain SPAWN_TERRAIN
>   376 create_terrain SPAWN_TERRAIN
>   377 create_terrain SPAWN_TERRAIN
>   378 create_terrain SPAWN_TERRAIN
>   379 create_terrain SPAWN_TERRAIN
>   380 create_terrain SPAWN_TERRAIN
> 382-398 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 399-1281 <OBJECTS_GENERATION>: 23 blocks, 4 `if`
>
> Names that exist: SPAWN_TERRAIN = 0, SPAWN_FOREST = 20, AESTHETICS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, PREDATOR_GROUPS = 0, STONE_SECONDARY, STONE_PRIMARY, GOLD_TERTIARY, GOLD_SECONDARY, GOLD_PRIMARY, FORAGE_BUSH_PRIMARY, CAPTURE_RANDOM, REGICIDE_SAFE, RESOURCE_RESTRICTION = 2, RESOURCE_SPACING_FAR = 20.
>
> Actor areas that are taken: 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1021 (STONE), 11021 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1050 (LUREABLE_B).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 380:
```rms
  create_terrain SPAWN_TERRAIN { base_terrain SPAWN_FOREST land_percent 100 number_of_clumps 512 set_scale_by_groups terrain_mask 1 }
```

---

### 367

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 173,394 characters in 5,896 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2262 <LAND_GENERATION>: 2 blocks, 1 `if`
> 2263-2271 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 2272-2398 <TERRAIN_GENERATION>: 12 blocks, 1 `if`
> 2399-5896 <OBJECTS_GENERATION>: 125 blocks, 48 `if`
>
> Names that exist: BEACH = 2, BASE_TERRAIN = 0, SPAWN_TERRAIN = 76, BEACH_TERRAIN = 2, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A.
>
> Actor areas that are taken: 1011 (MINING_CAMP), 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BONFIRE), 501 (PH_GENERIC_ON), 101 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 2397:
```rms
<CONNECTION_GENERATION>
  create_connect_all_lands
  {
    terrain_size BASE_TERRAIN 1000 0
    terrain_size SPAWN_TERRAIN 1000 0

    replace_terrain BEACH BEACH_TERRAIN
    terrain_cost BEACH 1
    terrain_size BEACH 1000 0
  }
```

---

### 368

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want relics on this map, out in the open. I think of this: relic for every player, at least 30 tiles from the players.
>
> The script has 16,286 characters in 658 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
> 228-658 <OBJECTS_GENERATION>: 32 blocks, 2 `if`
>   231-239 create_object BLANKOBJECT for every player
>   240-249 create_object BIRCH_TREE for every player
>   251-259 create_object BLANKOBJECT for every player
>   260-269 create_object BIRCH_TREE for every player
>   271-279 create_object BLANKOBJECT
>   280-289 create_object BIRCH_TREE
>   291-299 create_object BLANKOBJECT
>   300-309 create_object BIRCH_TREE
>   311-316 create_object RELIC
>   318-325 create_object BIRCH_TREE
>   329-332 create_object PAGAN_SHRINE for every player
>   334-341 create_object TOWN_CENTER for every player
>   343-356 create_object DLC_ORANGEBUSH for every player
>   358-372 create_object STONE for every player
>   374-389 create_object GOLD for every player
>   391-396 create_object VILLAGER for every player
>   397-399 if REGICIDE / else: KING, DLC_AOE1PRIEST
>   400 {
>   401 set_place_for_every_player
>   402 min_distance_to_players 3
>   403 find_closest
>   404 avoid_actor_area 777
>   405 actor_area 778
>   406 }
>   408-415 create_object SHEEP for every player
>   417-425 create_object BLANKOBJECT for every player
>   427-438 create_object BOAR for every player
>   440-453 create_object SHEEP for every player
>   455-468 create_object DEER for every player
>   472-484 create_object DLC_ORANGEBUSH
>   486-499 create_object STONE
>   501-515 create_object GOLD
>   517-532 create_object FORAGE
>   534-547 create_object DEER
>   549-558 create_object WOLF for every player
>   564-577 create_object FORAGE
>   579-592 create_object GOLD
>   594-607 create_object STONE
>   609-639 if TINY_MAP / else: SHEEP, DEER, BOAR
>   642-652 create_object DLC_BEAR
>   655-658 create_object FALCON
>
> Names that exist: DIRT_MUD = 76, PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, FALCON = 1056, BLANKOBJECT = 647, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 469:
```rms
create_object RELIC {
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 30
  set_circular_placement
  find_closest
  avoid_forest_zone 2
  terrain_to_place_on DIRT3
  layer_to_place_on DIRT_MUD
  min_distance_group_placement 3
}
```

---

### 369

> **They ask:** The ground looks painted with one brush. Mix it.
>
> > *[Map of 14,163 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain FOREST`, put this in:

```rms
create_terrain MED_WATER
{
     base_terrain WATER
     number_of_clumps 10
     spacing_to_other_terrain_types 2
     land_percent 70
}

create_terrain DEEP_WATER
{
     base_terrain MED_WATER
     number_of_clumps 8
     spacing_to_other_terrain_types 3
     land_percent 40
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. I have read it, not played it.

---

### 370

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: beach, 100 percent.
>
> The script has 17,384 characters in 860 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-22 <LAND_GENERATION>: 1 blocks, 0 `if`
> 23-95 <TERRAIN_GENERATION>: 8 blocks, 0 `if`
>   28-35 create_terrain FOREST
>   37-44 create_terrain WATER
>   48-54 create_terrain MED_WATER
>   56-62 create_terrain MED_WATER
>   64-70 create_terrain DEEP_WATER
>   72-78 create_terrain DEEP_WATER
>   80-86 create_terrain MED_WATER
>   88-94 create_terrain WATER
> 96-106 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 107-860 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 26:
```rms
create_terrain BEACH
{
  base_terrain GRASS
  land_percent 100
  spacing_to_other_terrain_types 36
set_avoid_player_start_areas
}
```

---

### 371

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_object LUREABLE_A`. Let this follow the number of players.
>
> The script has 173,878 characters in 6,094 lines. What stands where:
> 1-1888 before the first section: 0 blocks, 75 `if`
> 1889-2207 <PLAYER_SETUP>: 0 blocks, 5 `if`
> 2208-2378 <LAND_GENERATION>: 11 blocks, 2 `if`
> 2379-2381 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 2382-2646 <TERRAIN_GENERATION>: 25 blocks, 1 `if`
> 2647-2657 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 2658-6094 <OBJECTS_GENERATION>: 128 blocks, 46 `if`
>   ... more ...
>       4137-4153 create_object PH_GENERIC_OFF for every player
>       4156-4192 create_object STONE for every player
>       4194-4239 if EW_FEUDAL / else: PH_GENERIC_OFF
>     4240 endif of INFINITE_RESOURCES
>     4242 if DEATH_MATCH
>     4243 elseif INFINITE_RESOURCES
>     4244 else
>       4245 if EMPIRE_WARS
>         4246-4261 create_object PH_GENERIC_OFF for every player
>         4263-4280 create_object PH_GENERIC_OFF for every player
>         4282-4298 create_object PH_GENERIC_OFF for every player
>         4300-4316 create_object PH_GENERIC_OFF for every player
>       4317 endif of EMPIRE_WARS
>       4319-4338 if EMPIRE_WARS: PH_GENERIC_ON, PH_GENERIC_OFF
>       4340-4359 create_object HERDABLE_A for every player
>       4361-4377 create_object HERDABLE_A for every player
>       4379-4400 if FAT_HERDABLE / else: HERDABLE_A
>       4402 if EW_FEUDAL
>       4403 else
>         4404-4437 create_object HERDABLE_A for every player
>         4439-4480 if EW_DARK / else: HERDABLE_A
>       4481 endif of EW_FEUDAL
>       4483-4499 create_object LUREABLE_A for every player
>       4501-4522 create_object LUREABLE_A for every player
>     4523 endif of DEATH_MATCH
>     4525 if DEATH_MATCH
>     4526 else
>       4527-4564 create_object PREDATOR_A
>       4566-4594 create_object O_STRAGGLER
>     4595 endif of DEATH_MATCH
>     4597-4642 if LEGACY_RELICS: RELIC
>     4644-4658 create_object RELIC for every player
>     4660-4674 create_object RELIC for every player
>     4676-4724 if INFINITE_RESOURCES / else: STONE
>     4726-4734 create_object PH_WATER_ON
>     4736 #define EXTRA_STUFF
>     4737 if EXTRA_STUFF
>       4738 if EMPIRE_WARS
>         4740-4743 dice: LM_A, LF_A
>         4745-4753 if CENTRALISE_OBJECT / else: LAZY_MALE, LAZY_FEMALE, PH_GENERIC_OFF
>         4754 {
>         4755 set_place_for_every_player
>         4756 min_distance_to_players 1
>         4757 actor_area_to_place_in 2000
>         4759 actor_area 1000
>   ... more ...
>
> Names that exist: EMPIRE_WARS, LUREABLE_A = 48, AESTHETICS, PLACEMENT_B, PLACEMENT_A, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A.
>
> Actor areas that are taken: 1110 (VILLAGER), 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (PH_GENERIC_ON), 501 (ROCK_B), 502 (PH_GENERIC_ON), 101 (RELIC).
>
> Lines 4483 to 4499:
> ```rms
> create_object LUREABLE_A
>       {
>       set_place_for_every_player
>         set_gaia_object_only
> if EMPIRE_WARS
>           number_of_objects 0
> else
>             number_of_objects 2
> endif
>
>         min_distance_to_players 2
>         find_closest
>         place_on_specific_land_id 500
>
>         actor_area 30
>         actor_area_radius 0
>       }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes. `set_place_for_every_player` gives the same to each player.

Instead of lines 4483 to 4499:
```rms
      create_object LUREABLE_A
      {
      set_place_for_every_player
        set_gaia_object_only

        if EMPIRE_WARS
          number_of_objects 0
        else
          if 2_PLAYER_GAME
          elseif 3_PLAYER_GAME
          else
            number_of_objects 2
          endif
        endif

        min_distance_to_players 2
        find_closest
        place_on_specific_land_id 500

        actor_area 30
        actor_area_radius 0
      }
```

---

### 372

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the sky alive. I think of this: falcon: 1; hawk: 1.
>
> The script has 187,786 characters in 11,979 lines. What stands where:
> 1-43 before the first section: 0 blocks, 0 `if`
> 44-87 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 88-11119 <LAND_GENERATION>: 1574 blocks, 0 `if`
> 11120-11128 <ELEVATION_GENERATION>: 5 blocks, 0 `if`
> 11129-11283 <TERRAIN_GENERATION>: 138 blocks, 0 `if`
> 11284-11294 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 11295-11979 <OBJECTS_GENERATION>: 37 blocks, 12 `if`
>   ... more ...
>     11664 place_on_forest_zone
>     11665 actor_area 2
>     11666 actor_area_radius 0
>     11667 avoid_actor_area 2
>     11668 }
>     11669-11671 if EQUALITY_B / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11672 {
>     11673 set_place_for_every_player
>     11674 actor_area_to_place_in 11
>     11675 place_on_forest_zone
>     11676 actor_area 2
>     11677 actor_area_radius 0
>     11678 avoid_actor_area 2
>     11679 }
>     11680-11682 if EQUALITY_C / else: LUMBERJACK_MALE, LUMBERJACK_FEMALE
>     11683 {
>     11684 set_place_for_every_player
>     11685 actor_area_to_place_in 11
>     11686 place_on_forest_zone
>     11687 actor_area 2
>     11688 actor_area_radius 0
>     11689 avoid_actor_area 2
>     11690 min_distance_group_placement 3
>     11691 }
>     11693-11708 create_object HOUSE for every player
>   11709 endif of EW_DARK
>   11711-11722 if EW_DARK / else: DLC_PIG
>   11724-11727 dice: FRONT_FORAGE, FRONT_GOLD
>   11730-11746 create_object FORAGE for every player
>   11749-11765 create_object GOLD for every player
>   11768-11785 create_object GOLD for every player
>   11788-11803 create_object GOLD for every player
>   11806-11814 create_object DLC_DEADTREE for every player
>   11816-11825 create_object DLC_DEADTREE for every player
>   11827-11853 create_object RELIC
>   11855-11865 create_object DEER
>   11867-11879 create_object ONGRID_PLACEHOLDER
>   11882-11911 create_object GOLD
>   11913-11922 create_object WOLF
>   11925-11935 create_object DLC_DEADTREE
>   11936-11947 create_object DLC_AFRICANBUSH
>   11948-11959 create_object DLC_AFRICANBUSH
>   11960-11970 create_object OAKTREE
>   11972-11975 create_object DLC_VULTURE
>   11976-11979 create_object DLC_STORK
>
> Names that exist: FALCON = 1056, FRONT_GOLD, FRONT_FORAGE, EQUALITY_C, EQUALITY_B, EQUALITY_A, GRASS_PATCH_GREEN = 301, EW_DEFAULT, EW_POST, EW_IMPERIAL, EW_CASTLE, EW_FEUDAL, EW_DARK, EW_REVEALER = 851, LUMBERJACK_MALE = 123, LUMBERJACK_FEMALE = 218.
>
> Actor areas that are taken: 6013 (PH_NEUTRAL_OFF), 6022 (PH_NEUTRAL_OFF), 6040 (PH_NEUTRAL_OFF), 5100 (PH_NEUTRAL_OFF), 5101 (PH_NEUTRAL_OFF), 5103 (PH_NEUTRAL_OFF), 5104 (PH_NEUTRAL_OFF), 20 (PH_NEUTRAL_OFF), 1113 (HERDABLE_A), 21 (HERDABLE_B), 30 (BOAR), 2 (PH_PLAYER_OFF), 11 (S_STRAGGLER), 1300 (HOUSE), 87 (GOLD), 88 (GOLD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 11971:
```rms
/* birds */
create_object FALCON {
  number_of_objects 1
  set_scaling_to_map_size
}
create_object HAWK {
  number_of_objects 1
  set_scaling_to_map_size
}
```

---

### 373

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The water is empty. Put fish into it.
>
> The script has 18,549 characters in 875 lines. What stands where:
> 2-268 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 269-297 <LAND_GENERATION>: 3 blocks, 0 `if`
> 298-370 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 371-382 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 383-390 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 391-875 <OBJECTS_GENERATION>: 23 blocks, 16 `if`
>   ... more ...
>   405-424 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   425 #define NIC
>   426-430 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   431 #define HOVINKO
>   432-437 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   439 #const STORMY_DOG 862
>   440-464 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   466-472 create_object DORADO
>   473-479 create_object TUNA
>   480-486 create_object SNAPPER
>   487-504 dice: 2 chances
>   506-512 create_object SHORE_FISH
>   513-518 create_object RELIC
>   519-522 dice: AMERICANSTYLE, EUROPEANSTYLE
>   524-532 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   534-536 if SPLITNOMAD / STANDARD_RESOURCES
>   538-553 if DEATH_MATCH / else
>   555-557 if SPLITNOMAD / STANDARD_RESOURCES
>   559-582 if DEATH_MATCH / else
>   584-586 if SPLITNOMAD / STANDARD_RESOURCES
>   588-602 if DEATH_MATCH / else
>   604-606 if SPLITNOMAD / STANDARD_RESOURCES
>   608-622 if DEATH_MATCH / else
>   624-626 if SPLITNOMAD / STANDARD_RESOURCES
>   628-640 if DEATH_MATCH / else
>   642-644 if SPLITNOMAD / STANDARD_RESOURCES
>   646-651 create_object SCOUT for every player
>   653-662 create_object SHEEP for every player
>   664-673 create_object SHEEP for every player
>   675-684 create_object SHEEP for every player
>   686-695 create_object DEER for every player
>   697-706 create_object BOAR for every player
>   708-717 create_object BOAR for every player
>   720-731 create_object GOLD for every player
>   733-744 create_object GOLD for every player
>   747-759 create_object GOLD for every player
>   762-773 create_object STONE for every player
>   776-788 create_object STONE for every player
>   791-801 create_object FORAGE for every player
>   802-814 if LARGE_MAP: FORAGE
>   816-828 if HUGE_MAP: FORAGE
>   830-842 if GIGANTIC_MAP: FORAGE
>   849-855 create_object STRAGGLER_TREES
>   857-865 create_object 1ST_TREE for every player
>   867-875 create_object 2ND_TREE for every player
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 845:
```rms
create_object SHORE_FISH
{
  number_of_objects                    4
  min_distance_group_placement         5
  set_gaia_object_only
  set_scaling_to_map_size
}
```

---

### 374

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: It always looks the same. Let the game choose between several looks.
>
> The script has 11,822 characters in 576 lines. What stands where:
> 2-10 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK12 #define AMBUSH
>   5 #const GROUND 0
>   6 #const WOODS 10
>   7 #const PATCH1 6
>   8 #const PATCH2 9
>   9 #const TREE 349
> 11-29 <LAND_GENERATION>: 2 blocks, 0 `if`
> 30-38 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 39-84 <TERRAIN_GENERATION>: 4 blocks, 0 `if`
> 85-576 <OBJECTS_GENERATION>: 24 blocks, 16 `if`
>
> Names that exist: TREE = 349, PATCH2 = 9, PATCH1 = 6, WOODS = 10, GROUND = 0, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD.
>
> Lines 5 to 9:
> ```rms
> #const GROUND 0
>   #const WOODS 10
>   #const PATCH1 6
>   #const PATCH2 9
>   #const TREE 349
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 3:
```rms
start_random
percent_chance 20
    #define TEMPERATE
percent_chance 20
    #define TROPIC
percent_chance 20
    #define ALPINE
percent_chance 20
    #define FROZEN
percent_chance 20
    #define HOT
end_random
```

Instead of lines 5 to 9:
```rms
if TEMPERATE
  #const GROUND 0
  #const WOODS 10
  #const PATCH1 6
  #const PATCH2 9
  #const TREE 349
elseif TROPIC
  #const GROUND 12
  #const WOODS 17
  #const PATCH1 6
  #const PATCH2 9
  #const TREE 414
elseif ALPINE
  #const GROUND 9
  #const WOODS 19
  #const PATCH1 6
  #const PATCH2 3
  #const TREE 350
elseif FROZEN
  #const GROUND 32
  #const WOODS 21
  #const PATCH1 33
  #const PATCH2 34
  #const TREE 413
elseif HOT
  #const GROUND 6
  #const WOODS 13
  #const PATCH1 14
  #const PATCH2 9
  #const TREE 351
endif
```

---

### 375

> **They ask:** Look at `create_player_lands`. Make this fit for every map size.
>
> > *[Map of 14,401 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_player_lands
{
terrain_type GRASS2
     land_percent 23
     base_size 10

     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 15
}
```

and put this in its place:

```rms
create_player_lands
{
terrain_type GRASS2
     land_percent 23
if TINY_MAP
     base_size 14
else
     base_size 10
endif

     border_fuzziness 20
     clumping_factor 20
     other_zone_avoidance_distance 15
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. I have read it, not played it.

---

### 376

> **They ask:** Add woods. I think of this: bamboo, 8 percent in 20 clumps.
>
> > *[Map of 4,659 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_terrain WATER`, put this in:

```rms
create_terrain BAMBOO {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 20
  set_scale_by_groups
  clumping_factor 100
  height_limits 0 0
  set_avoid_player_start_areas
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** Now this: Add loose trees. I think of this: palmtree: 2 for every player, at least 4 tiles from the players; palmtree: 3 for every player, at least 6 tiles from the players.

**Vitruvius:** After the second block `create_object STONE`, put this in:

```rms
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  min_distance_group_placement 2
}

create_object PALMTREE {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
  min_distance_group_placement 2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: The herds are missing. Add them for every player. I think of this: sheep: 1 for every player, at least 2 tiles from the players; sheep: 2 groups of 2 for every player, at least 14 tiles from the players.

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
create_object SHEEP {
  number_of_objects 1
  number_of_groups 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 2
  max_distance_to_players 4
}

create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 22
  terrain_to_place_on GRASS
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: Add hunting for each player. I think of this: deer: 4 for every player, at least 16 tiles from the players; boar: 1 for every player, at least 16 tiles from the players.

**Vitruvius:** After the second block `create_object SHEEP`, put this in:

```rms
create_object DEER {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 23
}

create_object BOAR {
  number_of_objects 1
  number_of_groups 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 20
  terrain_to_place_on GRASS
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with the woods, loose trees, the herds of the players and game near every town in their places:

> *[Map of 6,025 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 377

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: grass snow, 10 percent in 40 clumps; grass, 7 percent in 40 clumps; dirt snow, 1 percent in 15 clumps.
>
> The script has 17,390 characters in 841 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 9-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-38 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
>   27-36 create_terrain SNOW_FOREST
> 39-60 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 61-84 <CLIFF_GENERATION>: 0 blocks, 2 `if`
> 85-841 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: SNOWPINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 37:
```rms
/* PATCH #1 */
create_terrain GRASS_SNOW
{
  base_terrain          SNOW
  spacing_to_other_terrain_types  0
  land_percent          10
  number_of_clumps        40
  clumping_factor          1
  set_avoid_player_start_areas
  set_scale_by_size
}

/* PATCH #2 */
create_terrain GRASS
{
  base_terrain          GRASS_SNOW
  spacing_to_other_terrain_types  0
  land_percent          7
  number_of_clumps        40
  set_scale_by_size
}

/* PATCH #3 */
create_terrain DIRT_SNOW
{
  base_terrain          GRASS_SNOW
  spacing_to_other_terrain_types  0
  land_percent          1
  number_of_clumps        15
  set_scale_by_size
}
```

---

### 378

> **They ask:** Make sure that the players can reach each other.
>
> > *[Map of 8,833 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 5`, put this in:

```rms
<CONNECTION_GENERATION>

create_connect_teams_lands
{
  replace_terrain WATER DIRT
  replace_terrain MED_WATER DIRT
  replace_terrain DEEP_WATER DIRT
  replace_terrain BEACH DIRT
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost BEACH 2
  terrain_size WATER 9 1
  terrain_size MED_WATER 9 1
  terrain_size DEEP_WATER 9 1
  terrain_size BEACH 9 1
}
```

It is a section of its own, and it stands where the game expects it. I have read it, not played it.

---

### 379

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees.
>
> The script has 36,459 characters in 900 lines. What stands where:
> 1-26 before the first section: 0 blocks, 0 `if`
> 27-53 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 54-254 <LAND_GENERATION>: 159 blocks, 1 `if`
> 255-258 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 259-409 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
> 410-448 <CONNECTION_GENERATION>: 3 blocks, 0 `if`
> 449-900 <OBJECTS_GENERATION>: 38 blocks, 4 `if`
>   ... more ...
>   487-493 create_object TOWN_CENTER for every player
>   494-498 create_object TOWN_CENTER for every player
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
>   787-793 create_object STONE for every player
>   795-804 create_object DLC_ELEPHANT for every player
>   806-816 create_object DLC_IBEX for every player
>   818-830 create_object DLC_GOAT for every player
>   831-837 create_object DLC_GOAT for every player
>   840-851 create_object DLC_GOAT for every player
>   853-862 create_object WOLF
>   864-869 create_object SALMON
>   870-878 create_object SHORE_FISH
>   882-885 create_object DLC_VULTURE
>   888-894 create_object DLC_ANIMALSKELETON
>   895-900 create_object SKELETON
>
> Names that exist: STRAGGLER_A = 1250, PROJ = 676, INVIS_COMBATANT = 94, BLACK_TILE = 306, FLAME4 = 1336, ONGRID_PLACEHOLDER_2 = 1613, ONGRID_PLACEHOLDER = 278, GRAVEL = 70, MUD = 76, WET_ROCK = 82, UNDERBRUSH_LEAVES = 71, EVIL_FOG = 69, WATER_BROWN = 96, SINGLE_EYE, DOUBLE_EYE.
>
> Actor areas that are taken: 1010 (ONGRID_PLACEHOLDER_2), 1012 (ONGRID_PLACEHOLDER_2), 1015 (ONGRID_PLACEHOLDER_2), 1020 (ONGRID_PLACEHOLDER_2), 1026 (ONGRID_PLACEHOLDER_2), 1030 (ONGRID_PLACEHOLDER_2), 1036 (ONGRID_PLACEHOLDER_2), 777 (VILLAGER), 778 (VILLAGER), 20 (DLC_ORANGEBUSH), 21 (GOLD), 22 (GOLD), 23 (STONE), 25 (STONE), 10 (ONGRID_PLACEHOLDER_2), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 879:
```rms
/* personal atragglers */
create_object STRAGGLER_A {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 1006
  avoid_actor_area 1004
  min_distance_group_placement 1
}
create_object STRAGGLER_A {
  number_of_objects 3
  set_gaia_object_only
  set_place_for_every_player
  actor_area_to_place_in 1010
  avoid_actor_area 1006
  min_distance_group_placement 1
}

/* scattered stragglers */
create_object STRAGGLER_A {
  number_of_objects 25
  set_gaia_object_only
  set_scaling_to_map_size
  avoid_actor_area 1015
  avoid_actor_area 666
  min_distance_group_placement 1
  temp_min_distance_group_placement 12
  avoid_forest_zone 1
}
```

---

### 380

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add the connections between the lands.
>
> The script has 60,258 characters in 2,085 lines. What stands where:
> 1-697 before the first section: 0 blocks, 0 `if`
> 698-714 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 715-916 <LAND_GENERATION>: 10 blocks, 2 `if`
> 917-935 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 936-1268 <TERRAIN_GENERATION>: 41 blocks, 1 `if`
> 1269-2085 <OBJECTS_GENERATION>: 70 blocks, 8 `if`
>
> Names that exist: REED_SHALLOWS = 90, SWAMP_FOREST = 55, SWAMP_TERRAIN = 54, RIVER_TERRAIN = 58, LAKE_TERRAIN = 1, MAP_BASE_FOREST = 88, NEUTRAL_LAND_FOREST = 19, PLAYER_LAND_FOREST = 20, LOW_MAP_BASE_TERRAIN = 100, SANDBANK_TERRAIN = 107, SHALLOWS_TYPE = 4, HILL_TERRAIN = 70, NEUTRAL_LAND_TERRAIN = 0, PLAYER_LAND_TERRAIN = 12, MAP_BASE_TERRAIN = 9, FROZEN_MAP.
>
> Actor areas that are taken: 1 (VILLAGER), 2 (HORSE), 3 (KING).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 1266:
```rms
<CONNECTION_GENERATION>

accumulate_connections

create_connect_all_lands {
replace_terrain SWAMP_TERRAIN LAKE_TERRAIN
replace_terrain BEACH RIVER_TERRAIN
replace_terrain ICYSHORE RIVER_TERRAIN
replace_terrain LOW_MAP_BASE_TERRAIN RIVER_TERRAIN
replace_terrain MAP_BASE_FOREST REED_SHALLOWS
replace_terrain SWAMP_FOREST SANDBANK_TERRAIN

terrain_cost PLAYER_LAND_TERRAIN 0
terrain_cost PLAYER_LAND_FOREST 0
terrain_cost NEUTRAL_LAND_TERRAIN 0
terrain_cost NEUTRAL_LAND_FOREST 0
terrain_cost HILL_TERRAIN 0

terrain_cost MAP_BASE_TERRAIN 999
terrain_cost LOW_MAP_BASE_TERRAIN 99

terrain_cost BEACH 999
terrain_cost ICYSHORE 999
terrain_cost SWAMP_TERRAIN 50

terrain_size SWAMP_TERRAIN 3 1
terrain_size BEACH 0 1
terrain_size ICYSHORE 0 1
terrain_size MAP_BASE_TERRAIN 1 0
}

create_connect_all_lands {
replace_terrain MAP_BASE_TERRAIN SHALLOWS_TYPE

terrain_cost PLAYER_LAND_TERRAIN 0
terrain_cost PLAYER_LAND_FOREST 0
terrain_cost NEUTRAL_LAND_TERRAIN 0
terrain_cost NEUTRAL_LAND_FOREST 0
terrain_cost HILL_TERRAIN 0

terrain_cost LOW_MAP_BASE_TERRAIN 0

terrain_cost MAP_BASE_TERRAIN 99999
terrain_cost BEACH 99999
terrain_cost ICYSHORE 99999

terrain_cost WATER 1
terrain_cost RIVER_TERRAIN 50

terrain_size SWAMP_TERRAIN 0 0
terrain_size BEACH 0 0
terrain_size ICYSHORE 0 0
terrain_size SHALLOWS_TYPE 0 0
terrain_size MAP_BASE_TERRAIN 1 0
terrain_size DLC_BLACK  0 0
}

create_connect_all_lands {
replace_terrain RIVER_TERRAIN DLC_NEWSHALLOW
if FROZEN_MAP  replace_terrain SHALLOWS_TYPE ICE
else  replace_terrain SHALLOWS_TYPE DLC_WETBEACH
endif
terrain_cost DLC_WATER4 0
terrain_cost DEEP_WATER 0
terrain_cost MED_WATER 0
}

/* custom beach code */
create_connect_all_lands {
replace_terrain BEACH SANDBANK_TERRAIN
terrain_size PLAYER_LAND_TERRAIN 960 0
}
```

---

### 381

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The ground looks painted with one brush. Mix it. I think of this: dirt3, 2 percent in 20 clumps; dirt3, 2 percent in 20 clumps; dirt, 100 percent in 1 clumps; dirt, 100 percent in 99 clumps.
>
> The script has 20,085 characters in 961 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-105 <LAND_GENERATION>: 3 blocks, 0 `if`
> 106-434 <TERRAIN_GENERATION>: 27 blocks, 1 `if`
>   109-116 create_terrain DIRT3
>   118-125 create_terrain DIRT3
>   127-134 create_terrain DIRT3
>   136-143 create_terrain DIRT3
>   145-152 create_terrain GRASS2
>   154-161 create_terrain GRASS2
>   163 if TINY_MAP
>     164-171 create_terrain FOREST
>     172-179 create_terrain FOREST
>   180 elseif SMALL_MAP
>     181-188 create_terrain FOREST
>     189-196 create_terrain FOREST
>   197 elseif MEDIUM_MAP
>     198-205 create_terrain FOREST
>     206-213 create_terrain FOREST
>   214 else
>     215-222 create_terrain FOREST
>     223-230 create_terrain FOREST
>   231 endif of TINY_MAP
>   233-240 create_terrain DIRT
>   242-249 create_terrain DIRT
>   251-258 create_terrain DIRT
>   260-276 create_terrain GRASS2
>   278-294 create_terrain GRASS2
>   296-303 create_terrain GRASS2
>   305-312 create_terrain GRASS
>   314-321 create_terrain GRASS3
>   323-348 create_terrain DESERT
>   349-387 dice: 1 chances
>   389-398 create_terrain PALM_DESERT
>   400-409 create_terrain PALM_DESERT
>   411-418 create_terrain FOREST
>   420-427 create_terrain FOREST
>   427 #define STANDARD_RESOURCES
>   428-430 if TINY_MAP / SMALL_MAP
>   431 #define TEAM_RANDOM
> 435-961 <OBJECTS_GENERATION>: 30 blocks, 13 `if`
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 162:
```rms
create_terrain DIRT3
{
  base_terrain      FOREST
  spacing_to_other_terrain_types  26
  land_percent      2
  number_of_clumps      20
  clumping_factor      25
}

create_terrain DIRT3
{
  base_terrain      FOREST
  spacing_to_other_terrain_types  23
  land_percent      2
  number_of_clumps      20
  clumping_factor      25
}
if TINY_MAP
create_terrain DIRT3
{
  base_terrain      FOREST
  spacing_to_other_terrain_types  20
  land_percent      5
  number_of_clumps      24
  clumping_factor      25
}
elseif SMALL_MAP
create_terrain DIRT3
{
  base_terrain      FOREST
  spacing_to_other_terrain_types  20
  land_percent      4
  number_of_clumps      20
  clumping_factor      25
}
elseif MEDIUM_MAP
create_terrain DIRT3
{
  base_terrain      FOREST
  spacing_to_other_terrain_types  22
  land_percent      3
  number_of_clumps      20
  clumping_factor      25
}
endif

create_terrain DIRT
{
  base_terrain      DIRT3
  spacing_to_other_terrain_types  3
  land_percent      100
  number_of_clumps      1
  clumping_factor      25
  set_avoid_player_start_areas
}

create_terrain DIRT
{
  base_terrain      DIRT3
  spacing_to_other_terrain_types  3
  land_percent      100
  number_of_clumps      99
  clumping_factor      15
  set_avoid_player_start_areas
}
```

---

### 382

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 16,001 characters in 819 lines. What stands where:
> 38-44 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 45-49 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 50-82 <LAND_GENERATION>: 2 blocks, 0 `if`
>   51 base_terrain WATER
>   52-65 create_player_lands
>   67-80 create_land
> 83-147 <TERRAIN_GENERATION>: 7 blocks, 0 `if`
> 148-797 <OBJECTS_GENERATION>: 33 blocks, 5 `if`
>   149-155 create_object TOWN_CENTER for every player
>   157-162 create_object VILLAGER for every player
>   164-170 create_object SCOUT for every player
>   171-193 if REGICIDE: VILLAGER, KING, CASTLE
>   195-199 dice: RELICCOOL, RELICFEW, RELICBAD
>   201-231 create_object RELIC
>   232-237 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, WHAT_IS_THAT
>   239-288 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / WHAT_IS_THAT: HAWK, MACAW, STORMY_DOG
>   290-297 create_object BOAR for every player
>   298-310 if DEATH_MATCH / else
>   314-347 create_object FORAGE for every player
>   348-359 if DEATH_MATCH / else
>   363-387 create_object GOLD for every player
>   391-415 create_object GOLD for every player
>   417-441 create_object GOLD for every player
>   442-453 if DEATH_MATCH / else
>   457-481 create_object STONE for every player
>   485-508 create_object STONE for every player
>   512-522 create_object FORAGE for every player
>   524-531 create_object BOAR for every player
>   533-541 create_object BOAR for every player
>   543-554 create_object STONE for every player
>   556-567 create_object GOLD for every player
>   569-580 create_object STONE for every player
>   583-591 create_object SHEEP for every player
>   593-602 create_object SHEEP for every player
>   604-614 create_object DEER for every player
>   616-625 create_object DEER for every player
>   627-638 create_object GOLD
>   640-651 create_object STONE
>   653-661 create_object PINETREE for every player
>   662-670 create_object PINETREE for every player
>   672-678 create_object PINETREE
>   680-691 create_object FORAGE
>   692-695 dice: CAPTAINFINBAD, CAPTAINFINOUCH
>   697-709 create_object DORADO
>   710-722 create_object TUNA
>   723-735 create_object SNAPPER
>   736-765 dice: 2 chances
>   767-773 create_object SHORE_FISH
>   775-783 create_object WOLF for every player
>   785-795 create_object WOLF
> 798-799 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 800-819 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONELIKESHIT, RANOUTOFGOLDDAMMIT, GOLDALMOSTGONE, GOLDTOOLITTLE, GOLDNOTSOGOOD, GOLDGOOD, GOLDENOUGH, GOLDLIKESHIT.
>
> Lines 52 to 65:
> ```rms
> create_player_lands
>   {
>     terrain_type GRASS
>     land_percent 35
>     left_border 6
>     right_border 6
>     top_border 6
>     bottom_border 6
>     base_size 14
>     border_fuzziness 13
>     clumping_factor 8
>     other_zone_avoidance_distance 14
>     set_zone_by_team
>   }
> ```
>
> Lines 680 to 691:
> ```rms
> create_object FORAGE
> {
>     number_of_groups      0
>
>   number_of_objects        5
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players      40
>   max_distance_to_players      120
>   min_distance_group_placement  9
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 52 to 65:
```rms
if TINY_MAP
  create_player_lands
  {
    terrain_type GRASS
    land_percent 35
    left_border 6
    right_border 6
    top_border 6
    bottom_border 6
    base_size 14
    border_fuzziness 13
    clumping_factor 8
    other_zone_avoidance_distance 14
    set_zone_by_team
  }
elseif MEDIUM_MAP
  create_player_lands
  {
    terrain_type GRASS
    land_percent 35
    left_border 6
    right_border 6
    top_border 6
    bottom_border 6
    base_size 14
    border_fuzziness 13
    clumping_factor 8
    other_zone_avoidance_distance 14
    set_zone_by_team
  }
else
  create_player_lands
  {
    terrain_type GRASS
    land_percent 35
    left_border 6
    right_border 6
    top_border 6
    bottom_border 6
    base_size 14
    border_fuzziness 13
    clumping_factor 8
    other_zone_avoidance_distance 14
    set_zone_by_team
  }
endif
```

Instead of lines 680 to 691:
```rms
create_object FORAGE
{
if TINY_MAP
    number_of_groups      0
elseif SMALL_MAP
    number_of_groups      0
elseif MEDIUM_MAP
    number_of_groups      0
elseif LARGE_MAP
    number_of_groups      1
elseif HUGE_MAP
    number_of_groups      2
elseif GIGANTIC_MAP
    number_of_groups      3
endif

  number_of_objects        5
  group_placement_radius      3
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players      40
  max_distance_to_players      120
  min_distance_group_placement  9
}
```

---

### 383

> **They ask:** Make this fit for every map size.
>
> > *[Map of 14,250 characters, whole in the lesson itself.]*

**Vitruvius:** Take this out:

```rms
create_object WATCH_TOWER
{
  number_of_objects            4
  set_place_for_every_player
  min_distance_to_players      18
  max_distance_to_players      19
  temp_min_distance_group_placement  18 /* 6 */
}
```

and put this in its place:

```rms
create_object WATCH_TOWER
{
  number_of_objects            4
  set_place_for_every_player
  if LUDIKRIS_MAP
  min_distance_to_players      33
  max_distance_to_players      34
  else
  min_distance_to_players      18
  max_distance_to_players      19
  endif
  temp_min_distance_group_placement  18 /* 6 */
}
```

The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes. `temp_min_distance_group_placement` keeps the groups of one block apart. I have read it, not played it.

---

### 384

> **They ask:** My map has several looks, and now I add a new forest. What must I watch?

**Vitruvius:** That every look gets its own. If the dice at the top choose between `WINTER` and `SUMMER`, a new wood needs a tree for each:

```rms
if WINTER
create_terrain SNOW_FOREST {
  base_terrain SNOW
  land_percent 5
}
else
create_terrain FOREST {
  base_terrain GRASS
  land_percent 5
}
endif
```

The names of the looks are your own; use those that stand in your dice. And `base_terrain` must be ground that this look really has, or the wood finds no place.

---

[Next page](grow_v1_19.md)
