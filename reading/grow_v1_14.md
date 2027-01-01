# For the next class: a finished map grows, piece by piece, page 14 of 34

### 282

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want hunting out in the field, for whoever gets there first.
>
> The script has 20,477 characters in 962 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-135 <LAND_GENERATION>: 2 blocks, 6 `if`
> 136-162 <TERRAIN_GENERATION>: 3 blocks, 0 `if`
> 163-236 <ELEVATION_GENERATION>: 0 blocks, 7 `if`
> 237-962 <OBJECTS_GENERATION>: 18 blocks, 19 `if`
>   237 #define TCMODE
>   238-244 create_object TOWN_CENTER for every player
>   244 #define INGENTING #define NORMALVILLS
>   245-250 create_object VILLAGER for every player
>   251-270 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   271 #define NIC
>   272-276 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   277 #define HOVINKO
>   279-287 create_object SHEEP for every player
>   289-299 create_object GOLD for every player
>   301-311 create_object STONE for every player
>   312-357 if TINY_MAP: GOLD, STONE
>   359-404 if SMALL_MAP: GOLD, STONE
>   406-451 if MEDIUM_MAP: GOLD, STONE
>   453-498 if LARGE_MAP: GOLD, STONE
>   500-545 if HUGE_MAP: GOLD, STONE
>   547-592 if GIGANTIC_MAP: GOLD, STONE
>   594-599 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   601 #const STORMY_DOG 862
>   602-626 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   628-634 create_object DORADO
>   635-641 create_object TUNA
>   642-648 create_object SNAPPER
>   649-666 dice: 2 chances
>   668-674 create_object SHORE_FISH
>   676-682 create_object SHORE_FISH
>   684-691 create_object SNAPPER
>   692-698 dice: CAPTAINFINGRAND, CAPTAINFINGOOD, CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   700-718 create_object DORADO
>   719-737 create_object TUNA
>   738-756 create_object SNAPPER
>   757-798 dice: 2 chances
>   800-806 create_object SHORE_FISH
>   807-812 create_object RELIC
>   813-816 dice: AMERICANSTYLE, EUROPEANSTYLE
>   818-826 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   828-830 if SPLITNOMAD / STANDARD_RESOURCES
>   832-847 if DEATH_MATCH / else
>   849-851 if SPLITNOMAD / STANDARD_RESOURCES
>   853-876 if DEATH_MATCH / else
>   878-880 if SPLITNOMAD / STANDARD_RESOURCES
>   882-896 if DEATH_MATCH / else
>   898-900 if SPLITNOMAD / STANDARD_RESOURCES
>   902-916 if DEATH_MATCH / else
>   918-920 if SPLITNOMAD / STANDARD_RESOURCES
>   ... more ...
>
> Names that exist: APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP, STONELIKESHIT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground.

After line 277:
```rms
if TINY_MAP
create_object BOAR
{
     number_of_objects 4
     set_gaia_object_only
terrain_to_place_on DIRT3
}
endif

if SMALL_MAP
create_object BOAR
{
     number_of_objects 6
     set_gaia_object_only
terrain_to_place_on DIRT3
}
endif

if MEDIUM_MAP
create_object BOAR
{
     number_of_objects 8
     set_gaia_object_only
terrain_to_place_on DIRT3
}
endif

if LARGE_MAP
create_object BOAR
{
     number_of_objects 12
     set_gaia_object_only
terrain_to_place_on DIRT3
}
endif

if HUGE_MAP
create_object BOAR
{
     number_of_objects 16
     set_gaia_object_only
terrain_to_place_on DIRT3
}
endif

if GIGANTIC_MAP
create_object BOAR
{
     number_of_objects 16
     set_gaia_object_only
terrain_to_place_on DIRT3
}
endif
```

---

### 283

> **They ask:** How do I say that something shall be there except in one mode?

**Vitruvius:** There is no word for "not". Leave the first half empty and use `else`:

```rms
if INFINITE_RESOURCES
else
create_object GOLD {
  set_place_for_every_player
  number_of_objects 7
  min_distance_to_players 10
  max_distance_to_players 14
}
endif
```

---

### 284

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied.
>
> The script has 16,786 characters in 839 lines. What stands where:
> 2-6 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 7-57 <LAND_GENERATION>: 2 blocks, 0 `if`
> 58-172 <TERRAIN_GENERATION>: 16 blocks, 1 `if`
>   59-64 create_terrain GRASS_SNOW
>   66-71 create_terrain LEAVES
>   73-78 create_terrain ICE
>   80-84 create_terrain BAMBOO
>   86-91 create_terrain LEAVES
>   93-98 create_terrain ICE
>   100-104 create_terrain BAMBOO
>   106-111 create_terrain LEAVES
>   113-118 create_terrain ICE
>   120-124 create_terrain BAMBOO
>   127-131 create_terrain BAMBOO
>   133-138 create_terrain SNOW_FOREST
>   140-145 create_terrain LEAVES
>   147-152 create_terrain GRASS
>   154-158 create_terrain ICE
>   160-165 create_terrain GRASS2
>   165 #define STANDARD_RESOURCES
>   166-168 if TINY_MAP / SMALL_MAP
>   169 #define TEAM_RANDOM
> 173-839 <OBJECTS_GENERATION>: 20 blocks, 29 `if`
>
> Names that exist: SNOWPINE__, BAMBOO__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 125:
```rms
create_terrain LEAVES {
  base_terrain BAMBOO
  land_percent 99
  number_of_clumps 999
  spacing_to_other_terrain_types 1
}

create_terrain GRASS {
  base_terrain BAMBOO
  land_percent 99
  number_of_clumps 999
}
```

---

### 285

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees. I think of this: palmtree: 2 for every player, at least 4 tiles from the players; palmtree: 3 for every player, at least 6 tiles from the players.
>
> The script has 22,176 characters in 693 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-18 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 19-30 <LAND_GENERATION>: 1 blocks, 0 `if`
> 31-45 <ELEVATION_GENERATION>: 0 blocks, 1 `if`
> 46-195 <TERRAIN_GENERATION>: 73 blocks, 0 `if`
> 196-211 <CONNECTION_GENERATION>: 2 blocks, 0 `if`
> 212-693 <OBJECTS_GENERATION>: 29 blocks, 1 `if`
>   214-221 create_object BLANKOBJECT
>   222-229 create_object BLANKOBJECT
>   230-238 create_object BLANKOBJECT
>   239-247 create_object BLANKOBJECT
>   249-255 create_object DLC_FERN_PATCH
>   257-261 create_object GRASS_GREEN
>   266-269 create_object TOWN_CENTER for every player
>   271-277 create_object VILLAGER for every player
>   279-285 create_object SCOUT for every player
>   287-309 if REGICIDE: KING, VILLAGER, CASTLE
>   312-325 create_object FORAGE for every player
>   328-342 create_object GOLD for every player
>   345-359 create_object GOLD for every player
>   362-384 create_object GOLD for every player
>   387-403 create_object STONE for every player
>   406-430 create_object STONE for every player
>   433-441 create_object DLC_WATERBUFFALO for every player
>   444-464 create_object DLC_WATERBUFFALO for every player
>   465-484 create_object DLC_WATERBUFFALO for every player
>   486-496 create_object BOAR for every player
>   498-524 create_object DEER for every player
>   526-536 create_object DLC_TIGER for every player
>   542-566 create_object RELIC
>   569-599 create_object ONGRID_PLACEHOLDER
>   602-637 create_object ONGRID_PLACEHOLDER
>   640-653 create_object DLC_TIGER
>   655-665 create_object ONGRID_PLACEHOLDER
>   666-676 create_object ONGRID_PLACEHOLDER
>   677-687 create_object ONGRID_PLACEHOLDER
>   690-693 create_object MACAW
>
> Names that exist: GRASS_GREEN = 1358, BLANKOBJECT = 647, ONGRID_PLACEHOLDER = 278, UNDERBRUSH_DLC_RAINFOREST = 77, UNDERBRUSH_LEAVES = 71, PLACEHOLDER_1 = 69, PLACEHOLDER_2 = 68, RICE_FARM_66% = 67.
>
> Actor areas that are taken: 11 (FORAGE), 2001 (GOLD), 2002 (GOLD), 2003 (GOLD), 2004 (STONE), 2005 (STONE).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 537:
```rms
/* personal stragglers */
create_object PALMTREE {
  number_of_objects 2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 4
  max_distance_to_players 5
  set_circular_placement
  min_distance_group_placement 1
}
create_object PALMTREE {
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

### 286

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give this map other looks beside this one, chosen by dice.
>
> The script has 17,550 characters in 872 lines. What stands where:
> 4-13 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 14-61 <LAND_GENERATION>: 2 blocks, 0 `if`
>   16 base_terrain WATER
>   20-30 create_land
>   32-59 create_player_lands
> 62-170 <TERRAIN_GENERATION>: 12 blocks, 0 `if`
>   66-72 create_terrain MED_WATER
>   74-80 create_terrain MED_WATER
>   82-88 create_terrain DEEP_WATER
>   90-96 create_terrain DEEP_WATER
>   98-104 create_terrain MED_WATER
>   106-112 create_terrain WATER
>   114-120 create_terrain MED_WATER
>   121-129 create_terrain PINE_FOREST
>   131-138 create_terrain GRASS3
>   140-149 create_terrain BAMBOO
>   151-158 create_terrain DIRT3
>   160-167 create_terrain GRASS
> 171-815 <OBJECTS_GENERATION>: 23 blocks, 16 `if`
>   172-178 create_object TOWN_CENTER for every player
>   180-185 create_object VILLAGER for every player
>   187-193 create_object SCOUT for every player
>   194-198 dice: RELICCOOL, RELICFEW, RELICBAD
>   200-230 create_object RELIC
>   231-235 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE
>   237-280 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE: HAWK, MACAW
>   282-286 dice: CAPTAINFINDECENT, CAPTAINFINBAD, CAPTAINFINOUCH
>   288-302 create_object DORADO
>   303-317 create_object TUNA
>   318-332 create_object SNAPPER
>   333-366 dice: 2 chances
>   368-374 create_object SHORE_FISH
>   378-387 create_object SHEEP for every player
>   389-398 create_object SHEEP for every player
>   400-409 create_object SHEEP for every player
>   411-420 create_object DEER for every player
>   422-431 create_object BOAR for every player
>   433-442 create_object BOAR for every player
>   445-456 create_object GOLD for every player
>   459-470 create_object GOLD for every player
>   473-485 create_object GOLD for every player
>   488-499 create_object STONE for every player
>   502-514 create_object STONE for every player
>   517-528 create_object FORAGE for every player
>   529-540 if TINY_MAP: GOLD
>   542-553 if SMALL_MAP: GOLD
>   555-567 if MEDIUM_MAP: GOLD
>   569-581 if LARGE_MAP: GOLD
>   583-595 if HUGE_MAP: GOLD
>   597-609 if GIGANTIC_MAP: GOLD
>   611-623 if TINY_MAP: STONE
>   625-637 if SMALL_MAP: STONE
>   639-651 if MEDIUM_MAP: STONE
>   653-665 if LARGE_MAP: STONE
>   667-679 if HUGE_MAP: STONE
>   681-693 if GIGANTIC_MAP: STONE
>   695-708 if LARGE_MAP: FORAGE
>   710-723 if HUGE_MAP: FORAGE
>   725-738 if GIGANTIC_MAP: FORAGE
>   740-782 dice: 2 chances
>   784-790 create_object BAMBOO_TREE
>   792-800 create_object WOLF for every player
>   802-812 create_object WOLF
> 816-827 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
>   818-826 create_elevation 7
> 828-837 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 838-872 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
>
> Names that exist: CAPTAINFINOUCH, CAPTAINFINBAD, CAPTAINFINDECENT, AVIAN_SQUAD_THREE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_ONE, RELICBAD, RELICFEW, RELICCOOL, SY_CONTINENTAL.
>
> Lines 20 to 30:
> ```rms
> create_land
> {
>   terrain_type                     GRASS2
>
> land_percent                       10
> base_size 7
> left_border                   25
> right_border                  25
> top_border                    25
> bottom_border                 25
> }
> ```
>
> Lines 32 to 59:
> ```rms
> create_player_lands
> {
>   terrain_type                     GRASS2
>
> land_percent                       50
> base_size                           9
> start_random
> percent_chance 50
>       left_border                   8
>       right_border                  6
> percent_chance 50
>   left_border                   6
>       right_border                  8
> end_random
>
> start_random
> percent_chance 50
>       top_border                    8
>       bottom_border                 6
> percent_chance 50
>   top_border                    6
>       bottom_border                 8
> end_random
>
>   border_fuzziness                 10
>   set_zone_randomly
>   other_zone_avoidance_distance    5
> }
> ```
>
> Lines 121 to 129:
> ```rms
> create_terrain PINE_FOREST
> {
>   base_terrain                   GRASS2
>   spacing_to_other_terrain_types 5
>   land_percent                   7
>   number_of_clumps               10
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Lines 131 to 138:
> ```rms
> create_terrain GRASS3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               8
>   spacing_to_other_terrain_types 0
>   land_percent                   4
>   set_scale_by_size
> }
> ```
>
> Lines 140 to 149:
> ```rms
> create_terrain BAMBOO
> {
> base_terrain                   GRASS3
>
>   spacing_to_other_terrain_types 3
>   land_percent                   1
>   number_of_clumps               3
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> ```
>
> Lines 151 to 158:
> ```rms
> create_terrain DIRT3
> {
>   base_terrain                   GRASS2
>   number_of_clumps               24
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> ```
>
> Lines 160 to 167:
> ```rms
> create_terrain GRASS
> {
>   base_terrain                   GRASS2
>   number_of_clumps               30
>   spacing_to_other_terrain_types 0
>   land_percent                   2
>   set_scale_by_size
> }
> ```
>
> Lines 784 to 790:
> ```rms
> create_object BAMBOO_TREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> ```
>
> Lines 818 to 826:
> ```rms
> create_elevation        7
> {
>   base_terrain                GRASS2
>
>   number_of_clumps     14
>   number_of_tiles     2000
>   set_scale_by_groups
>   set_scale_by_size
> }
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together. `set_scaling_to_map_size` makes the number grow with the map.

After line 16:
```rms
start_random
percent_chance 20
  #define ASIAN_MAP
percent_chance 20
  #define ALPINE_MAP
end_random
```

Instead of lines 20 to 30:
```rms
create_land
{
if ASIAN_MAP
  terrain_type                     GRASS2
elseif ALPINE_MAP
  terrain_type                     GRASS2
else
  terrain_type                     GRASS
endif

land_percent                       10
base_size 7
left_border                   25
right_border                  25
top_border                    25
bottom_border                 25
}
```

Instead of lines 32 to 59:
```rms
create_player_lands
{
if ASIAN_MAP
  terrain_type                     GRASS2
elseif ALPINE_MAP
  terrain_type                     GRASS2
else
  terrain_type                     GRASS
endif

land_percent                       50
base_size                           9
start_random
percent_chance 50
      left_border                   8
      right_border                  6
percent_chance 50
  left_border                   6
      right_border                  8
end_random

start_random
percent_chance 50
      top_border                    8
      bottom_border                 6
percent_chance 50
  top_border                    6
      bottom_border                 8
end_random

  border_fuzziness                 10
  set_zone_randomly
  other_zone_avoidance_distance    5
}
```

Instead of lines 121 to 129:
```rms
if ASIAN_MAP
  create_terrain PINE_FOREST
{
  base_terrain                   GRASS2
  spacing_to_other_terrain_types 5
  land_percent                   7
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
elseif ALPINE_MAP
create_terrain PINE_FOREST
{
  base_terrain                   GRASS2
  spacing_to_other_terrain_types 5
  land_percent                   7
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
else
create_terrain FOREST
{
  base_terrain                   GRASS
  spacing_to_other_terrain_types 5
  land_percent                   7
  number_of_clumps               10
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

Instead of lines 131 to 138:
```rms
if ASIAN_MAP
   create_terrain GRASS3
{
  base_terrain                   GRASS2
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   4
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain GRASS3
{
  base_terrain                   GRASS2
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   6
  set_scale_by_size
}
else
create_terrain DIRT
{
  base_terrain                   GRASS
  number_of_clumps               8
  spacing_to_other_terrain_types 0
  land_percent                   9
  set_scale_by_size
}
endif
```

Instead of lines 140 to 149:
```rms
if ASIAN_MAP
create_terrain BAMBOO
{
base_terrain                   GRASS3

  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
elseif ALPINE_MAP
create_terrain FOREST
{
base_terrain                   GRASS3

  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
else
create_terrain PALM_DESERT
{
  base_terrain                   DIRT
  spacing_to_other_terrain_types 3
  land_percent                   1
  number_of_clumps               3
  set_avoid_player_start_areas
  set_scale_by_groups
}
endif
```

Instead of lines 151 to 158:
```rms
if ASIAN_MAP
   create_terrain DIRT3
{
  base_terrain                   GRASS2
  number_of_clumps               24
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain DIRT3
{
  base_terrain                   GRASS2
  number_of_clumps               24
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
else
create_terrain GRASS3
{
  base_terrain                   GRASS
  number_of_clumps               24
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
endif
```

Instead of lines 160 to 167:
```rms
if ASIAN_MAP
   create_terrain GRASS
{
  base_terrain                   GRASS2
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
elseif ALPINE_MAP
create_terrain GRASS
{
  base_terrain                   GRASS2
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
else
create_terrain DIRT3
{
  base_terrain                   GRASS
  number_of_clumps               30
  spacing_to_other_terrain_types 0
  land_percent                   2
  set_scale_by_size
}
endif
```

Instead of lines 784 to 790:
```rms
if ASIAN_MAP
create_object BAMBOO_TREE
{
  number_of_objects          30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
elseif ALPINE_MAP
create_object PINETREE
{
  number_of_objects          30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
else
create_object OAKTREE
{
  number_of_objects          30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
endif
```

Instead of lines 818 to 826:
```rms
create_elevation        7
{
if ALPINE_MAP
  base_terrain                GRASS2
elseif ASIAN_MAP
  base_terrain                GRASS2
else
  base_terrain                GRASS
endif

  number_of_clumps     14
  number_of_tiles     2000
  set_scale_by_groups
  set_scale_by_size
}
```

---

### 287

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Add loose trees. I think of this: straggler trees: 30, at least 8 tiles from the players; 1st tree: 2 for every player, at least 4 tiles from the players; 2nd tree: 3 for every player, at least 6 tiles from the players.
>
> The script has 18,131 characters in 855 lines. What stands where:
> 2-268 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 269-297 <LAND_GENERATION>: 3 blocks, 0 `if`
> 298-370 <TERRAIN_GENERATION>: 5 blocks, 0 `if`
> 371-382 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 383-390 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 391-855 <OBJECTS_GENERATION>: 21 blocks, 16 `if`
>   ... more ...
>   398 #define INGENTING #define NORMALVILLS
>   399-404 create_object VILLAGER for every player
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
>   846-852 create_object SHORE_FISH
>
> Names that exist: STRAGGLER_TREES = 349, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 855:
```rms
create_object STRAGGLER_TREES
{
  number_of_objects          30
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}

create_object 1ST_TREE
{
  number_of_objects             2
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       4
  max_distance_to_players       5
  min_distance_group_placement  2
}

create_object 2ND_TREE
{
  number_of_objects             3
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       8
  min_distance_group_placement  2
}
```

---

### 288

> **They ask:** Add woods. I think of this: jungle, 12 percent in 20 clumps.
>
> > *[Map of 14,189 characters, whole in the lesson itself.]*

**Vitruvius:** Right below the line `<TERRAIN_GENERATION>`, put this in:

```rms
create_terrain JUNGLE
{
     base_terrain GRASS2
     spacing_to_other_terrain_types 4
     land_percent 12
     number_of_clumps 20
     set_avoid_player_start_areas
     set_scale_by_groups
}

create_terrain PALM_DESERT
{
     base_terrain DIRT
     spacing_to_other_terrain_types 3
if TINY_MAP
     land_percent 2
else
     land_percent 3
endif

     number_of_clumps 12
     set_avoid_player_start_areas
     set_scale_by_groups
}
```

Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns. I have read it, not played it.

---

### 289

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: I want more trees to cut, and walls of forest. I think of this: middle forest.
>
> The script has 45,816 characters in 1,514 lines. What stands where:
> 1-325 before the first section: 0 blocks, 3 `if`
> 326-350 <PLAYER_SETUP>: 0 blocks, 2 `if`
> 351-518 <LAND_GENERATION>: 10 blocks, 0 `if`
> 519-528 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 529-532 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 533-1024 <TERRAIN_GENERATION>: 76 blocks, 2 `if`
>   534 #include_drs includes/colour.inc
>   535 color_correction COLOUR_MOOD
>   537-544 create_terrain SHALLOWS
>   546-553 create_terrain WATER_SHALLOW
>   555-563 create_terrain SHALLOWS
>   565-573 create_terrain WATER_SHALLOW
>   575-582 create_terrain PLACEHOLDER_TERRAIN_A
>   585-591 create_terrain BASE_TERRAIN
>   593-600 create_terrain PLACEHOLDER_TERRAIN_A
>   602-608 create_terrain MIDDLE_FOREST
>   610-616 create_terrain BASE_TERRAIN
>   618-625 create_terrain PLACEHOLDER_TERRAIN_A
>   627-633 create_terrain MIDDLE_FOREST
>   635-641 create_terrain BASE_TERRAIN
>   643-650 create_terrain PLACEHOLDER_TERRAIN_A
>   652-658 create_terrain MIDDLE_FOREST
>   660-666 create_terrain BASE_TERRAIN
>   668-675 create_terrain PLACEHOLDER_TERRAIN_A
>   677-683 create_terrain MIDDLE_FOREST
>   685-691 create_terrain BASE_TERRAIN
>   693-700 create_terrain PLACEHOLDER_TERRAIN_A
>   702-708 create_terrain MIDDLE_FOREST
>   710-716 create_terrain BASE_TERRAIN
>   718-725 create_terrain PLACEHOLDER_TERRAIN_A
>   727-733 create_terrain MIDDLE_FOREST
>   735-741 create_terrain BASE_TERRAIN
>   743-750 create_terrain PLACEHOLDER_TERRAIN_A
>   752-758 create_terrain MIDDLE_FOREST
>   760 create_terrain BASE_TERRAIN
>   761 create_terrain BASE_TERRAIN
>   762 create_terrain BASE_TERRAIN
>   763 create_terrain BASE_TERRAIN
>   764 create_terrain BASE_TERRAIN
>   765 create_terrain BASE_TERRAIN
>   766 create_terrain BASE_TERRAIN
>   767 create_terrain BASE_TERRAIN
>   768 create_terrain BASE_TERRAIN
>   769 create_terrain BASE_TERRAIN
>   770 create_terrain BASE_TERRAIN
>   771 create_terrain BASE_TERRAIN
>   772 create_terrain BASE_TERRAIN
>   773 create_terrain BASE_TERRAIN
>   774 create_terrain BASE_TERRAIN
>   775 create_terrain BASE_TERRAIN
>   777-785 create_terrain BASE_FOREST
>   ... more ...
> 1025-1514 <OBJECTS_GENERATION>: 12 blocks, 5 `if`
>
> Names that exist: MIDDLE_FOREST = 106, BASE_TERRAIN = 124, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_CAA_A = 7000, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, RIPARIAN_SPACING = 2, RIPARIAN_GROUPS = (1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HUNTABLE_GROUPS = 1, HUNTABLE_COUNT = 4, GAME_CHICKEN.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 1035 (HERDABLE_B), 1040 (HUNTABLE_SMALL_B), 1060 (FURBEARER_B), 8000 (PLACEHOLDER_HYBRID_TILE), 8001 (STUMP_OBJECT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 583:
```rms
  create_terrain MIDDLE_FOREST
  {
    base_terrain BASE_TERRAIN
    number_of_tiles (128 * MAPSCALE_SIDE)
    number_of_clumps (8 * MAPSCALE_SIDE)
    set_avoid_player_start_areas
  }
```

---

### 290

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make the ground more varied. I think of this: base blend c; base terrain, 100 percent in 512 clumps.
>
> The script has 44,715 characters in 1,168 lines. What stands where:
> 1-71 before the first section: 0 blocks, 2 `if`
> 72-88 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 89-262 <LAND_GENERATION>: 70 blocks, 1 `if`
> 263-302 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 303-306 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 307-544 <TERRAIN_GENERATION>: 34 blocks, 0 `if`
>   ... more ...
>   311 create_terrain MOUNTAIN_TERRAIN
>   312 create_terrain MOUNTAIN_TERRAIN
>   313 create_terrain MOUNTAIN_TERRAIN
>   314 create_terrain MOUNTAIN_TERRAIN
>   316-324 create_terrain SNOW_STRONG
>   326-333 create_terrain SNOW
>   335-342 create_terrain SNOW_LIGHT
>   344-352 create_terrain BASE_FOREST
>   354 #const PLAYER_FOREST_TILES 120
>   355 #const PLAYER_FOREST_CLUMPS 4
>   356 #const PLAYER_FOREST_AVOIDANCE 6
>   357 #const PLAYER_FOREST_AVOIDANCE_EXTERNAL 0
>   358 #const PLAYER_FOREST_MIN_HEIGHT 0
>   359 #const PLAYER_FOREST_MAX_HEIGHT 7
>   360 #const PLAYER_FOREST_SPAWN_AVOIDANCE 0
>   361 #const PLAYER_FOREST_TEAM_DEDUCTION 0.72
>   362 #const PLAYER_FOREST_POND_TILES 8
>   363 #const PLAYER_FOREST_POND_CLUMPS 1
>   365 #include_drs includes/forest.inc
>   367-374 create_terrain BASE_TERRAIN
>   376-383 create_terrain BASE_BLEND_B
>   385-392 create_terrain BASE_BLEND_C
>   394-401 create_terrain MOUNTAIN_TERRAIN
>   403-410 create_terrain BASE_BLEND_A
>   412-419 create_terrain BASE_BLEND_B
>   422-430 create_terrain MOUNTAIN_FOREST
>   432 create_terrain MOUNTAIN_TERRAIN
>   433 create_terrain MOUNTAIN_TERRAIN
>   434 create_terrain MOUNTAIN_TERRAIN
>   435 create_terrain MOUNTAIN_TERRAIN
>   436 create_terrain MOUNTAIN_TERRAIN
>   437 create_terrain MOUNTAIN_TERRAIN
>   438 create_terrain MOUNTAIN_TERRAIN
>   439 create_terrain MOUNTAIN_TERRAIN
>   441-448 create_terrain WATER_SHALLOW
>   450-459 create_terrain MOUNTAIN_TERRAIN_BLEND_C
>   461-470 create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   472-480 create_terrain MOUNTAIN_TERRAIN_BLEND_A
>   482-490 create_terrain MOUNTAIN_TERRAIN_BLEND_B
>   492-499 create_terrain BASE_BLEND_A
>   501-509 create_terrain BASE_BLEND_B
>   511-518 create_terrain BASE_BLEND_C
>   520-527 create_terrain BASE_BLEND_D
>   529-535 create_terrain WATER_AZURE
>   537-543 create_terrain SHALLOWS
> 545-1168 <OBJECTS_GENERATION>: 21 blocks, 7 `if`
>
> Names that exist: MOUNTAIN_TERRAIN = 76, BASE_BLEND_C = 3, BASE_TERRAIN = 41, FLAG_SET, FLAG_CHANCE, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_BALANCED, STRAGGLER_CAA_B = 7001, STRAGGLER_CAA_A = 7000, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, LUREABLE_COUNT = 1, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8.
>
> Actor areas that are taken: 7000 (PLACEHOLDER_GENERIC), 7001 (PLACEHOLDER_GENERIC), 7002 (PLACEHOLDER_GENERIC), 7003 (PLACEHOLDER_GENERIC), 1010 (GOLD), 11010 (PLACEHOLDER_GENERIC), 1020 (STONE), 11020 (PLACEHOLDER_GENERIC), 8000 (PLANT_DEAD), 5001 (SKELETON), 8001 (SKELETON), 8002 (FLAG_P), 8003 (BOULDER_B), 8004 (BOULDER_A), 8005 (BOULDER_A), 8006 (CACTUS).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`.

After line 420:
```rms
  create_terrain BASE_BLEND_C
  {
    base_terrain MOUNTAIN_TERRAIN
    number_of_tiles (60 * MAPSCALE_SIDE)
    number_of_clumps (16 * MAPSCALE_SIDE)
    height_limits 0 1
    terrain_mask 1
  }

  create_terrain BASE_TERRAIN
  {
    base_terrain MOUNTAIN_TERRAIN
    land_percent 100
    number_of_clumps 512
    height_limits 0 1
    terrain_mask 1
  }
```

---

### 291

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: There is too little forest. Add more. I think of this: pine forest, 6 percent in 12 clumps.
>
> The script has 16,731 characters in 829 lines. What stands where:
> 2-7 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 8-25 <LAND_GENERATION>: 1 blocks, 0 `if`
> 26-78 <TERRAIN_GENERATION>: 6 blocks, 0 `if`
>   29-35 create_terrain SHALLOW
>   37-43 create_terrain BEACH
>   45-51 create_terrain BEACH
>   53-59 create_terrain DESERT
>   61-67 create_terrain PALM_DESERT
>   69-75 create_terrain WATER
>   75 #define STANDARD_RESOURCES #define TEAM_RANDOM
> 79-829 <OBJECTS_GENERATION>: 26 blocks, 28 `if`
>
> Names that exist: PINE__, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD, STONEENOUGH, STONEALOT, STONELIKECRAP.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Terrains are laid in the order of the script, each on the ground that it names in `base_terrain`. `set_avoid_player_start_areas` keeps it away from the towns.

After line 27:
```rms
  create_terrain PINE_FOREST
  {
    land_percent 6
    number_of_clumps 12
    clumping_factor 25
    spacing_to_other_terrain_types 5
    set_avoid_player_start_areas
    set_scale_by_groups
  }
```

---

### 292

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Reward good scouting with animals out on the map. I think of this: sheep: 6 groups of 3; turkey: 6 groups of 3; cow: 5 groups of 3; goat: 6 groups of 3.
>
> The script has 25,865 characters in 1,369 lines. What stands where:
> 1-56 before the first section: 0 blocks, 4 `if`
> 57-65 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 66-414 <LAND_GENERATION>: 12 blocks, 0 `if`
> 415-480 <ELEVATION_GENERATION>: 0 blocks, 6 `if`
> 481-513 <CLIFF_GENERATION>: 0 blocks, 1 `if`
> 514-691 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 692-709 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 710-1369 <OBJECTS_GENERATION>: 65 blocks, 2 `if`
>   ... more ...
>   795-802 create_object M_LUMBERJACK for every player
>   804-811 create_object F_LUMBERJACK for every player
>   813-821 create_object JUNK_SHIP for every player
>   825-835 create_object GOLD
>   837-847 create_object STONE
>   849-863 create_object WOLF
>   865-875 create_object ROCK
>   877-883 create_object SKELETON
>   887-895 create_object MOUNTAIN_1
>   897-905 create_object MOUNTAIN_2
>   909-916 create_object OAK_FOREST_TREE
>   918-925 create_object PINE_FOREST_TREE
>   927-934 create_object DESERT_TREE_A
>   936-943 create_object DESERT_TREE_B
>   945-952 create_object SNOW_PINE_TREE
>   954-961 create_object SNOW_TREE_A
>   965-984 create_object RELIC
>   986-994 create_object FORAGE
>   995-1003 create_object FORAGE
>   1004-1012 create_object ORANGE_BUSH
>   1014-1020 create_object GOLD
>   1022-1028 create_object STONE
>   1031-1037 create_object SEA_ROCKS_1
>   1039-1045 create_object SEA_ROCKS_2
>   1047-1055 create_object SHIPWRECK
>   1057-1065 create_object SHIPWRECK2
>   1067-1073 create_object FLOWERS_2
>   1075-1081 create_object FLOWERS_4
>   1083-1089 create_object FLOWERS_3
>   1091-1097 create_object FLOWERS_1
>   1099-1105 create_object FLOWER_BED
>   1107-1113 create_object GRASS_PATCH
>   1117-1123 create_object MARLIN1
>   1125-1131 create_object MARLIN2
>   1133-1138 create_object DORADO
>   1140-1145 create_object SALMON
>   1147-1152 create_object SNAPPER
>   1154-1159 create_object TUNA
>   1161-1167 create_object SHORE_FISH
>   1169-1175 create_object FISH
>   1179-1183 create_object MACAW
>   1185-1189 create_object HAWK
>   1191-1199 create_object BOAR
>   1201-1208 create_object JAVELINA
>   1209-1216 create_object BOAR
>   ... more ...
>
> Names that exist: GOAT = 594, COW = 594, GRASS_PATCH = 709, WILD_CAMEL = 835, ZEBRA = 65, ORANGE_BUSH = 59, DESERT_TREE_B = 351, DESERT_TREE_A = 351, IBEX = 65, SNOW_TREE_A = 413, SNOW_LEAVES = 34, JUNK_SHIP = 15, OUTLAW = 158, PERCH = 53, M_LUMBERJACK = 123, F_LUMBERJACK = 218.
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 1029:
```rms
create_object SHEEP
{
  number_of_objects 3
  number_of_groups 6
  group_variance 1
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on GRASS
  temp_min_distance_group_placement 15
  set_loose_grouping
}

create_object TURKEY
{
  number_of_objects 3
  number_of_groups 6
  group_variance 1
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on GRASS
  temp_min_distance_group_placement 15
  set_loose_grouping
}
create_object COW
{
  number_of_objects 3
  number_of_groups 5
  group_variance 1
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on DIRT_SNOW
  temp_min_distance_group_placement 15
  set_loose_grouping
}
create_object GOAT
{
  number_of_objects 3
  number_of_groups 6
  group_variance 1
  set_scaling_to_map_size
  set_gaia_object_only
  terrain_to_place_on DIRT2
  temp_min_distance_group_placement 15
  set_loose_grouping
}
```

---

### 293

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Give this map other looks beside this one, chosen by dice.
>
> The script has 15,914 characters in 782 lines. What stands where:
> 2-8 <PLAYER_SETUP>: 0 blocks, 0 `if`
>   3 random_placement #define GIGA_PACK14 #define POND_ARENA
>   5 #const GROUND 0
>   6 #const WOODS 10
>   7 #const PATCH 6
> 9-31 <LAND_GENERATION>: 2 blocks, 0 `if`
> 32-33 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 34-90 <TERRAIN_GENERATION>: 5 blocks, 1 `if`
> 91-782 <OBJECTS_GENERATION>: 23 blocks, 29 `if`
>   91 #define TCMODE
>   92-98 create_object TOWN_CENTER for every player
>   98 #define INGENTING #define NORMALVILLS
>   99-104 create_object VILLAGER for every player
>   105-124 if MEMORIES / CAMEL_ANIMAL: LEGIONARY, CAMEL_
>   125 #define NIC
>   126-130 dice: JUSTONE, JUSTTWO, JUSTTHREE
>   131 #define HOVINKO
>   135-141 create_object WALL for every player
>   142-147 dice: AVIAN_SQUAD_ONE, AVIAN_SQUAD_TWO, AVIAN_SQUAD_THREE, AVIAN_SQUAD_FOUR
>   149 #const STORMY_DOG 862
>   150-174 if AVIAN_SQUAD_ONE / AVIAN_SQUAD_TWO / AVIAN_SQUAD_THREE / AVIAN_SQUAD_FOUR: HAWK, MACAW, STORMY_DOG
>   176-182 create_object DORADO
>   183-189 create_object TUNA
>   190-196 create_object SNAPPER
>   197-214 dice: 2 chances
>   216-222 create_object SHORE_FISH
>   223-228 create_object RELIC
>   229-232 dice: AMERICANSTYLE, EUROPEANSTYLE
>   234-242 dice: FOODHUGE, FOODBIG, FOODCOOL, FOODNORMAL, FOODBAD, FOODTERRIBLE and 1 more
>   244-246 if SPLITNOMAD / STANDARD_RESOURCES
>   248-263 if DEATH_MATCH / else
>   265-267 if SPLITNOMAD / STANDARD_RESOURCES
>   269-292 if DEATH_MATCH / else
>   294-296 if SPLITNOMAD / STANDARD_RESOURCES
>   298-312 if DEATH_MATCH / else
>   314-316 if SPLITNOMAD / STANDARD_RESOURCES
>   318-332 if DEATH_MATCH / else
>   334-336 if SPLITNOMAD / STANDARD_RESOURCES
>   338-350 if DEATH_MATCH / else
>   352-354 if SPLITNOMAD / STANDARD_RESOURCES
>   356-361 create_object SCOUT for every player
>   363-372 create_object SHEEP for every player
>   374-383 create_object SHEEP for every player
>   385-394 create_object SHEEP for every player
>   396-405 create_object DEER for every player
>   407-416 create_object BOAR for every player
>   418-427 create_object BOAR for every player
>   430-441 create_object GOLD for every player
>   444-455 create_object GOLD for every player
>   458-470 create_object GOLD for every player
>   473-484 create_object STONE for every player
>   487-499 create_object STONE for every player
>   502-512 create_object FORAGE for every player
>   513-524 if TINY_MAP: GOLD
>   ... more ...
>
> Names that exist: FOREST__, PATCH = 6, WOODS = 10, GROUND = 0, APPLESTERRIBLE, APPLESBAD, APPLESNORMAL, APPLESCOOL, APPLESBIG, APPLESHUGE, APPLESROTTEN, RANOUTOFSTONEDAMMIT, STONEALMOSTGONE, STONETOOLITTLE, STONENOTSOGOOD, STONEGOOD.
>
> Lines 5 to 7:
> ```rms
> #const GROUND 0
>   #const WOODS 10
>   #const PATCH 6
> ```
>
> Lines 735 to 735:
> ```rms
> #define FOREST__
> ```
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** The dice are thrown once, at the top. Every place below asks for the same name, so the ground and the woods always belong together.

After line 3:
```rms
start_random
percent_chance 50
    #define OAK
percent_chance 50
    #define PINE
end_random
```

Instead of lines 5 to 7:
```rms
if OAK
  #const GROUND 0
  #const WOODS 10
  #const PATCH 6
elseif PINE
  #const GROUND 9
  #const WOODS 19
  #const PATCH 3
endif
```

Instead of lines 735 to 735:
```rms
if OAK
#define FOREST__
elseif PINE
#define PINE__
endif
```

---

### 294

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: The open ground is too bare. Scatter single trees. I think of this: hill tree, as many as find room; hill tree, as many as find room; hill tree, as many as find room.
>
> The script has 34,925 characters in 753 lines. What stands where:
> 1-76 before the first section: 0 blocks, 2 `if`
> 77-93 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 94-228 <LAND_GENERATION>: 57 blocks, 2 `if`
> 229-238 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 239-242 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 243-444 <TERRAIN_GENERATION>: 20 blocks, 0 `if`
> 445-461 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 462-753 <OBJECTS_GENERATION>: 9 blocks, 6 `if`
>   463 if TERRAIN_DEBUGGING
>   464 else
>     465 #define PRELIMINARIES
>     466 if PRELIMINARIES
>       467 #const RESOURCE_SPACING_DEFAULT 10
>       468 #const RESOURCE_SPACING_FAR 18
>       469 #const RESOURCE_RESTRICTION 2
>       471 #include_drs includes/object_setup.inc
>       472 #include_drs includes/market_objects.inc
>       474-480 create_object HILL_TREE
>       482-488 create_object HILL_TREE
>       490-496 create_object HILL_TREE
>       498-504 create_object HILL_TREE
>       506-512 create_object HILL_TREE
>       514-520 create_object HILL_TREE
>       523-531 create_object ROCK_A
>       533-541 create_object PLACEHOLDER_GENERIC
>     542 endif of PRELIMINARIES
>     544 #include_drs includes/town_centres.inc
>     545 #include_drs includes/villagers.inc
>     546 #include_drs includes/scouts.inc
>     547 #include_drs includes/walls.inc
>     549 #include_drs includes/defend_wonder.inc
>     550 #include_drs includes/regicide.inc
>     551 #include_drs includes/capture_relic.inc
>     553 if NOMAD_START
>     554 else
>       555 #include_drs includes/stragglers.inc
>       557 #const FORAGE_BUSH_PRIMARY_CAA_A 7000
>       558 #const FORAGE_BUSH_PRIMARY_CAA_A 7000
>       559 #define FORAGE_BUSH_PRIMARY
>       561 #const GOLD_PRIMARY_DISTANCE 12
>       562 #const GOLD_PRIMARY_CAA_A 7000
>       563 #const GOLD_PRIMARY_CAA_B 7001
>       564 #define GOLD_PRIMARY
>       566 #const GOLD_SECONDARY_DISTANCE 14
>       567 #const GOLD_SECONDARY_CAA_A 7000
>       568 #const GOLD_SECONDARY_CAA_B 7001
>       569 #define GOLD_SECONDARY
>       571 #const GOLD_TERTIARY_DISTANCE 18
>       572 #const GOLD_TERTIARY_CAA_A 7000
>       573 #const GOLD_TERTIARY_CAA_B 7001
>       574 #define GOLD_TERTIARY
>       576 #const STONE_PRIMARY_DISTANCE 14
>       577 #const STONE_PRIMARY_CAA_A 7000
>   ... more ...
>
> Names that exist: HILL_TREE = 350, HILL_TERRAIN = 76, AESTHETICS, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, RELIC_TYPE_UNRESTRICTED, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 0, HUNTABLE_SMALL_PLACEMENT_ID = 10205, HUNTABLE_SMALL_TIGHT_GROUPING, HUNTABLE_SMALL_GROUPS = 1, HUNTABLE_SMALL_COUNT = 8, HERDABLE_STARTING_COUNT_FOUR, STONE_SECONDARY, STONE_SECONDARY_CAA_B = 7001, STONE_SECONDARY_CAA_A = 7000.
>
> Actor areas that are taken: 7000 (ROCK_A), 7001 (PLACEHOLDER_GENERIC), 1500 (RELIC).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `temp_min_distance_group_placement` keeps the groups of one block apart.

After line 521:
```rms
      create_object HILL_TREE
      {
        number_of_objects 1024
        temp_min_distance_group_placement 11
        place_on_forest_zone
        terrain_to_place_on HILL_TERRAIN
      }

      create_object HILL_TREE
      {
        number_of_objects 1024
        temp_min_distance_group_placement 10
        place_on_forest_zone
        terrain_to_place_on HILL_TERRAIN
      }

      create_object HILL_TREE
      {
        number_of_objects 1024
        temp_min_distance_group_placement 9
        place_on_forest_zone
        terrain_to_place_on HILL_TERRAIN
      }
```

---

### 295

> **They ask:** Give the map cliffs.
>
> > *[Map of 5,185 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_elevation 5`, put this in:

```rms
<CLIFF_GENERATION>
min_number_of_cliffs 3
max_number_of_cliffs 9
min_length_of_cliff 3
max_length_of_cliff 7
```

It is a section of its own, and it stands where the game expects it.

> **They ask:** Now this: The early food is thin. Add game near every town. I think of this: deer: 4 for every player, at least 18 tiles from the players; boar: 1 for every player, at least 16 tiles from the players; boar: 1 for every player, at least 16 tiles from the players.

**Vitruvius:** After the `endif` of `if REGICIDE`, put this in:

```rms
create_object DEER
{
number_of_objects 4
group_placement_radius 3
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 18
max_distance_to_players 22
}

create_object BOAR
{
number_of_objects 1
set_loose_grouping
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 21
min_distance_group_placement 3
}

create_object BOAR
{
number_of_objects 1
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 16
max_distance_to_players 22
min_distance_group_placement 3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Thank you. Next: Add loose trees.

**Vitruvius:** Right below the line `<OBJECTS_GENERATION>`, put this in:

```rms
if FROZEN_MAP

create_object SNOWPINETREE
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 4
max_distance_to_players 5
min_distance_group_placement 2
}

create_object SNOWPINETREE
{
number_of_objects 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 8
min_distance_group_placement 2
}

create_object SNOWPINETREE
{
number_of_objects 30
set_gaia_object_only
set_scaling_to_map_size
min_distance_to_players 20
}

else

create_object PINETREE
{
number_of_objects 2
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 4
max_distance_to_players 5
min_distance_group_placement 2
}

create_object PINETREE
{
number_of_objects 3
set_gaia_object_only
set_place_for_every_player
min_distance_to_players 6
max_distance_to_players 8
min_distance_group_placement 2
}

create_object PINETREE
{
number_of_objects 25
set_gaia_object_only
set_scaling_to_map_size
min_distance_to_players 20
}

endif
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now this: The herds are missing. Add them for every player.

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
max_distance_to_players 27
min_distance_group_placement 3
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

> **They ask:** Now the whole file, with everything in it.

**Vitruvius:** Here it is, with the cliffs, game near every town, loose trees and the herds of the players in their places:

> *[Map of 7,234 characters, whole in the lesson itself.]*

I have read it, not played it. Make it a few times and look at it before you show it to friends.

---

### 296

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Make sure that the players can reach each other.
>
> The script has 21,638 characters in 792 lines. What stands where:
> 1-12 before the first section: 0 blocks, 0 `if`
> 13-21 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 22-108 <LAND_GENERATION>: 6 blocks, 0 `if`
> 109-128 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 129-222 <TERRAIN_GENERATION>: 40 blocks, 1 `if`
> 223-792 <OBJECTS_GENERATION>: 37 blocks, 4 `if`
>
> Names that exist: DEATH_MATCH, BLANKOBJECT = 647, ONGRID_PLACEHOLDER_2 = 1613, FALCON = 1056, DRY_BUSH = 1365, REED_TREE = 1350, SAND = 79, PLACEHOLDER_1 = 16.
>
> Actor areas that are taken: 6009 (BLANKOBJECT), 6011 (BLANKOBJECT), 6013 (BLANKOBJECT), 6015 (BLANKOBJECT), 6017 (BLANKOBJECT), 6020 (BLANKOBJECT), 6023 (BLANKOBJECT), 14 (DLC_ORANGEBUSH), 12 (GOLD), 1212 (BLANKOBJECT), 61 (GOLD), 62 (GOLD), 63 (STONE), 65 (STONE), 6 (DLC_GOAT).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 220:
```rms
<CONNECTION_GENERATION>

if FIXED_POSITIONS
create_connect_teams_lands {
replace_terrain DESERT DLC_DRYROAD

terrain_cost PALM_DESERT 0
terrain_cost DLC_SAVANNAH 0
terrain_cost DLC_DRYGRASS 0
terrain_cost DLC_RAINFOREST 0
terrain_cost DIRT 999
terrain_cost DESERT 99

terrain_size DLC_DRYROAD 0 0
terrain_size DLC_DRYROAD 0 1
}
endif
```

---

### 297

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Connect the players.
>
> The script has 41,409 characters in 1,483 lines. What stands where:
> 1-78 before the first section: 0 blocks, 2 `if`
> 79-95 <PLAYER_SETUP>: 0 blocks, 1 `if`
> 96-296 <LAND_GENERATION>: 7 blocks, 0 `if`
> 297-306 <ELEVATION_GENERATION>: 1 blocks, 0 `if`
> 307-310 <CLIFF_GENERATION>: 0 blocks, 0 `if`
> 311-538 <TERRAIN_GENERATION>: 25 blocks, 0 `if`
> 539-1483 <OBJECTS_GENERATION>: 36 blocks, 5 `if`
>
> Names that exist: HILL_TERRAIN = 76, SPAWN_TERRAIN = 0, AESTHETICS, LUMBER_CAMP_DISTANCE = 30, LUMBER_CAMP_ACTOR_AREA = 4, LUMBER_CAMP_SPACING = 4, LUMBERJACK_COUNT = 4, EMPIRE_WARS_FORAGERS, EXTRA_STUFF, SALTWATER_COUNT = 0, FRESHWATER_COUNT = 1024, PREDATOR_DISTANCE = 46, HERDABLE_STARTING_COUNT_FOUR, STONE_PRIMARY, STONE_PRIMARY_CAA_A = 7000, GOLD_PRIMARY.
>
> Actor areas that are taken: 1045 (HUNTABLE_B), 1210 (OYSTERS), 1211 (OYSTERS), 1500 (RELIC), 5030 (LUMBER_CAMP), 5031 (VILLAGER), 15030 (PLACEHOLDER_GENERIC), 5032 (LUMBER_CAMP), 5033 (VILLAGER), 15032 (PLACEHOLDER_GENERIC), 5034 (LUMBER_CAMP), 5035 (VILLAGER), 15034 (PLACEHOLDER_GENERIC), 8000 (SEA_ROCKS_A), 8001 (BARRELS), 8002 (PLANT_SHRUB).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** It is a section of its own, and it stands where the game expects it.

After line 537:
```rms
<CONNECTION_GENERATION>
  if 2_PLAYER_GAME
    create_connect_all_players_land
    {
      replace_terrain SPAWN_TERRAIN HILL_TERRAIN
      replace_terrain HILL_TERRAIN HILL_TERRAIN
      terrain_cost SPAWN_TERRAIN 15
      terrain_cost HILL_TERRAIN 1
      terrain_size SPAWN_TERRAIN 2 0
    }
  endif
```

---

### 298

> **They ask:** A finished random map for Age of Empires II: Definitive Edition shall grow; a program puts the new piece in. The wish: Every builder needs a little wood at hand. Add single trees. I think of this: oaktree for every player, at least 3 tiles from the players.
>
> The script has 16,458 characters in 682 lines. What stands where:
> 4-71 <PLAYER_SETUP>: 0 blocks, 0 `if`
> 72-244 <LAND_GENERATION>: 1 blocks, 8 `if`
> 245-247 <ELEVATION_GENERATION>: 0 blocks, 0 `if`
> 248-375 <TERRAIN_GENERATION>: 18 blocks, 0 `if`
> 376-385 <CONNECTION_GENERATION>: 1 blocks, 0 `if`
> 386-682 <OBJECTS_GENERATION>: 28 blocks, 1 `if`
>   390-395 create_object ONGRID_PLACEHOLDER
>   396-401 create_object ONGRID_PLACEHOLDER
>   402-407 create_object ONGRID_PLACEHOLDER
>   409-414 create_object ONGRID_PLACEHOLDER
>   415-420 create_object ONGRID_PLACEHOLDER
>   422-430 create_object DOCK
>   432-444 create_object SEA_TOWER
>   446-454 create_object SEA_WALL
>   456-463 create_object CITY_WALL
>   465-472 create_object SEA_WALL
>   474-480 create_object FORTRESS_CASTLE
>   481-487 create_object HOUSE_I
>   488-494 create_object DLC_FENCE
>   498-501 create_object TOWN_CENTER for every player
>   503-509 create_object VILLAGER for every player
>   511-517 create_object SCOUT for every player
>   519-541 if REGICIDE: KING, VILLAGER, CASTLE
>   544-556 create_object RELIC for every player
>   558-569 create_object DLC_ORANGEBUSH for every player
>   571-585 create_object GOLD for every player
>   587-601 create_object STONE for every player
>   603-612 create_object DLC_PIG for every player
>   614-627 create_object DLC_GOOSE for every player
>   629-639 create_object JAVELINA for every player
>   641-648 create_object PALMTREE for every player
>   649-656 create_object PALMTREE for every player
>   658-667 create_object MARLIN1
>   669-676 create_object DORADO
>   679-682 create_object MACAW
>
> Names that exist: ISLAND4, ISLAND3, ISLAND2, ISLAND1, 4ISLANDS, 2OR4ISLANDS, OFFSET90, OFFSET80, OFFSET70, OFFSET60, OFFSET50, OFFSET40, OFFSET30, OFFSET20, OFFSET10, OFFSET00.
>
> Actor areas that are taken: 4 (ONGRID_PLACEHOLDER), 5 (ONGRID_PLACEHOLDER), 6 (ONGRID_PLACEHOLDER), 12 (ONGRID_PLACEHOLDER), 11 (ONGRID_PLACEHOLDER), 3 (SEA_TOWER).
>
> Write only what is new, each piece under its place: `After line N:` or `Instead of lines A to B:`. Close every block that you open.

**Vitruvius:** Objects are placed in the order of the script, so what stands above has already taken its ground. `set_place_for_every_player` gives the same to each player.

After line 542:
```rms
create_object OAKTREE {
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 3
  max_distance_to_players 3
  min_distance_group_placement 1
  resource_delta 29500
  second_object HAY_STACK
  find_closest
}
```

---

### 299

> **They ask:** I want hunting out in the field, for whoever gets there first.
>
> > *[Map of 13,615 characters, whole in the lesson itself.]*

**Vitruvius:** After the block `create_object FORAGE`, put this in:

```rms
create_object BOAR
{
start_random
percent_chance 40
number_of_objects          1
     number_of_groups     2
percent_chance 40
number_of_objects          1
     number_of_groups     1
percent_chance 15
number_of_objects          0
     number_of_groups     0
percent_chance 5
number_of_objects          1
     number_of_groups     3
end_random

     set_gaia_object_only
set_scaling_to_map_size
     min_distance_to_players    24
terrain_to_place_on SHALLOW
}
```

Objects are placed in the order of the script, so what stands above has already taken its ground. `set_scaling_to_map_size` makes the number grow with the map. I have read it, not played it.

---

[Next page](grow_v1_15.md)
