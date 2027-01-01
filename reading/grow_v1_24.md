# For the next class: a finished map grows, piece by piece, page 24 of 34

### 493

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: When the mines at home are empty, nothing is left. Change that.
>
> The script has 15,182 characters in 742 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-23 <LAND_GENERATION>: 1 blocks, 0 `if`
> 24-47 <TERRAIN_GENERATION>: 2 blocks, 0 `if`
> 48-725 <OBJECTS_GENERATION>: 26 blocks, 22 `if`
>   ... more ...
>   170-176 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   178-196 create_object DORADO
>   197-215 create_object TUNA
>   216-234 create_object SNAPPER
>   235-276 dice: 2 chances
>   278-284 create_object SHORE_FISH
>   285-290 create_object RELIC
>   291-294 dice: AMERICANSTYLE, EUROPEANSTYLE
>   296-304 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   306-308 if SPLITNOMAD / STANDARD_RESOURCES
>   310-325 if DEATH_MATCH / else
>   327-329 if SPLITNOMAD / STANDARD_RESOURCES
>   331-354 if DEATH_MATCH / else
>   356-358 if SPLITNOMAD / STANDARD_RESOURCES
>   360-374 if DEATH_MATCH / else
>   376-378 if SPLITNOMAD / STANDARD_RESOURCES
>   380-394 if DEATH_MATCH / else
>   396-398 if SPLITNOMAD / STANDARD_RESOURCES
>   400-412 if DEATH_MATCH / else
>   414-416 if SPLITNOMAD / STANDARD_RESOURCES
>   418-423 create_object SCOUT for every player
>   425-434 create_object SHEEP for every player
>   436-445 create_object SHEEP for every player
>   447-456 create_object SHEEP for every player
>   458-467 create_object DEER for every player
>   469-478 create_object BOAR for every player
>   480-489 create_object BOAR for every player
>   492-503 create_object GOLD for every player
>   506-517 create_object GOLD for every player
>   519-531 create_object GOLD for every player
>   534-545 create_object STONE for every player
>   548-560 create_object STONE for every player
>   563-573 create_object FORAGE for every player
>   575-587 if TINY_MAP: STONE
>   589-601 if SMALL_MAP: STONE
>   603-615 if MEDIUM_MAP: STONE
>   617-629 if LARGE_MAP: STONE
>   631-643 if HUGE_MAP: STONE
>   645-657 if GIGANTIC_MAP: STONE
>   659-671 if LARGE_MAP: FORAGE
>   673-685 if HUGE_MAP: FORAGE
>   687-699 if GIGANTIC_MAP: FORAGE
>   702 #define PINE__
>   705-713 create_object PINE_FOREST_TREE for every player
>   714-722 create_object PINE_FOREST_TREE for every player
> 726-742 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 573:
```rms
if TINY_MAP
create_object GOLD
{
  number_of_groups           2
  number_of_objects          3
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if SMALL_MAP
create_object GOLD
{
  number_of_groups           2
  number_of_objects          3
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if MEDIUM_MAP
create_object GOLD
{
  number_of_groups           3
  number_of_objects          3
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if LARGE_MAP
create_object GOLD
{
  number_of_groups           3
  number_of_objects          3
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if HUGE_MAP
create_object GOLD
{
  number_of_groups           4
  number_of_objects          4
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_to_players       40
  min_distance_group_placement  9
}
endif

if GIGANTIC_MAP
create_object GOLD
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
endif
```

---

### 494

> **They ask:** Add loose trees. I think of this: oaktree: 2 for every player, at least 4 tiles from the players; pinetree: 3 for every player, at least 6 tiles from the players.
>
> > *[Map of 10,969 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object DEER`, put this in:

```rms
create_object OAKTREE
{
  number_of_objects        2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      4
  max_distance_to_players      5
  min_distance_group_placement  2
}
create_object PINETREE
{
  number_of_objects        3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players      6
  max_distance_to_players      8
  min_distance_group_placement  2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player. I have read it, not played it.

---

### 495

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 51,739 characters in 1,514 lines. What stands where:
> 1-81 before the first section: 0 blocks, 2 `if`
> 82-98 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 99-141 <LAND_GENERATION>: 2 blocks, 0 `if`
>   100 base_terrain RESTRICTIVE_TERRAIN
>   102-125 create_land
>   127-140 create_player_lands
> 142-151 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 152-155 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 156-422 <TERRAIN_GENERATION>: 57 blocks, 0 `if`
> 423-424 <CONNECTION_GENERATION>: 0 blocks, 0 `if`
> 425-1514 <OBJECTS_GENERATION>: 24 blocks, 6 `if`
>
> Names that exist: SPAWN_TERRAIN = 9, AESTHETICS, BUILDING_DISTANCE = 6, LUMBER_CAMP_CAA_A = 7001, EMPIRE_WARS_WOOD_IGNORE, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_DISTANCE = 12, HERDABLE_DISTANCE = 14, HERDABLE_STARTING_COUNT_FOUR, FORAGE_BUSH_PRIMARY_EDGE_DISTANCE = 4, FORAGE_BUSH_PRIMARY_CLIFF_DISTANCE = 2, FORAGE_BUSH_PRIMARY_FOREST_DISTANCE = 2, FORAGE_BUSH_PRIMARY_ZONE_DISTANCE = 4.
>
> Actor areas that are taken: 10201 (PLACEHOLDER_GENERIC), 100 (FORAGE_BUSH), 10102 (PLACEHOLDER_GENERIC), 10100 (PLACEHOLDER_GENERIC), 10101 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1011 (GOLD), 11011 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1050 (LUREABLE_B), 1500 (RELIC).
>
> Lines 127 to 140:
> ```rms
> create_player_lands
>   {
>     terrain_type SPAWN_TERRAIN
>     number_of_tiles 512
>     base_size 9
>     clumping_factor 15
>     top_border 8
>     left_border 8
>     right_border 8
>     bottom_border 8
>     base_elevation 2
>     other_zone_avoidance_distance 1
>       circle_radius 29 0
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 127 to 140:
```rms
  create_player_lands
  {
    terrain_type SPAWN_TERRAIN
    number_of_tiles 512
    base_size 9
    clumping_factor 15
    top_border 8
    left_border 8
    right_border 8
    bottom_border 8
    base_elevation 2
    other_zone_avoidance_distance 1

    if MAPSIZE_MINI
      circle_radius 27 0
    elseif MAPSIZE_TINY
      circle_radius 28 0
    elseif MAPSIZE_SMALL
      circle_radius 28 0
    elseif MAPSIZE_MEDIUM
      circle_radius 29 0
    elseif MAPSIZE_NORMAL
      circle_radius 30 0
    elseif MAPSIZE_LARGE
      circle_radius 31 0
    elseif MAPSIZE_HUGE
      circle_radius 32 0
    elseif MAPSIZE_GIANT
      circle_radius 32 0
    elseif MAPSIZE_MASSIVE
      circle_radius 32 0
    elseif MAPSIZE_ENORMOUS
      circle_radius 32 0
    elseif MAPSIZE_COLOSSAL
      circle_radius 32 0
    elseif MAPSIZE_INCREDIBLE
      circle_radius 32 0
    elseif MAPSIZE_MONSTROUS
      circle_radius 32 0
    elseif MAPSIZE_LUDICROUS
      circle_radius 35 0
    endif
  }
```

---

### 496

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_player_lands`. On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 15,852 characters in 802 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-59 <LAND_GENERATION>: 2 blocks, 0 `if`
>   9 base_terrain GRASS
>   11-44 create_land
>   46-58 create_player_lands
> 60-147 <TERRAIN_GENERATION>: 6 blocks, 1 `if`
> 148-164 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 165-802 <OBJECTS_GENERATION>: 22 blocks, 28 `if`
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Lines 46 to 58:
> ```rms
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 16
>   other_zone_avoidance_distance 29
>
>   left_border 0
>   right_border 0
>   top_border 0
>   bottom_border 0
>   base_size 14
>   border_fuzziness 99
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 46 to 58:
```rms
create_player_lands
{
  terrain_type GRASS
if GIGANTIC_MAP
  land_percent 10
  other_zone_avoidance_distance 40
elseif HUGE_MAP
  land_percent 12
  other_zone_avoidance_distance 34
elseif LARGE_MAP
  land_percent 17
  other_zone_avoidance_distance 29
elseif MEDIUM_MAP
  land_percent 16
  other_zone_avoidance_distance 29
elseif SMALL_MAP
  land_percent 18
  other_zone_avoidance_distance 24
else
  land_percent 20
  other_zone_avoidance_distance 24
endif

  left_border 0
  right_border 0
  top_border 0
  bottom_border 0
  base_size 14
  border_fuzziness 99
}
```

---

### 497

> **They ask:** I am tired of always the same ground. Let it change from game to game.
>
> > *[Map of 14,925 characters, whole in the lesson itself.]*

**Vitruvius:** **1.** After the line `random_placement #define GIGA_PACK12 #define AGGRESSION`, put this in:

```rms
start_random
percent_chance 20
  #define CLASSIC
percent_chance 20
  #define PINE
percent_chance 20
  #define HOT
percent_chance 20
  #define LUSH
percent_chance 20
  #define COLD
end_random
```

**2.** Take this out:

```rms
#const GROUND1 0
  #const GROUND2 12
  #const WOOD 10
  #const PATCH 9
  #const TREEE 349
```

and put this in its place:

```rms
if CLASSIC
  #const GROUND1 0
  #const GROUND2 12
  #const WOOD 10
  #const PATCH 9
  #const TREEE 349
elseif PINE
  #const GROUND1 9
  #const GROUND2 0
  #const WOOD 19
  #const PATCH 3
  #const TREEE 350
elseif HOT
  #const GROUND1 6
  #const GROUND2 9
  #const WOOD 13
  #const PATCH 14
  #const TREEE 351
elseif LUSH
  #const GROUND1 12
  #const GROUND2 0
  #const WOOD 17
  #const PATCH 6
  #const TREEE 414
elseif COLD
  #const GROUND1 32
  #const GROUND2 34
  #const WOOD 21
  #const PATCH 33
  #const TREEE 413
endif
```

The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together. I have read it, not played it.

---

### 498

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: On Medium it is right, but it does not change with the size of the map. Mend that.
>
> The script has 17,594 characters in 877 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-42 <LAND_GENERATION>: 3 blocks, 0 `if`
>   8 base_terrain GRASS3
>   10-17 create_land
>   19-27 create_land
>   29-41 create_player_lands
> 43-51 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 52-189 <TERRAIN_GENERATION>: 19 blocks, 1 `if`
>   53-57 create_terrain BAMBOO
>   59-64 create_terrain LEAVES
>   66-71 create_terrain BAMBOO
>   73-77 create_terrain GRASS
>   79-84 create_terrain GRASS2
>   86-91 create_terrain GRASS3
>   93-98 create_terrain BAMBOO
>   100-105 create_terrain LEAVES
>   107-112 create_terrain GRASS2
>   114-118 create_terrain BAMBOO
>   120-124 create_terrain GRASS
>   126-132 create_terrain ICE
>   134-139 create_terrain LEAVES
>   141-148 create_terrain PALM_DESERT
>   150-155 create_terrain SNOW
>   157-162 create_terrain GRASS
>   164-169 create_terrain BAMBOO
>   171-175 create_terrain GRASS3
>   177-182 create_terrain GRASS2
>   182 #define STANDARD_RESOURCES
>   183-185 if TINY_MAP / SMALL_MAP
>   186 #define TEAM_RANDOM
> 190-868 <OBJECTS_GENERATION>: 21 blocks, 29 `if`
> 869-877 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: PALM__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Lines 29 to 41:
> ```rms
> create_player_lands {
>   terrain_type GRASS
>   base_size 13
>   land_percent 99
>     left_border 13
>     bottom_border 13
>     top_border 13
>     right_border 13
>
>   other_zone_avoidance_distance 13
>   clumping_factor 100
>   border_fuzziness 100
> }
> ```
>
> Lines 126 to 132:
> ```rms
> create_terrain ICE {
>   base_terrain GRASS3
>   land_percent 99
>   number_of_clumps 999
>     spacing_to_other_terrain_types 13
>
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 29 to 41:
```rms
create_player_lands {
  terrain_type GRASS
  base_size 13
  land_percent 99
if TINY_MAP
    left_border 15
    bottom_border 15
    top_border 15
    right_border 15
elseif SMALL_MAP
    left_border 14
    bottom_border 14
    top_border 14
    right_border 14
elseif MEDIUM_MAP
    left_border 13
    bottom_border 13
    top_border 13
    right_border 13
elseif LARGE_MAP
    left_border 12
    bottom_border 12
    top_border 12
    right_border 12
else
    left_border 10
    bottom_border 10
    top_border 10
    right_border 10
endif

  other_zone_avoidance_distance 13
  clumping_factor 100
  border_fuzziness 100
}
```

Instead of lines 126 to 132:
```rms
create_terrain ICE {
  base_terrain GRASS3
  land_percent 99
  number_of_clumps 999
if TINY_MAP
    spacing_to_other_terrain_types 10
elseif SMALL_MAP
    spacing_to_other_terrain_types 11
elseif MEDIUM_MAP
    spacing_to_other_terrain_types 13
elseif LARGE_MAP
    spacing_to_other_terrain_types 15
else
    spacing_to_other_terrain_types 18
endif

}
```

---

### 499

> **They ask:** Add loose trees.
>
> > *[Map of 7,360 characters, whole in the lesson itself.]*

**Vitruvius:** After the third block `create_object FORAGE`, put this in:

```rms
create_object PALMTREE
{
  number_of_objects               2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players         4
  max_distance_to_players         5
  min_distance_group_placement    2
}

create_object PALMTREE
{
  number_of_objects               20
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on      DESERT
  set_avoid_play_start_areas
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: A lone scout should be in danger. Add predators. I think of this: jaguar: 2.

**Vitruvius:** After the block `create_object JUNGLETREE`, put this in:

```rms
create_object JAGUAR
{
  number_of_objects               2
  set_scaling_to_map_size
  terrain_to_place_on      GRASS3
  set_gaia_object_only
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

> **They ask:** That works. Add woods.

**Vitruvius:** After the block `create_terrain GRASS2`, put this in:

```rms
create_terrain  PALM_DESERT
{
  base_terrain        DESERT
  land_percent        2
  number_of_clumps      9
  clumping_factor      30
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types  1
}

create_terrain  PALM_DESERT
{
  base_terrain        GRASS2
  land_percent        3.5
  number_of_clumps      9
  clumping_factor      30
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types  3
}

create_terrain  JUNGLE
{
  base_terrain        GRASS2
  land_percent        6
  number_of_clumps      9
  clumping_factor      30
  set_scale_by_groups
  set_avoid_player_start_areas
  spacing_to_other_terrain_types  4
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

> **They ask:** Good. Add relics, please. I think of this: relic: 2, at least 25 tiles from the players.

**Vitruvius:** After the block `create_object JAGUAR`, put this in:

```rms
create_object RELIC
{
   number_of_objects              2
   min_distance_to_players         25
   temp_min_distance_group_placement   20
   terrain_to_place_on      GRASS2
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

> **They ask:** That is all. Give me the whole map now, please.

**Vitruvius:** Here it is, with loose trees, the wild beasts, the woods and relics in their places:

> *[Map of 8,756 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 500

> **They ask:** Make the sky alive. I think of this: macaw: 6.
>
> > *[Map of 12,863 characters, whole in the lesson itself.]*

**Vitruvius:** After the second block `create_object PALMTREE`, put this in:

```rms
create_object MACAW
{
   number_of_objects         6
   set_scaling_to_map_size
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. I have read it, not played it.

---

### 501

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The early food is thin. Add game near every town.
>
> The script has 16,219 characters in 655 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-48 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 49-94 <LAND_GENERATION>: 4 blocks, 0 `if`
> 95-227 <TERRAIN_GENERATION>: 32 blocks, 0 `if`
> 228-655 <OBJECTS_GENERATION>: 32 blocks, 2 `if`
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
>   456-466 create_object RELIC for every player
>   469-481 create_object DLC_ORANGEBUSH
>   483-496 create_object STONE
>   498-512 create_object GOLD
>   514-529 create_object FORAGE
>   531-544 create_object DEER
>   546-555 create_object WOLF for every player
>   561-574 create_object FORAGE
>   576-589 create_object GOLD
>   591-604 create_object STONE
>   606-636 if TINY_MAP / else: SHEEP, DEER, BOAR
>   639-649 create_object DLC_BEAR
>   652-655 create_object FALCON
>
> Names that exist: PAGAN_SHRINE = 1712, PRIEST_WITH_RELIC = 1400, FALCON = 1056, BLANKOBJECT = 647, DIRT_MUD = 76, UNDERBRUSH = 71, OAK_BUSH_FOREST = 20.
>
> Actor areas that are taken: 6013 (BLANKOBJECT), 6003 (BLANKOBJECT), 6011 (BLANKOBJECT), 6002 (BLANKOBJECT), 901 (TOWN_CENTER), 902 (DLC_ORANGEBUSH), 903 (STONE), 904 (GOLD), 777 (VILLAGER), 778 (DLC_AOE1PRIEST), 6010 (BLANKOBJECT), 801 (DLC_ORANGEBUSH), 802 (STONE), 803 (GOLD), 804 (FORAGE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 454:
```rms
create_object DEER {
  number_of_objects 2
  number_of_groups 2
  set_loose_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  find_closest
  avoid_actor_area 6013
  avoid_actor_area 901
  avoid_forest_zone 2
  min_distance_group_placement 2
  temp_min_distance_group_placement 13
}
```

---

### 502

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the sky alive.
>
> The script has 38,126 characters in 1,953 lines. What stands where:
> 1-99 before the first section: 0 blocks, 6 `if`
> 100-113 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 114-1347 <LAND_GENERATION>: 60 blocks, 1 `if`
> 1348-1471 <TERRAIN_GENERATION>: 14 blocks, 0 `if`
> 1472-1932 <OBJECTS_GENERATION>: 20 blocks, 4 `if`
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
>   1806 #const ORANGEBUSH 1059
>   1808-1819 create_object ORANGEBUSH
>   1821 #const ACCACIASTUMP 1063
>   1823-1831 create_object ACCACIASTUMP for every player
>   1832-1840 create_object ACCACIASTUMP for every player
>   1842-1851 create_object ACCACIASTUMP
>   1853 #const AFROBOULDER_A 1048
>   1854 #const AFROBOULDER_B 1049
>   1855 #const AFROBOULDER_C 1050
>   1856 #const AFROBUSH 1053
>   1874-1881 create_object DORADO
>   1883-1889 create_object SHORE_FISH
>   1890-1899 if ANTIQUITY_MODE: OYSTERS
>   1901-1909 create_object AFROBOULDER_A
>   1911-1919 create_object AFROBOULDER_B
>   1921-1929 create_object AFROBOULDER_C
> 1933-1942 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 1943-1953 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: STORK = 1028, GNRELEV_LAY_D, GNRELEV_INTENSITY_H, GNRELEV_HEIGHT02, LAYER_D = 41, AFROBUSH = 1053, AFROBOULDER_C = 1050, AFROBOULDER_B = 1049, AFROBOULDER_A = 1048, ACCACIASTUMP = 1063, ORANGEBUSH = 1059, ELEPHANT = 1301, OSTRICH = 1026, ZEBRA = 1019, GOATEE = 1060, WMASK_NOSEASONS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map.

After line 1804:
```rms
create_object STORK
{
   number_of_objects         4
   set_scaling_to_map_size
}
```

---

### 503

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add relics, please.
>
> The script has 34,767 characters in 689 lines. What stands where:
> 1-14 before the first section: 0 blocks, 1 `if`
> 15-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-46 <LAND_GENERATION>: 1 blocks, 2 `if`
> 47-371 <TERRAIN_GENERATION>: 217 blocks, 2 `if`
> 372-689 <OBJECTS_GENERATION>: 23 blocks, 2 `if`
>   374-377 create_object TOWN_CENTER for every player
>   379-385 create_object VILLAGER for every player
>   387-393 create_object SCOUT for every player
>   395-417 if REGICIDE: KING, VILLAGER, CASTLE
>   421-443 if DEATH_MATCH / DEFEND_WONDER / EMPIRE_WARS / else: OAKTREE
>   446-458 create_object FORAGE for every player
>   461-473 create_object GOLD for every player
>   476-489 create_object GOLD for every player
>   492-504 create_object STONE for every player
>   507-519 create_object STONE for every player
>   521-531 create_object SHEEP for every player
>   532-543 create_object SHEEP for every player
>   545-556 create_object DEER for every player
>   558-567 create_object BOAR for every player
>   569-588 create_object WOLF for every player
>   592-603 create_object FORAGE
>   606-617 create_object GOLD
>   620-631 create_object STONE
>   634-641 create_object SHEEP
>   642-651 create_object DEER
>   652-659 create_object BOAR
>   661-670 create_object WOLF
>   672-676 create_object SHORE_FISH
>   678-683 create_object FISH
>   686-689 create_object HAWK
>
> Names that exist: SPECIAL_CENTER, OAK_BUSH_FOREST = 20, UNDERBRUSH = 71, CLEARINGS_AND_PONDS, YES_CLEARINGS, NO_CLEARINGS.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 418:
```rms
/* relic balance from DE */
create_object RELIC
{
  max_distance_to_other_zones 2
  avoid_forest_zone 1
  min_distance_to_players 25
  set_circular_placement
  min_distance_group_placement 1
  if TINY_MAP
    number_of_objects            5
    temp_min_distance_group_placement 35
  elseif SMALL_MAP
    number_of_objects            5
    temp_min_distance_group_placement 38
  elseif MEDIUM_MAP
    number_of_objects            5
    temp_min_distance_group_placement 38
  elseif LARGE_MAP
    number_of_objects            7
    temp_min_distance_group_placement 48
  elseif HUGE_MAP
    number_of_objects            8
    temp_min_distance_group_placement 52
  else
    number_of_objects            999
    temp_min_distance_group_placement 52
  endif
}
```

---

### 504

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: We also want to play this on Tiny and on the largest maps. Let the numbers follow the size.
>
> The script has 57,560 characters in 2,706 lines. What stands where:
> 1-8 before the first section: 0 blocks, 0 `if`
> 9-12 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 13-2201 <LAND_GENERATION>: 130 blocks, 10 `if`
>   ... more ...
>     1557-1572 create_land
>     1574-1589 create_land
>     1591-1606 create_land
>     1608-1623 create_land
>     1625-1640 create_land
>   1642 elseif POS_4V2
>     1644-1659 create_land
>     1661-1676 create_land
>     1678-1693 create_land
>     1695-1710 create_land
>     1712-1727 create_land
>     1729-1744 create_land
>     1746-1761 create_land
>     1763-1778 create_land
>   1780 elseif POS_2V4
>     1782-1797 create_land
>     1799-1814 create_land
>     1816-1831 create_land
>     1833-1848 create_land
>     1850-1865 create_land
>     1867-1882 create_land
>     1884-1899 create_land
>     1901-1916 create_land
>   1918 elseif POS_7FFA
>     1920-1931 create_land
>     1933-1944 create_land
>     1946-1957 create_land
>     1959-1976 if LNR_ATEAMLEFT / else
>     1978-1989 create_land
>     1991-2002 create_land
>     2004-2015 create_land
>     2017-2033 if LNR_ATEAMLEFT / else
>   2035 elseif POS_8FFA
>     2037-2048 create_land
>     2050-2061 create_land
>     2063-2074 create_land
>     2076-2087 create_land
>     2089-2100 create_land
>     2102-2113 create_land
>     2115-2126 create_land
>     2128-2139 create_land
>   2141 endif of POS_4V4
>   2145-2152 create_land
>   2154-2175 create_land
>   2177-2200 create_land
> 2202-2603 <TERRAIN_GENERATION>: 43 blocks, 0 `if`
> 2604-2699 <OBJECTS_GENERATION>: 1 blocks, 1 `if`
> 2700-2706 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
>
> Names that exist: GNRELEV_LAY_A, GNRELEV_INTENSITY_I, GNRELEV_HEIGHT02, GNR_STANDARDFISH, GNR_NORMALBIRDS, GNR_HOMESTRAGGLE, GNR_CLASSICPRED, GNR_CLASSICLURES, GNR_GIVELURES, GNR_HUNT4MODERN, GNR_GIVEHUNT, GNR_HERD22CLASSIC_B, GNR_HERD4CLASSIC_A, GNR_GIVEHERD_B, GNR_GIVEHERD_A, GNR_RESCLOSE.
>
> Actor areas that are taken: 66 (GOLD).
>
> Lines 2145 to 2152:
> ```rms
> create_land
> {
>   terrain_type                     BEACH
>   land_percent                     100
>   border_fuzziness                 5
>   clumping_factor                  100
>   left_border    95
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the sizes in order and takes the first that is true; `else` serves all the others. On Medium nothing changes.

Instead of lines 2145 to 2152:
```rms
create_land
{
  terrain_type                     BEACH
  land_percent                     100
  border_fuzziness                 5
  clumping_factor                  100
if TINY_MAP
  left_border    94
elseif SMALL_MAP
  left_border    94
elseif MEDIUM_MAP
  left_border    95
elseif LARGE_MAP
  left_border    96
elseif HUGE_MAP
  left_border    97
elseif GIGANTIC_MAP
  left_border    98
elseif LUDIKRIS_MAP
  left_border    99
endif
}
```

---

### 505

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give the players something in the field to fight for.
>
> The script has 18,221 characters in 808 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-205 <LAND_GENERATION>: 13 blocks, 0 `if`
> 206-218 <TERRAIN_GENERATION>: 1 blocks, 0 `if`
> 219-808 <OBJECTS_GENERATION>: 26 blocks, 16 `if`
>   ... more ...
>   268-292 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   294-300 create_object DORADO
>   301-307 create_object TUNA
>   308-314 create_object SNAPPER
>   315-332 dice: 2 chances
>   334-340 create_object SHORE_FISH
>   341-347 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   349-367 create_object DORADO
>   368-386 create_object TUNA
>   387-405 create_object SNAPPER
>   406-447 dice: 2 chances
>   449-455 create_object SHORE_FISH
>   456-461 create_object RELIC
>   462-465 dice: AMERICANSTYLE, EUROPEANSTYLE
>   467-475 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   477-479 if SPLITNOMAD / STANDARD_RESOURCES
>   481-496 if DEATH_MATCH / else
>   498-500 if SPLITNOMAD / STANDARD_RESOURCES
>   502-525 if DEATH_MATCH / else
>   527-529 if SPLITNOMAD / STANDARD_RESOURCES
>   531-545 if DEATH_MATCH / else
>   547-549 if SPLITNOMAD / STANDARD_RESOURCES
>   551-565 if DEATH_MATCH / else
>   567-569 if SPLITNOMAD / STANDARD_RESOURCES
>   571-583 if DEATH_MATCH / else
>   585-587 if SPLITNOMAD / STANDARD_RESOURCES
>   589-594 create_object SCOUT for every player
>   596-605 create_object SHEEP for every player
>   607-616 create_object SHEEP for every player
>   618-627 create_object SHEEP for every player
>   629-638 create_object DEER for every player
>   640-649 create_object BOAR for every player
>   651-660 create_object BOAR for every player
>   663-674 create_object GOLD for every player
>   676-687 create_object GOLD for every player
>   689-701 create_object GOLD for every player
>   704-715 create_object STONE for every player
>   717-729 create_object STONE for every player
>   732-742 create_object FORAGE for every player
>   743-755 if LARGE_MAP: FORAGE
>   757-769 if HUGE_MAP: FORAGE
>   771-783 if GIGANTIC_MAP: FORAGE
>   787 #define FOREST__
>   790-799 create_object OAK_FOREST_TREE for every player
>   800-808 create_object OAK_FOREST_TREE for every player
>
> Names that exist: FOREST__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 784:
```rms
create_object GOLD
{
  number_of_objects          3
  group_variance 1
  number_of_groups           1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 20
  place_on_specific_land_id     330
}

create_object GOLD
{
  number_of_objects          3
  group_variance 1
  number_of_groups           1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 20
  place_on_specific_land_id     330
}

create_object GOLD
{
  number_of_objects          3
  group_variance 1
  number_of_groups           1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement 20
  place_on_specific_land_id     331
}
```

---

### 506

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things. I think of this: flower bed: 20.
>
> The script has 15,603 characters in 776 lines. What stands where:
> 2-28 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 29-38 <LAND_GENERATION>: 1 blocks, 0 `if`
> 39-53 <ELEVATION_GENERATION>: 2 blocks, 0 `if`
> 54-126 <TERRAIN_GENERATION>: 9 blocks, 0 `if`
> 127-776 <OBJECTS_GENERATION>: 23 blocks, 28 `if`
>   ... more ...
>   255-258 dice: AMERICANSTYLE, EUROPEANSTYLE
>   260-268 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   270-272 if SPLITNOMAD / STANDARD_RESOURCES
>   274-289 if DEATH_MATCH / else
>   291-293 if SPLITNOMAD / STANDARD_RESOURCES
>   295-318 if DEATH_MATCH / else
>   320-322 if SPLITNOMAD / STANDARD_RESOURCES
>   324-338 if DEATH_MATCH / else
>   340-342 if SPLITNOMAD / STANDARD_RESOURCES
>   344-358 if DEATH_MATCH / else
>   360-362 if SPLITNOMAD / STANDARD_RESOURCES
>   364-376 if DEATH_MATCH / else
>   378-380 if SPLITNOMAD / STANDARD_RESOURCES
>   382-387 create_object SCOUT for every player
>   389-398 create_object SHEEP for every player
>   400-409 create_object SHEEP for every player
>   411-420 create_object SHEEP for every player
>   422-431 create_object DEER for every player
>   433-442 create_object BOAR for every player
>   444-453 create_object BOAR for every player
>   456-467 create_object GOLD for every player
>   469-480 create_object GOLD for every player
>   483-495 create_object GOLD for every player
>   498-509 create_object STONE for every player
>   512-524 create_object STONE for every player
>   527-537 create_object FORAGE for every player
>   538-549 if TINY_MAP: GOLD
>   551-562 if SMALL_MAP: GOLD
>   564-576 if MEDIUM_MAP: GOLD
>   578-590 if LARGE_MAP: GOLD
>   592-604 if HUGE_MAP: GOLD
>   606-618 if GIGANTIC_MAP: GOLD
>   620-632 if TINY_MAP: STONE
>   634-646 if SMALL_MAP: STONE
>   648-660 if MEDIUM_MAP: STONE
>   662-674 if LARGE_MAP: STONE
>   676-688 if HUGE_MAP: STONE
>   690-702 if GIGANTIC_MAP: STONE
>   704-716 if LARGE_MAP: FORAGE
>   718-730 if HUGE_MAP: FORAGE
>   732-744 if GIGANTIC_MAP: FORAGE
>   748-753 create_object SHORE_FISH
>   756 #define PINE__
>   759-767 create_object PINE_FOREST_TREE for every player
>   768-776 create_object PINE_FOREST_TREE for every player
>
> Names that exist: GROUND = 3, PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 747:
```rms
create_object FLOWER_BED
{
  number_of_objects 20
  set_scaling_to_map_size
  temp_min_distance_group_placement 20
  terrain_to_place_on GROUND
}
```

---

### 507

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees. I think of this: baobab tree: 1; acacia tree: 1.
>
> The script has 76,642 characters in 4,227 lines. What stands where:
> 4-9 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 10-697 <LAND_GENERATION>: 55 blocks, 0 `if`
> 698-1229 <TERRAIN_GENERATION>: 51 blocks, 0 `if`
> 1230-1263 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 1264-4227 <OBJECTS_GENERATION>: 249 blocks, 3 `if`
>   ... more ...
>   1386 #const CENTRALBUILDING 1378
>   1388-1396 create_object BLANKOBJECT
>   1398-1406 create_object BLANKOBJECT
>   1408-1422 create_object BLANKOBJECT
>   1424-1440 create_object CENTRALBUILDING
>   1444 #const ECOCAMPTERRAIN 46
>   1445 #define STRANGEROOM
>   1451-1459 create_object MAP_REVEALER
>   1461-1469 create_object MAP_REVEALER
>   1471-1479 create_object MAP_REVEALER
>   1481-1490 create_object DLC_STELAE_C
>   1492-1501 create_object MAP_REVEALER
>   1503-1521 create_object MAP_REVEALER
>   1523-1531 create_object MAP_REVEALER
>   1533-1541 create_object STRANGETRADE
>   1543-1551 create_object SIEGE_WORKSHOP
>   1553-1563 create_object MAP_REVEALER
>   1565-1573 create_object SKELETON
>   1575-1584 create_object MRTORCH
>   1586-1594 create_object GOODSIES
>   1596-1604 create_object SOMEBARRELS
>   1606-1616 create_object DLC_SHOTELWARRIOR
>   1621-1630 create_object MAP_REVEALER
>   1632-1640 create_object MAP_REVEALER
>   1642-1650 create_object MAP_REVEALER
>   1652-1661 create_object DLC_STELAE_C
>   1663-1672 create_object MAP_REVEALER
>   1674-1692 create_object MAP_REVEALER
>   1694-1702 create_object MAP_REVEALER
>   1704-1712 create_object STRANGETRADE
>   1714-1722 create_object SIEGE_WORKSHOP
>   1724-1734 create_object MAP_REVEALER
>   1736-1744 create_object SKELETON
>   1746-1755 create_object MRTORCH
>   1757-1765 create_object GOODSIES
>   1767-1775 create_object SOMEBARRELS
>   1777-1787 create_object DLC_SHOTELWARRIOR
>   1789-1797 create_object BAOBAB_TREE
>   1799-1807 create_object ACACIA_TREE
>   1811-1821 create_object MAP_REVEALER
>   1823-1831 create_object MAP_REVEALER
>   1833-1841 create_object MAP_REVEALER
>   1843-1852 create_object DLC_STELAE_C
>   1854-1863 create_object MAP_REVEALER
>   1865-1883 create_object MAP_REVEALER
>   ... more ...
>
> Names that exist: BAOBAB_TREE = 1052, ACACIA_TREE = 1063, 18_MILITARYBUILD, 13_MILITARYBUILD, 8_MILITARYBUILD, AXUM_12VERYFAR, AXUM_12FAR, AXUM_12OUTSIDE, AXUM_12MEDIUM, AXUM_8OUTSIDE, STRANGEROOM, ECOCAMPTERRAIN = 46, CENTRALBUILDING = 1378, BLANKOBJECT = 647, PEKNASOCHA = 1279, SOMEBARRELS = 1330.
>
> Actor areas that are taken: 125 (MAP_REVEALER), 130 (MAP_REVEALER), 132 (MAP_REVEALER), 133 (MAP_REVEALER), 131 (DLC_STELAE_C), 134 (MAP_REVEALER), 137 (MAP_REVEALER), 135 (MAP_REVEALER), 3374 (BARRACKS), 3375 (ARCHERY_RANGE), 11 (FLAG_C), 2010 (BLANKOBJECT), 2009 (HEAVY_SCORPION), 2011 (STRANGETRADE), 1781 (CASTLE), 1782 (DLC_CAMELARCHER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1617:
```rms
create_object BAOBAB_TREE
{
  number_of_objects 1
  number_of_groups 4
  set_gaia_object_only
  actor_area_to_place_in 22
  temp_min_distance_group_placement 4
  avoid_actor_area 3373
}

create_object ACACIA_TREE
{
  number_of_objects 1
  number_of_groups 4
  set_gaia_object_only
  actor_area_to_place_in 22
  temp_min_distance_group_placement 6
  avoid_actor_area 3373
}
```

---

### 508

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `if 2_TEAM_GAME`. It is made for one number of players only. Make it fit for the others.
>
> The script has 24,734 characters in 958 lines. What stands where:
> 1-5 before the first section: 0 blocks, 0 `if`
> 6-11 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 12-476 <LAND_GENERATION>: 19 blocks, 2 `if`
>   14 base_terrain DLC_WATER5
>   16-29 if 2_TEAM_GAME
>   31-75 if 1_PLAYER_GAME / 2_PLAYER_GAME / 3_PLAYER_GAME / 4_PLAYER_GAME / 5_PLAYER_GAME / ...
>   78-106 create_land
>   107-141 create_land
>   142-172 create_land
>   173-203 create_land
>   205-222 create_land
>   223-253 create_land
>   254-284 create_land
>   285-319 create_land
>   320-348 create_land
>   351-362 create_land
>   363-374 create_land
>   375-386 create_land
>   389-400 create_land
>   401-412 create_land
>   415-426 create_land
>   427-438 create_land
>   439-450 create_land
>   451-462 create_land
>   463-474 create_land
> 477-501 <ELEVATION_GENERATION>: 6 blocks, 0 `if`
> 502-604 <TERRAIN_GENERATION>: 45 blocks, 0 `if`
> 605-660 <CONNECTION_GENERATION>: 3 blocks, 1 `if`
> 661-958 <OBJECTS_GENERATION>: 26 blocks, 1 `if`
>
> Names that exist: BALANCED_TEAMS, T1_DOWN, T1_UP, ASSIGN_LAND_9, ASSIGN_LAND_1, ASSIGN_LAND_6, ASSIGN_LAND_4, ASSIGN_LAND_8, ASSIGN_LAND_2, ASSIGN_LAND_7, ASSIGN_LAND_3, ASSIGN_LAND_5, BEACH_BUILDABLE = 80, GRAVEL = 70.
>
> Actor areas that are taken: 14 (DLC_ORANGEBUSH), 15 (GOLD).
>
> Lines 16 to 29:
> ```rms
> if 2_TEAM_GAME
> start_random
> percent_chance 50 #define T1_UP
> percent_chance 50 #define T1_DOWN
> end_random
>
> if FIXED_POSITIONS
> if TEAM1_SIZE2
>         #define BALANCED_TEAMS
> endif
>
> endif
>
> endif
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 16 to 29:
```rms
if 2_TEAM_GAME
  start_random
    percent_chance 50 #define T1_UP
    percent_chance 50 #define T1_DOWN
  end_random
  if FIXED_POSITIONS
    if 4_PLAYER_GAME
      if TEAM1_SIZE2
        #define BALANCED_TEAMS
      endif
    elseif 6_PLAYER_GAME
      if TEAM1_SIZE3
        if TEAM2_SIZE3
          #define BALANCED_TEAMS
        endif
      endif
    elseif 8_PLAYER_GAME
      if TEAM1_SIZE4
        if TEAM2_SIZE4
          #define BALANCED_TEAMS
        endif
      endif
    endif
  endif
endif
```

---

### 509

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want hunting out in the field, for whoever gets there first. I think of this: deer: 1.
>
> The script has 13,625 characters in 714 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-18 <LAND_GENERATION>: 1 blocks, 0 `if`
> 19-156 <TERRAIN_GENERATION>: 11 blocks, 0 `if`
> 157-172 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 173-714 <OBJECTS_GENERATION>: 25 blocks, 16 `if`
>   ... more ...
>   213 #define HOVINKO
>   214-219 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   221 #const STORMY_DOG 862
>   222-246 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   248-254 create_object DORADO
>   255-261 create_object TUNA
>   262-268 create_object SNAPPER
>   269-286 dice: 2 chances
>   288-294 create_object SHORE_FISH
>   295-300 create_object RELIC
>   301-304 dice: AMERICANSTYLE, EUROPEANSTYLE
>   306-314 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   316-318 if SPLITNOMAD / STANDARD_RESOURCES
>   320-335 if DEATH_MATCH / else
>   337-339 if SPLITNOMAD / STANDARD_RESOURCES
>   341-364 if DEATH_MATCH / else
>   366-368 if SPLITNOMAD / STANDARD_RESOURCES
>   370-384 if DEATH_MATCH / else
>   386-388 if SPLITNOMAD / STANDARD_RESOURCES
>   390-404 if DEATH_MATCH / else
>   406-408 if SPLITNOMAD / STANDARD_RESOURCES
>   410-422 if DEATH_MATCH / else
>   424-426 if SPLITNOMAD / STANDARD_RESOURCES
>   428-433 create_object SCOUT for every player
>   435-446 create_object GOLD for every player
>   449-460 create_object GOLD for every player
>   463-475 create_object GOLD for every player
>   478-489 create_object STONE for every player
>   492-504 create_object STONE for every player
>   505-517 if LARGE_MAP: FORAGE
>   519-531 if HUGE_MAP: FORAGE
>   533-545 if GIGANTIC_MAP: FORAGE
>   549-555 create_object SHORE_FISH
>   557-566 create_object SHEEP for every player
>   568-579 create_object FORAGE for every player
>   581-602 create_object BOAR
>   604-625 create_object FORAGE
>   627-642 create_object FORAGE
>   644-663 create_object SHEEP
>   665-674 create_object TURKEY
>   678 #define PINE__
>   680-686 create_object PINETREE
>   688-694 create_object PINETREE
>   697-705 create_object PINE_FOREST_TREE for every player
>   706-714 create_object PINE_FOREST_TREE for every player
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 675:
```rms
create_object DEER
{
start_random
percent_chance 40
number_of_objects 2
number_of_groups 50
percent_chance 40
number_of_objects 2
number_of_groups 50
percent_chance 20
number_of_objects 2
number_of_groups 50
end_random

  set_gaia_object_only
terrain_to_place_on SHALLOW
min_distance_group_placement 4
}

create_object DEER
{
number_of_objects 1
number_of_groups 80
  set_gaia_object_only
terrain_to_place_on SHALLOW
min_distance_group_placement 3
}
```

---

### 510

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more. I think of this: forest, 100 percent; forest, 100 percent; forest, 100 percent; forest, 100 percent; forest, 100 percent.
>
> The script has 15,217 characters in 662 lines. What stands where:
> 1-10 before the first section: 0 blocks, 0 `if`
> 11-17 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 18-70 <LAND_GENERATION>: 1 blocks, 1 `if`
> 71-169 <TERRAIN_GENERATION>: 15 blocks, 0 `if`
>   73 create_terrain FOREST
>   74 create_terrain FOREST
>   75 create_terrain FOREST
>   76 create_terrain FOREST
>   78 create_terrain GRASS
>   81-88 create_terrain FOREST
>   91-98 create_terrain UNDERBRUSH
>   99-106 create_terrain UNDERBRUSH
>   108-115 create_terrain LEAVES
>   116-124 create_terrain LEAVES
>   126-133 create_terrain GRASS3
>   134-141 create_terrain GRASS3
>   143-150 create_terrain DIRT
>   152-159 create_terrain DIRT2
>   161-167 create_terrain DIRT3
> 170-662 <OBJECTS_GENERATION>: 35 blocks, 2 `if`
>
> Names that exist: TOO_MANY_PLAYERS, FALCON = 1056, STUMP_TEMP = 415, BLANKOBJECT = 647, TERRAIN_BLOCKER = 1613, ONGRID_PLACEHOLDER = 278, UNDERBRUSH = 71.
>
> Actor areas that are taken: 1 (BLANKOBJECT), 2 (BLANKOBJECT), 3 (TERRAIN_BLOCKER), 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 72:
```rms
/* outside forest */
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
create_terrain FOREST { base_terrain LEAVES land_percent 100 set_avoid_player_start_areas 23 }
```

---

### 511

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Look at `create_elevation 1`. It is made for one number of players only. Make it fit for the others.
>
> The script has 202,903 characters in 7,129 lines. What stands where:
> 1-1921 before the first section: 0 blocks, 75 `if`
> 1922-2237 <PLAYER_SETUP>: 0 blocks, 7 `if`
> 2238-2279 <LAND_GENERATION>: 2 blocks, 0 `if`
> 2280-2289 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   2282-2288 create_elevation 1
> 2290-2330 <CLIFF_GENERATION>: 0 blocks, 2 `if`
> 2331-2947 <TERRAIN_GENERATION>: 78 blocks, 1 `if`
> 2948-7129 <OBJECTS_GENERATION>: 143 blocks, 61 `if`
>
> Names that exist: PLACEHOLDER_TERRAIN = 64, AESTHETICS, LF_F, LM_F, LF_E, LM_E, LF_D, LM_D, LF_C, LM_C, LF_B, LM_B, LF_A, LM_A, EXTRA_STUFF, LIMIT_GENERATION.
>
> Actor areas that are taken: 1020 (LUMBER_CAMP), 1120 (VILLAGER), 1220 (PH_GENERIC_OFF), 1021 (LUMBER_CAMP), 1121 (VILLAGER), 1221 (PH_GENERIC_OFF), 1022 (LUMBER_CAMP), 1122 (VILLAGER), 1222 (PH_GENERIC_OFF), 1300 (HOUSE), 1310 (BARRACKS), 1320 (BLACKSMITH), 500 (BOULDER_A), 501 (BOULDER_A), 502 (PLANT_DEAD), 101 (RELIC).
>
> Lines 2282 to 2288:
> ```rms
> create_elevation 1
>   {
>     enable_balanced_elevation
>     base_terrain PLACEHOLDER_TERRAIN
>       number_of_tiles 256
>       number_of_clumps 128
>   }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The game asks the numbers of players in order and takes the first that is true. For four players nothing changes.

Instead of lines 2282 to 2288:
```rms
  create_elevation 1
  {
    enable_balanced_elevation
    base_terrain PLACEHOLDER_TERRAIN

    if 2_PLAYER_GAME
      number_of_tiles 128
      number_of_clumps 64
    elseif 3_PLAYER_GAME
      number_of_tiles 192
      number_of_clumps 96
    elseif 4_PLAYER_GAME
      number_of_tiles 256
      number_of_clumps 128
    elseif 5_PLAYER_GAME
      number_of_tiles 320
      number_of_clumps 160
    elseif 6_PLAYER_GAME
      number_of_tiles 384
      number_of_clumps 192
    elseif 7_PLAYER_GAME
      number_of_tiles 448
      number_of_clumps 224
    elseif 8_PLAYER_GAME
      number_of_tiles 512
      number_of_clumps 256
    endif
  }
```

---

### 512

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add woods.
>
> The script has 46,329 characters in 1,731 lines. What stands where:
> 1-639 before the first section: 0 blocks, 37 `if`
> 640-677 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 678-771 <LAND_GENERATION>: 1 blocks, 5 `if`
> 772-813 <ELEVATION_GENERATION>: 1 blocks, 1 `if`
> 814-988 <TERRAIN_GENERATION>: 17 blocks, 1 `if`
>   816-820 if SNOWY_BIOME / SAVANNAH_BIOME / JUNGLE_BIOME / AUTUMN_BIOME
>   823-831 create_terrain MED_WATER
>   832-840 create_terrain DEEP_WATER
>   842-849 create_terrain LAND_A
>   851-858 create_terrain PLACEHOLDER_TERRAIN
>   860-866 create_terrain LAND_A
>   867-873 create_terrain LAND_A
>   876-884 create_terrain FOREST_A
>   887-900 create_terrain LAND_A
>   904-911 create_terrain LAND_A
>   914-922 create_terrain FOREST_A
>   925-932 create_terrain LAND_B
>   934-941 create_terrain LEAF_TYPE
>   944-952 create_terrain FOREST_A
>   955-962 create_terrain LAND_C
>   963-970 create_terrain LAND_D
>   973-979 create_terrain FOREST_B
>   980-986 create_terrain FOREST_C
> 989-1092 <CONNECTION_GENERATION>: 4 blocks, 1 `if`
> 1093-1731 <OBJECTS_GENERATION>: 34 blocks, 4 `if`
>
> Names that exist: FOREST_A = 13, LAND_A = 14, MASKING_UNIT = 127, OUTLAW = 158, REED_TREE = 1350, BEACH_ICY = 37, ROAD_KOTH = 40, SPECIAL_CENTER, ISLAND_27, ISLAND_26, ISLAND_25, SHORE_FISH_TYPE = 69, SECONDARY_FISH_TYPE = 455, FISH_TYPE = 458, BIRD_TYPE = 816, PREDATOR_TYPE = 126.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 901:
```rms
/* re-fill some forest */
create_terrain FOREST_A
{
  base_terrain LAND_A
  spacing_to_other_terrain_types 3
  land_percent 10
  start_random
    percent_chance 5  number_of_clumps 8
    percent_chance 15  number_of_clumps 10
    percent_chance 30  number_of_clumps 12
    percent_chance 30  number_of_clumps 14
    percent_chance 15  number_of_clumps 16
    percent_chance 5  number_of_clumps 18
  end_random
  set_avoid_player_start_areas 17
  set_scale_by_groups
}
```

---

### 513

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground prettier with small things.
>
> The script has 29,365 characters in 978 lines. What stands where:
> 1-79 before the first section: 0 blocks, 2 `if`
> 80-96 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 97-118 <LAND_GENERATION>: 2 blocks, 0 `if`
> 119-131 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 132-135 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 136-349 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
> 350-978 <OBJECTS_GENERATION>: 14 blocks, 4 `if`
>   351 if TERRAIN_DEBUGGING
>   352 else
>     353 #define PRELIMINARIES
>     354-391 if PRELIMINARIES: PLACEHOLDER_GENERIC
>     393 #include_drs includes/town_centres.inc
>     394 #include_drs includes/villagers.inc
>     395 #include_drs includes/scouts.inc
>     396 #include_drs includes/walls.inc
>     398 #include_drs includes/defend_wonder.inc
>     399 #include_drs includes/regicide.inc
>     400 #include_drs includes/capture_relic.inc
>     402-451 if NOMAD_START / else
>     453 if INFINITE_RESOURCES
>     454 else
>       455-524 create_object FORAGE_BUSH
>       526-534 create_object PLACEHOLDER_GENERIC
>       536-604 create_object GOLD
>       606-614 create_object PLACEHOLDER_GENERIC
>       616-684 create_object STONE
>       686-694 create_object PLACEHOLDER_GENERIC
>       696-767 create_object HUNTABLE_SMALL_B
>       769-840 create_object HUNTABLE_B
>     841 endif of INFINITE_RESOURCES
>     843 #include_drs includes/neritic.inc
>     845 #const REEDS_SPACING 12
>     846 #include_drs includes/reeds.inc
>     848-880 if DEATH_MATCH / else: FELLED_TREE
>     882 #define RELIC_TYPE_BALANCED
>     884 #include_drs includes/relics.inc
>     885 #include_drs includes/remote_resources.inc
>     887 #define EXTRA_STUFF
>     888 if EXTRA_STUFF
>       889-899 if EMPIRE_WARS_MODE / ESCALATION_MODE
>       901 #define AESTHETICS
>       902 if AESTHETICS
>         903 #include_drs includes/birds.inc
>         905-909 create_object BIRD_A
>         911-915 create_object BIRD_B
>         917-928 create_object STUMP
>         930-941 create_object STUMP
>         943-954 create_object STUMP
>         956-974 create_object OLD_STONE_HEAD
>       976 endif of AESTHETICS
>     977 endif of EXTRA_STUFF
>   978 endif of TERRAIN_DEBUGGING
>
> Names that exist: AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_GROUPS = 16, PREDATOR_GROUPS = 8, REEDS_SPACING = 12, LUREABLE_ADDITIONAL_COUNT = 2, LUREABLE_COUNT = 3, HUNTABLE_DISTANCE = 16, HUNTABLE_GROUPS = 2, HUNTABLE_COUNT = 4, HERDABLE_GROUPS = 3, HERDABLE_COUNT = 3, HERDABLE_STARTING_COUNT_SIX, STONE_SECONDARY.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1000 (FORAGE_BUSH), 11000 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 1040 (HUNTABLE_SMALL_B), 1045 (HUNTABLE_B), 1300 (FELLED_TREE), 0 (STUMP), 8000 (OLD_STONE_HEAD).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 975:
```rms
        create_object SKELETON
        {
          number_of_objects 1024
          temp_min_distance_group_placement 1
          actor_area_to_place_in 8000
        }
```

---

[Next page](grow_v1_25.md)
