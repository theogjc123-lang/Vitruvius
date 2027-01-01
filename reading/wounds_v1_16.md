# Bug and cure: real maps, broken and mended, page 16 of 34

### 443

> **They ask:** My random part has swallowed what comes after it.
>
> ```rms
> <PLAYER_SETUP>
> start_random
> percent_chance 50 #define LEANLEFT
> percent_chance 50 #define LEANRIGHT
>
> start_random
> percent_chance 50 #define ITSRAINING
> percent_chance 50 #define OHWAITITISNT
> end_random
>
> <LAND_GENERATION>
>
>   base_terrain GRASS
>
> create_player_lands
> {
>  terrain_type GRASS
> land_percent 100
> base_size 12
> border_fuzziness 15
> }
>
> create_land
> {
> if ITSRAINING
>  terrain_type WATER
> else
>  terrain_type FOREST
> endif
>
> land_percent 100
> if LEANLEFT
> left_border 30
> right_border 64
> top_border 10
> bottom_border 10
> elseif LEANRIGHT
> left_border 10
> right_border 10
> top_border 30
> bottom_border 64
> endif
>
> border_fuzziness 15
> }
>
> create_land
> {
> if ITSRAINING
>  terrain_type WATER
> else
>  terrain_type FOREST
> endif
>
> land_percent 100
> if LEANLEFT
> left_border 64
> right_border 30
> top_border 10
> bottom_border 10
> elseif LEANRIGHT
> left_border 10
> right_border 10
> top_border 64
> bottom_border 30
> endif
>
> border_fuzziness 15
> }
> ```

**Vitruvius:** The `end_random` that belongs to `start_random` is gone. Each `start_random` needs one after its last chance.

Put this in its place:

```rms
start_random
percent_chance 50 #define LEANLEFT
percent_chance 50 #define LEANRIGHT
end_random
```

Everything else may stay as it is. Generate the map and see.

---

### 444

> **They ask:** Please check this before I share the map.
>
> ```rms
> <PLAYER_SETUP>
>   random_placement
>   ai_info_map_type ARABIA 0 0
>
>   if CONFINED_SETUP
>     #const CONFINED_INCREASE 1.2
>   else
>     #const CONFINED_INCREASE 1
>   endif
>
> <LAND_GENERATION>
>   base_terrain BASE_TERRAIN
>
>   if MAPSIZE_ABOVE_NORMAL
>     #const GRAVEYARD_CONSTRAINT 28
>   elseif MAPSIZE_ABOVE_MEDIUM
>     #const GRAVEYARD_CONSTRAINT 25
>   else
>     #const GRAVEYARD_CONSTRAINT 15
>   endif
>
>   #const GRAVEYARD_AVOIDANCE 7
>   #const GRAVEYARD_FUZZINESS 1
>   #const GRAVEYARD_SPACING 32
>
>   create_land
>   {
>     terrain_type GRAVEYARD_TERRAIN
>     number_of_tiles (MAPSCALE_AREA * 254)
>     base_size 4
>     clumping_factor 15
>     top_border GRAVEYARD_CONSTRAINT
>     left_border GRAVEYARD_CONSTRAINT
>     right_border GRAVEYARD_CONSTRAINT
>     bottom_border GRAVEYARD_CONSTRAINT
>     generate_mode 1
>     border_fuzziness GRAVEYARD_FUZZINESS
>     min_placement_distance GRAVEYARD_SPACING
>     other_zone_avoidance_distance GRAVEYARD_AVOIDANCE
>     zone 50
>     land_position 50 50
>     land_id 500
>   }
>
>   create_land
>   {
>     terrain_type GRAVEYARD_TERRAIN
>     number_of_tiles (MAPSCALE_AREA * 254)
>     base_size 4
>     clumping_factor 15
>     top_border GRAVEYARD_CONSTRAINT
>     left_border GRAVEYARD_CONSTRAINT
>     right_border GRAVEYARD_CONSTRAINT
>     bottom_border GRAVEYARD_CONSTRAINT
>     generate_mode 1
>     border_fuzziness GRAVEYARD_FUZZINESS
>     min_placement_distance GRAVEYARD_SPACING
>     other_zone_avoidance_distance GRAVEYARD_AVOIDANCE
>     zone 51
>     land_id 500
>   }
> ```

**Vitruvius:** This piece is sound: every one of the 2 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. I take for granted that `BASE_TERRAIN`, `GRAVEYARD_TERRAIN` are defined in a part you did not send. Whether it plays well is another question, and that one the game must answer.

---

### 445

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> if ALPINE_MAP
>  create_object STONE
> {
>   terrain_to_place_on        DIRT_SNOW
>   number_of_objects          4
>   number_of_groups            10
>   group_variance             1
>   group_placement_radius     0
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  0
>   set_scaling_to_map_size
> }
>
> create_object GOLD
> {
>   terrain_to_place_on        DIRT_SNOW
>   number_of_objects          4
>   number_of_groups           10
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  0
>   set_scaling_to_map_size
> }
> elseif ASIAN_MAP
>  create_object STONE
> {
>   terrain_to_place_on        DESERT
>   number_of_objects          4
>   number_of_groups            10
>   group_variance             1
>   group_placement_radius     0
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  0
>   set_scaling_to_map_size
> }
>
> create_object GOLD
> {
>   terrain_to_place_on        DESERT
>   number_of_objects          rnd(3, 6)
>   number_of_groups           10
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  0
>   set_scaling_to_map_size
> }
> else
>  create_object STONE
> {
>   terrain_to_place_on        DESERT
>   number_of_objects          4
>   number_of_groups            10
>   group_variance             1
>   group_placement_radius     0
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  0
>   set_scaling_to_map_size
> }
>
> create_object GOLD
> {
>   terrain_to_place_on        DESERT
>   number_of_objects          4
>   number_of_groups           10
>   group_variance             1
>   group_placement_radius     2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_group_placement  0
>   set_scaling_to_map_size
> }
> endif
>
> <CONNECTION_GENERATION>
> create_connect_all_players_land
> {
> replace_terrain WATER BEACH
> terrain_size BEACH 6 1
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(3, 6)` falls in two. Write it in one piece: `rnd(3,6)`.

So it should stand:

```rms
create_object GOLD
{
  terrain_to_place_on        DESERT
  number_of_objects rnd(3,6)
  number_of_groups           10
  group_variance             1
  group_placement_radius     2
  set_tight_grouping
  set_gaia_object_only
  min_distance_group_placement  0
  set_scaling_to_map_size
}
```

I found nothing else wrong in what you sent.

---

### 446

> **They ask:** Is my random number written correctly?
>
> ```rms
> <OBJECTS_GENERATION>
> if GRASS_TILE
>    create_object OAKTREE
> elseif TROPICAL_TILE
>    create_object JUNGLE_TREE
> elseif SNOW_TILE
>    create_object SNOW_PINE_TREE
> elseif DESERT_TILE
>    create_object PALMTREE
> endif
> {
>    if EXTRA_LOW_PLAYER_TREES
>      number_of_objects             rnd(1, 3)
>   elseif LOW_PLAYER_TREES
>      number_of_objects             2
>   elseif STANDARD_PLAYER_TREES
>      number_of_objects             3
>   elseif HIGH_PLAYER_TREES
>      number_of_objects             3
>   elseif EXTRA_HIGH_PLAYER_TREES
>      number_of_objects             4
>   endif
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players       6
>   max_distance_to_players       8
>   min_distance_group_placement  2
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 3)` falls in two. Write it in one piece: `rnd(1,3)`.

Mended:

```rms
create_object PALMTREE
endif
{
   if EXTRA_LOW_PLAYER_TREES
     number_of_objects rnd(1,3)
  elseif LOW_PLAYER_TREES
     number_of_objects             2
  elseif STANDARD_PLAYER_TREES
     number_of_objects             3
  elseif HIGH_PLAYER_TREES
     number_of_objects             3
  elseif EXTRA_HIGH_PLAYER_TREES
     number_of_objects             4
  endif
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players       6
  max_distance_to_players       8
  min_distance_group_placement  2
}
```

The rest of the piece is sound. The game has the last word.

---

### 447

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> start_random
> percent_chance 42
> create_object YURT
> percent_chance 12
> create_object YURT2
> percent_chance 12
> create_object YURT3
> percent_chance 12
> create_object YURT4
> percent_chance 13
> create_object YURT5
> percent_chance 13
> create_object YURT6
> percent_chance 13
> create_object YURT7
> percent_chance 13
> create_object YURT8
> end_random
> {
>   number_of_objects 1
>   set_loose_grouping
>   set_place_for_every_player
>   min_distance_to_players 4
>   max_distance_to_players 9
> }
>
> create_object SHEEP
> {
>    number_of_objects 4
>    number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 11
>    max_distance_to_players 8
> }
>
> create_object SHEEP
> {
>    number_of_objects 2
> number_of_groups 2
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 14
>    max_distance_to_players 20
>
> create_object BOAR
> {
>      number_of_objects          1
>      number_of_groups     1
>      set_loose_grouping
>      set_place_for_every_player
>      min_distance_to_players    14
>      max_distance_to_players    20
> }
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** The chances add up to 130. Only the first 99 count, so what stands last is drawn less often than you wrote, or never. Together they should make 100, so I lowered the first of them.

```rms
start_random
percent_chance 12
create_object YURT
percent_chance 12
create_object YURT2
percent_chance 12
create_object YURT3
percent_chance 12
create_object YURT4
percent_chance 13
create_object YURT5
percent_chance 13
create_object YURT6
percent_chance 13
create_object YURT7
percent_chance 13
create_object YURT8
end_random
```

**2.** `SHEEP` must lie at least 11 tiles from the players and at most 8. No tile does both, so none is placed. The two numbers have changed places.

```rms
create_object SHEEP
{
   number_of_objects 4
   number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 8
   max_distance_to_players 11
}
```

**3.** A `}` has been lost at the end of `create_object SHEEP`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_object SHEEP
{
   number_of_objects 2
number_of_groups 2
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players 14
   max_distance_to_players 20
}
```

**4.** For things that belong to nobody, such as BOAR, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object BOAR
{
     number_of_objects          1
     number_of_groups     1
     set_loose_grouping
     set_gaia_object_only
     set_place_for_every_player
     min_distance_to_players    14
     max_distance_to_players    20
}
```

Everything else may stay as it is. Generate the map and see.

---

### 448

> **They ask:** No error, and yet something is not as I wrote it.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_A land_percent 100 number_of_clumps 512 set_scale_by_groups }
>   create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_peercent 100 number_of_clumps 512 set_scale_by_groups }
> ```

**Vitruvius:** In `create_terrain BASE_TERRAIN` the word `land_peercent` is misspelt. It should be `land_percent`. There is no error message for this, so the line simply does nothing.

Put this in its place:

```rms
create_terrain BASE_TERRAIN { base_terrain PLACEHOLDER_TERRAIN_B land_percent 100 number_of_clumps 512 set_scale_by_groups }
```

The rest of the piece is sound. The game has the last word. I take for granted that `BASE_TERRAIN` is defined in a part you did not send.

---

### 449

> **They ask:** Short answer: which line, and what should it be?
>
> ```rms
> /* All the fish died because the oases no longer contain any water :(
> if DESERT_MAP
> create_object SHORE_FISH
> {
>   number_of_objects                    4
>   min_distance_group_placement         5
>   set_gaia_object_only
>   set_scaling_to_map_size
> }
> endif
> */
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> create_elevation        7
> {
>   if DESERT_MAP
>   base_terrain                     DIRT
> else
>   base_terrain                     GRASS3
> endif
>   number_of_clumps
>   number_of_tiles     3000
>   set_scale_by_groups
>   set_scale_by_size
> }
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 5
> max_number_of_cliffs 8
> min_length_of_cliff  3
> max_length_of_cliff  10
> ```

**Vitruvius:** Wrong:

```rms
number_of_clumps
```

Right:

```rms
number_of_clumps     20
```

`number_of_clumps` stands there without its number. It needs one. Which you had, I cannot see; I wrote 20, so change it if you meant another.

---

### 450

> **They ask:** Since my last change everyone starts with nothing.
>
> ```rms
> /* First of all I'd like to thank The_Prophet the creator of MegaRandom which got me inspired to make this map pack.
> His excellent work on MegaRandom is what gave me the idea of this project and map pack. I am grateful for everything you have done for the community, thank you.
> I would like to thank all the great map makers who contributed with their maps. Special thanks to:
> - MadCADer
> - Biz
> - nC Eru
> - The_Prophet
> - Papaya
> - MFO_Mapster
> - Gandalf
> - AoFE TEAM
> - ORCA
> - Etc
> Thank you guys this map pack would not exist if it weren't for you.
> GigaRandom is the sequel to Megarandom, this means more content and more maps in this map pack.
> I decided to include both Standard resources and Random resources in this map pack. This gives the players
> an opportunity to choose which version they want to play. And of course big thanks to Ensemble Studios for making this possible and for this great game!
>
> An update might come in the future to fix problems/add more content/making better code
>
> Enjoy!
>
> */
>
> /*
> List of Maps included in GigaRandom:
> - Standard AoC Maps
> - Ultrarandom (UR)
> - Clash of Titans (CoT)
> - Light Random (LR)
> - MFO Maps
> - ES@ Maps
> - EC Maps
> - Mad Random
> - MegaRandom (MR)
> - Biz Maps
> - nC Maps
> - Anniversary Pack (AP)
> - AoFE Maps
> - SY Maps
> - WiC Maps
> - SY / WiC map contest maps
> - BBC3
> - RF Gandalf Maps
>
> Change Log:
>
> October 1st:
> Small update. Edited resources on following maps:
> LOST_IN_BOGS
> CIVIL_WAR
> CIVIL_NOMAD
> TEAM_ACROPOLIS
> AOFE_ACROPOLIS
> NC_VEG_ZONES
>
> October 2nd:
> Fixed Fish on BEDOUINS.
>
> */
>
> /* ****************************************************** */
> <PLAYER_SETUP>
> random_placement #define GIGA_PACK11 #define MFO_DOUBLEBF
>
> /* ****************************************************** */
>
> <LAND_GENERATION>
>
> base_terrain FOREST
>
> create_player_lands
> {
>   land_id 9
>   terrain_type GRASS
>   land_percent 34
>   base_size 13
>   other_zone_avoidance_distance 0
> }
> create_player_lands
> {
>   terrain_type GRASS
>   land_percent 34
>   base_size 13
>   other_zone_avoidance_distance 0
> }
>
> /* ************************************ */
> <TERRAIN_GENERATION>
>
>  create_terrain FOREST
> {
>   base_terrain GRASS
>   spacing_to_other_terrain_types 5
>   land_percent 14
>   number_of_clumps 21
>   set_avoid_player_start_areas
> }
>
>  create_terrain GRASS
> {
>   base_terrain FOREST
>   spacing_to_other_terrain_types 0
>   land_percent 7
>   number_of_clumps 9
>   set_avoid_player_start_areas
> }
> ```

**Vitruvius:** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

Put this in its place:

```rms
create_player_lands
{
  terrain_type GRASS
  land_percent 34
  base_size 13
  other_zone_avoidance_distance 0
}
```

I found nothing else wrong in what you sent.

---

### 451

> **They ask:** More than one thing is wrong here. Mend them.
>
> ```rms
> <TERRAIN_GENERATION>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     set_avoid_player_start_areas 24
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
> }
>
>   create_terrain BEACH_TERRAIN
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 1000
>     number_of_clumps 32
>     set_scale_by_groups
>     set_avoid_player_start_areas 24
>     beach_terrain BEACH_TERRAIN
>   }
>
>   create_terrain WATER_SHALLOW
>   {
>     base_terrain PLACEHOLDER_TERRAIN_A
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
> }
> beach_terrain BEACH_TERRAIN
>
>   create_terrain PLACEHOLDER_TERRAIN_A
>   {
>     base_terrain WATER_SHALLOW
>     land_percent 100
>     number_of_clumps 512
>     set_scale_by_groups
>     spacing_to_other_terrain_types 1
>     beach_terrain BEACH_TERRAIN
>   }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** There is one `}` too many: the block of `create_terrain PLACEHOLDER_TERRAIN_A` is already closed when it comes.

```rms
create_terrain PLACEHOLDER_TERRAIN_A
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  set_avoid_player_start_areas 24
  spacing_to_other_terrain_types 1
  beach_terrain BEACH_TERRAIN
}
```

**2.** `land_percent 1000` is more than the whole map. The value goes from 0 to 100. I suppose a zero slipped in, and wrote 100; look whether that is what you wanted.

```rms
create_terrain BEACH_TERRAIN
{
  base_terrain WATER_SHALLOW
  land_percent 100
  number_of_clumps 32
  set_scale_by_groups
  set_avoid_player_start_areas 24
  beach_terrain BEACH_TERRAIN
}
```

**3.** `beach_terrain BEACH_TERRAIN` stands below the `}` of `create_terrain WATER_SHALLOW`, outside every block, and there it means nothing. It belongs inside.

```rms
create_terrain WATER_SHALLOW
{
  base_terrain PLACEHOLDER_TERRAIN_A
  land_percent 100
  number_of_clumps 512
  set_scale_by_groups
  beach_terrain BEACH_TERRAIN
}
```

I found nothing else wrong in what you sent. I take for granted that `BEACH_TERRAIN` is defined in a part you did not send.

---

### 452

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> create_object SHEEP
> {
>    number_of_objects rnd(1, 4)
> number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
> if LR_HAMBURGER
>    min_distance_to_players 4
>    max_distance_to_players 8
> elseif LR_MEATBALLS
>    min_distance_to_players 4
>    max_distance_to_players 8
> elseif LR_BORDERDISPUTE
>    min_distance_to_players 4
>    max_distance_to_players 8
> else
>    min_distance_to_players 12
>    max_distance_to_players 24
> endif
> }
>
> create_object SHEEP
> {
>    number_of_objects 2
> number_of_groups 1
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
> if LR_HAMBURGER
>    min_distance_to_players 4
>    max_distance_to_players 8
> elseif LR_MEATBALLS
>    min_distance_to_players 4
>    max_distance_to_players 8
> elseif LR_BORDERDISPUTE
>    min_distance_to_players 4
>    max_distance_to_players 8
> else
>    min_distance_to_players 12
>    max_distance_to_players 24
> endif
> }
>
> create_object DEER
> {
> if LR_MEATBALLS
> number_of_objects 8
> number_of_groups 1
> elseif LR_BORDERDISPUTE
> number_of_objects 4
> number_of_groups 1
> else
> number_of_objects 5
> number_of_groups 1
> endif
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
> if LR_HAMBURGER
>   min_distance_to_players 3
>   max_distance_to_players 10
> elseif LR_MEATBALLS
>   min_distance_to_players 6
>   max_distance_to_players 16
> elseif LR_BORDERDISPUTE
>   min_distance_to_players 3
>   max_distance_to_players 10
> else
>   min_distance_to_players 10
>   max_distance_to_players 22
> endif
> }
>
> create_object BOAR
> {
> if LR_MEATBALLS
>    number_of_objects 0
> number_of_groups 0
> elseif LR_DOUBLEMIGRATION
>    number_of_objects 0
> number_of_groups 0
> elseif LR_BORDERDISPUTE
>    number_of_objects 0
> number_of_groups 0
> else
>    number_of_objects 1
> number_of_groups 1
> endif
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
> if LR_HAMBURGER
>   min_distance_to_players 3
>   max_distance_to_players 12
> else
>   min_distance_to_players 12
>   max_distance_to_players 22
> endif
> }
>
> create_object BOAR
> {
> if LR_MEATBALLS
>    number_of_objects 0
> number_of_groups 0
> elseif LR_DOUBLEMIGRATION
>    number_of_objects 0
> number_of_groups 0
> elseif LR_BORDERDISPUTE
>    number_of_objects 0
> number_of_groups 0
> else
>    number_of_objects 1
> number_of_groups 1
> endif
> set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
> if LR_HAMBURGER
>   min_distance_to_players 3
>   max_distance_to_players 12
> else
>   min_distance_to_players 12
>   max_distance_to_players 22
> endif
> }
> ```

**Vitruvius:** The game splits the script at every space, so `rnd(1, 4)` falls in two. Write it in one piece: `rnd(1,4)`.

Here it is as it should be:

```rms
create_object SHEEP
{
   number_of_objects rnd(1,4)
number_of_groups 1
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
if LR_HAMBURGER
   min_distance_to_players 4
   max_distance_to_players 8
elseif LR_MEATBALLS
   min_distance_to_players 4
   max_distance_to_players 8
elseif LR_BORDERDISPUTE
   min_distance_to_players 4
   max_distance_to_players 8
else
   min_distance_to_players 12
   max_distance_to_players 24
endif
}
```

The rest is in order.

---

### 453

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> /* Animals */
> if DEATH_MATCH
> else
> create_object DLC_PIG
> {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   set_circular_placement
>   find_closest
>   avoid_forest_zone 2
>   avoid_cliff_zone 3
> }
>
> create_object DLC_GOOSE
> {
>    number_of_objects 2
>    number_of_groups 8
>    set_loose_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players 14
>    max_distance_to_players 30
>    set_circular_placement
>    temp_min_distance_group_placement 8
> }
>
> endif
>
> create_object DLC_STORK
> {
>   number_of_objects 6
>   set_scaling_to_map_size
> }
>
> /* scattered gold and stone  */
>
> create_object GOLD
> {
>   if TINY_MAP
>     number_of_objects 3
>     number_of_groups 2
>     temp_min_distance_group_placement 30
>   elseif SMALL_MAP
>     number_of_objects 3
>     number_of_groups 2
>     temp_min_distance_group_placement 30
>   elseif MEDIUM_MAP
>     number_of_objects 3
>     number_of_groups 3
>     temp_min_distance_group_placement 30
>   elseif LARGE_MAP
>     number_of_objects 3
>     number_of_groups 3
>     temp_min_distance_group_placement 30
>   elseif HUGE_MAP
>     number_of_objects 4
>     number_of_groups 4
>     temp_min_distance_group_placement 30
>   elseif GIGANTIC_MAP
>     number_of_objects 4
>     number_of_groups 5
>     temp_min_distance_group_placement 30
>   elseif LUDIKRIS_MAP
>      number_of_objects 4
>      number_of_groups 26
>      temp_min_distance_group_placement 44
>   endif
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   min_distance_to_players 40
>   set_circular_placement
>   avoid_forest_zone 1
>   avoid_cliff_zone 4
>   actor_area 66
>   actor_area_radius 5
>   min_distance_group_placement 2
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed and each `if` has its `endif`, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 454

> **They ask:** Do capitals matter in a map script?
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   land_percent       20
>   number_of_clumps               80
> }
>
> create_terrain ROAD
> {
>   base_terrain                   DESERT
>   land_percent       100
>   number_of_clumps               100
>   spacing_to_other_terrain_types 3
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DESERT
>   land_percent       100
>   number_of_clumps               100
>   terrain_mask 2
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   Land_Percent       100
>   number_of_clumps               100
> }
>
> create_terrain DESERT
> {
>   base_terrain                   ROAD
>   land_percent       100
>   number_of_clumps               100
> }
>
> create_terrain DIRT
> {
>   base_terrain                   DIRT3
>   land_percent                   100
>   number_of_clumps               100
>   set_scale_by_groups
> }
> ```

**Vitruvius:** Commands are written in small letters only. `Land_Percent` is not the same word as `land_percent`, so the game does not know it.

The piece mended:

```rms
create_terrain DESERT
{
  base_terrain                   ROAD
  land_percent       100
  number_of_clumps               100
}
```

The rest of the piece is sound. The game has the last word.

---

### 455

> **They ask:** Just show me the faulty line and its cure.
>
> > *[Map of 3,371 characters, whole in the lesson itself.]*

**Vitruvius:** Wrong:

```rms
else if SMALL_MAP
```

Right:

```rms
elseif SMALL_MAP
```

`else if` must be one word: `elseif`. With a space it is an `else` and a new `if`, and that one wants an `endif` of its own.

---

### 456

> **They ask:** Give me a full list of what is broken, and the cure for each.
>
> ```rms
> <LAND_GENERATION>
> /* NUISANCE ISLAND 1 */
>
> create_land
> {
>     terrain_type                     LAYER_A
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          25
>   left_border                      25
>   right_border                     25
>   top_border                       25
> }
> bottom_border                    25
>
> // NUISANCE ISLAND 2
>
> create_land
> {
> terrain_type                     LAYER_A
>   land_percent                     1
>   border_fuzziness                 10
>   other_zone_avoidance_distance    7
>   land_id                          25
>   left_border                      25
>   right_border                     25
>   top_border                       25
>   bottom_border                    25
> }
>
> /* ****************************************************** */
> <TERRAIN_GENERATION>
>
> #include_drs F_ColorCorrection.inc
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** The block of `create_land` is closed one line too early, and `bottom_border                    25` is left outside. A setting counts only between the braces.

```rms
create_land
{
    terrain_type                     LAYER_A
  land_percent                     1
  border_fuzziness                 10
  other_zone_avoidance_distance    7
  land_id                          25
  left_border                      25
  right_border                     25
  top_border                       25
  bottom_border                    25
}
```

**2.** That is a remark as C or XS writes it. Here only `/* ... */` is one, with spaces inside the marks.

```rms
/* NUISANCE ISLAND 2 */
```

The rest of the piece is sound. The game has the last word.

---

### 457

> **They ask:** The random part of my map is not random.
>
> ```rms
> <OBJECTS_GENERATION>
> start random
> percent_chance 4 #define VEZICKA
> percent_chance 4 #define MALAVEZICKA
> percent_chance 92 #define NOTHING
> end_random
>
> start_random
> percent_chance 50 #define JUSTONE
> percent_chance 30 #define JUSTTWO
> percent_chance 20 #define JUSTTHREE
> end_random
>
> if VEZICKA
> create_object WATCH_TOWER
> {
> if JUSTONE
>   number_of_objects 1
> elseif JUSTTWO
>   number_of_objects 2
> elseif JUSTTHREE
>   number_of_objects 3
> endif
>
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 15
>   min_distance_group_placement 3
> }
> elseif NOTHING
> elseif MALAVEZICKA
> create_object OUTPOST
> {
> if JUSTONE
>   number_of_objects 1
> elseif JUSTTWO
>   number_of_objects 2
> elseif JUSTTHREE
>   number_of_objects 3
> endif
>
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 15
>   min_distance_group_placement 3
> }
> endif
> ```

**Vitruvius:** `start random` must be one word: `start_random`. Cut in two, no lot begins here.

Put this in its place:

```rms
start_random
percent_chance 4 #define VEZICKA
percent_chance 4 #define MALAVEZICKA
percent_chance 92 #define NOTHING
end_random
```

I found nothing else wrong in what you sent.

---

### 458

> **They ask:** Please find the mistake.
>
> ```rms
> <OBJECTS_GENERATION>
> if DESERT_MAP
> create_object PALMTREE
> {
>   number_of_objects          40
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> elseif FROZEN_MAP
> create_object SNOWPINETREE
> {
>   number_of_objects          40
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
> else
> create_object OAKTREE
> {
>   number_of_objects          40
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
> }
>
> create_object DORADO
> {
>   number_of_objects                   4
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
>
> create_object SNAPPER
> {
>   number_of_objects                   3
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
> }
> ```

**Vitruvius:** `if DESERT_MAP` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

Put this in its place:

```rms
if DESERT_MAP
create_object PALMTREE
{
  number_of_objects          40
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
elseif FROZEN_MAP
create_object SNOWPINETREE
{
  number_of_objects          40
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
else
create_object OAKTREE
{
  number_of_objects          40
  set_gaia_object_only
  set_scaling_to_map_size
  min_distance_to_players    8
}
endif
```

Nothing else here troubles me. Try it in the game.

---

### 459

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands {
>   land_id 1
>   terrain_type GRASS
>   land_percent 0
>   base_size 0
>   left_border 90
>   top_border 40
>   bottom_border 40
> }
>
> /* =================================================================================================== */
> create_elevation 7 {
>   base_terrain GRASS
>   if TINY_MAP
>     number_of_tiles 8000
>     number_of_clumps 8000
>   elseif SMALL_MAP
>     number_of_tiles 12000
>     number_of_clumps 12000
>   elseif MEDIUM_MAP
>     number_of_tiles 16500
>     number_of_clumps 16500
>   elseif LARGE_MAP
>     number_of_tiles 24000
>     number_of_clumps 24000
>   elseif HUGE_MAP
>     number_of_tiles 30000
>     number_of_clumps 30000
>   elseif GIGANTIC_MAP
>     number_of_tiles 35000
>     number_of_clumps 35000
>   elseif LUDIKRIS_MAP
>     number_of_tiles 140000
>     number_of_clumps 140000
>   endif
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `land_id` inside `create_player_lands` is the cause. A land with an id no longer counts as the land of a player, so what is placed with `set_place_for_every_player` is not placed, the Town Centers too. Give ids only to lands made with `create_land`.

```rms
create_player_lands {
  terrain_type GRASS
  land_percent 0
  base_size 0
  left_border 90
  top_border 40
  bottom_border 40
}
```

**2.** The heading `<ELEVATION_GENERATION>` is missing before `create_elevation 7`. Each command belongs to its section, and without the heading this one stands in the section above.

```rms
<ELEVATION_GENERATION>
create_elevation 7 {
  base_terrain GRASS
  if TINY_MAP
    number_of_tiles 8000
    number_of_clumps 8000
  elseif SMALL_MAP
    number_of_tiles 12000
    number_of_clumps 12000
  elseif MEDIUM_MAP
    number_of_tiles 16500
    number_of_clumps 16500
  elseif LARGE_MAP
    number_of_tiles 24000
    number_of_clumps 24000
  elseif HUGE_MAP
    number_of_tiles 30000
    number_of_clumps 30000
  elseif GIGANTIC_MAP
    number_of_tiles 35000
    number_of_clumps 35000
  elseif LUDIKRIS_MAP
    number_of_tiles 140000
    number_of_clumps 140000
  endif
}
```

I have read it, not played it: generate it once and look.

---

### 460

> **They ask:** The script looks fine in my editor, but the game ignores most of it.
>
> ```rms
> <OBJECTS_GENERATION>
> /* farmland trees*/
> create_object DLC_ACACIATREE {
>   number_of_objects 20
>   terrain_to_place_on DIRT
>   set_scaling_to_map_size
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 5
>   min_distance_to_players 12
>   set_circular_placement
> }
> create_object OLIVE_TREE {
>   number_of_objects 20
>   terrain_to_place_on DIRT
>   set_scaling_to_map_size
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 5
>   min_distance_to_players 12
>   set_circular_placement
> }
> create_object DLC_DRAGONTREE {
>   number_of_objects 20
>   terrain_to_place_on DIRT
>   set_scaling_to_map_size
>   avoid_forest_zone 1
>   temp_min_distance_group_placement 5
>   min_distance_to_players 12
>   set_circular_placement
> }
> ```

**Vitruvius:** Before `*/` a space is missing. The mark must stand alone, or the remark never ends.

Mended:

```rms
/* farmland trees */
```

I found nothing else wrong in what you sent.

---

### 461

> **They ask:** How large will this get? I am confused by my own script.
>
> ```rms
> <LAND_GENERATION>
> base_terrain DIRT
> create_player_lands
> {
>   terrain_type DIRT
>   land_percent 100
>   top_border 10
>   bottom_border 10
>   right_border 10
>   left_border 10
>   base_size 9
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 85
>   bottom_border 0
>   right_border 85
>   left_border 0
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   number_of_tiles 400
>   top_border 85
>   bottom_border 0
>   right_border 0
>   left_border 85
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 0
>   bottom_border 85
>   right_border 85
>   left_border 0
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 0
>   bottom_border 85
>   right_border 0
>   left_border 85
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 35
>   bottom_border 35
>   right_border 35
>   left_border 35
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 85
>   bottom_border 0
>   right_border 35
>   left_border 35
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 0
>   bottom_border 85
>   right_border 35
>   left_border 35
> }
> create_land
> {
>   terrain_type WATER
>   land_percent 100
>   top_border 35
>   bottom_border 35
>   right_border 85
>   left_border 0
> }
> ```

**Vitruvius:** `land_percent` and `number_of_tiles` exclude each other, and `create_land` has both. Keep one. I kept the percentage, for that grows with the size of the map.

So it should stand:

```rms
create_land
{
  terrain_type WATER
  land_percent 100
  top_border 85
  bottom_border 0
  right_border 0
  left_border 85
}
```

The rest is in order.

---

### 462

> **They ask:** Look this over from top to bottom, please. I fear it is more than one thing.
>
> ```rms
> <OBJECTS_GENERATION>
> create_object DORADO
> {
> if CAPTAINFINBAD
>   number_of_objects 10
> elseif CAPTAINFINOUCH
>   number_of_objects 9
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> create_object TUNA
> {
> if CAPTAINFINBAD
>   number_of_objects 10
> elseif CAPTAINFINOUCH
>   number_of_objects 9
> endif
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   Max_Distance_To_Other_Zones 4
>      min_distance_group_placement 4
> }
> create_object SNAPPER
> {
> if CAPTAINFINBAD
>   number_of_objects 10
> elseif CAPTAINFINOUCH
>   number_of_objects 9
>
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones 5
>      min_distance_group_placement 4
> }
> ```

**Vitruvius:** Three things are wrong, from top to bottom.

**1.** A `}` has been lost at the end of `create_object DORADO`. Every `{` needs its partner, and here the next command begins while the block is still open.

```rms
create_object DORADO
{
if CAPTAINFINBAD
  number_of_objects 10
elseif CAPTAINFINOUCH
  number_of_objects 9
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

**2.** Commands are written in small letters only. `Max_Distance_To_Other_Zones` is not the same word as `max_distance_to_other_zones`, so the game does not know it.

```rms
create_object TUNA
{
if CAPTAINFINBAD
  number_of_objects 10
elseif CAPTAINFINOUCH
  number_of_objects 9
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 4
     min_distance_group_placement 4
}
```

**3.** `if CAPTAINFINBAD` is opened and never closed: `endif` is missing. Without it the condition goes on, and where it is false the game skips far more than you meant.

```rms
create_object SNAPPER
{
if CAPTAINFINBAD
  number_of_objects 10
elseif CAPTAINFINOUCH
  number_of_objects 9
endif

  set_scaling_to_map_size
  set_gaia_object_only
  max_distance_to_other_zones 5
     min_distance_group_placement 4
}
```

I have read it, not played it: generate it once and look.

---

### 463

> **They ask:** Tight or loose? I do not see what I get.
>
> ```rms
> <OBJECTS_GENERATION>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
> create_object DLC_BEAR
> {
>   number_of_groups          999
>   set_loose_grouping
>   number_of_objects   1
>   set_gaia_object_only
>   temp_min_distance_group_placement 50
>   min_distance_to_players    40
>   avoid_actor_area 1428
> }
> endif
>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> elseif EMPIRE_WARS
> else
> create_object DEER
> {
>    number_of_objects 3
>    set_loose_grouping
>   set_tight_grouping
>    set_gaia_object_only
>    set_place_for_every_player
>    min_distance_to_players    19
>    max_distance_to_players    25
> }
> endif
>
> if BATTLE_ROYALE
> elseif DEATH_MATCH
> elseif INFINITE_RESOURCES
> else
>
> create_object SNOWPINETREE
> {
>   number_of_objects          30
>   set_gaia_object_only
>   set_scaling_to_map_size
>   min_distance_to_players    8
>   avoid_actor_area 12
>   avoid_actor_area 14
>   avoid_actor_area 149
>   avoid_actor_area 61
>   avoid_actor_area 62
>   avoid_actor_area 63
>   avoid_actor_area 65
>   avoid_actor_area 66
>   avoid_actor_area 67
>
>   avoid_forest_zone 2
>
> }
>
> endif
>
> /* CAPTAIN FIN BOSS */
>
> if INFINITE_RESOURCES
> else
>
> create_object DORADO
> {
>   number_of_objects                   6
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
>   min_distance_group_placement  4
> }
> create_object TUNA
> {
>   number_of_objects                   150
>   set_scaling_to_map_size
>   set_gaia_object_only
>   max_distance_to_other_zones         4
>   min_distance_group_placement  8
> }
>
> create_object SHORE_FISH
> {
>   number_of_objects                   25
>   set_scaling_to_map_size
>   set_gaia_object_only
>  min_distance_group_placement  3
> }
>
> endif
>
> /* CAPTAIN FIN BOSS END */
>
> /* ****************************************************** */
>
> <ELEVATION_GENERATION>
>
> #const LAYER_D 32
>
> #define GNRELEV_HEIGHT05
> #define GNRELEV_INTENSITY_G
> #define GNRELEV_LAY_D
>
> #include_drs GeneratingElevation.inc
>
> /* ****************************************************** */
> <CLIFF_GENERATION>
> min_number_of_cliffs 5
> max_number_of_cliffs 10
> min_length_of_cliff  3
> max_length_of_cliff  7
> cliff_type           CT_SNOW
> ```

**Vitruvius:** `set_loose_grouping` and `set_tight_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_loose_grouping`, which stands first; if you want the other, change the word.

The piece mended:

```rms
create_object DEER
{
   number_of_objects 3
   set_loose_grouping
   set_gaia_object_only
   set_place_for_every_player
   min_distance_to_players    19
   max_distance_to_players    25
}
```

The rest of the piece is sound. The game has the last word.

---

### 464

> **They ask:** Does this hold together?
>
> ```rms
> <OBJECTS_GENERATION>
> /* ****************************************************** */
>
> create_object FORAGE
> {
>   number_of_objects        6
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players      12
>   min_distance_group_placement  3
>   max_distance_to_other_zones  7
> }
>
> create_object STONE
> {
>   number_of_objects        4
>   group_placement_radius      2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players      18
>   min_distance_group_placement  3
> max_distance_to_other_zones  5
> }
>
> create_object GOLD
> {
>   number_of_objects        5
>   group_placement_radius      3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      10
>   max_distance_to_players      18
>   min_distance_group_placement  3
> max_distance_to_other_zones  5
> }
>
> /* BAA BAA */
> create_object SHEEP
> {
>   number_of_objects        4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players      9
>   max_distance_to_players      11
> }
> ```

**Vitruvius:** I find no fault in it: every one of the 4 blocks is closed, and every command is spelled rightly and stands where it belongs. If the map still misbehaves, the cause lies in another part: send me that one too.

---

### 465

> **They ask:** One line here does nothing. Which?
>
> ```rms
> <LAND_GENERATION>
>   if GENERATE_LAND_D
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circuular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 55 80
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
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 35 45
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
>
>   if GENERATE_LAND_F
>     create_land
>     {
>       terrain_type SPAWN_TERRAIN
>       land_percent 4
>       base_size 8
>       set_circular_base
>       clumping_factor 15
>       other_zone_avoidance_distance 12
>       base_elevation 2
>       zone 10
>
>       land_position 55 65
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
> ```

**Vitruvius:** `set_circuular_base` is no command; the name is `set_circular_base`. The game says nothing about it: it passes over the word, and the setting is lost.

Here it is as it should be:

```rms
create_land
{
  terrain_type SPAWN_TERRAIN
  land_percent 4
  base_size 8
  set_circular_base
  clumping_factor 15
  other_zone_avoidance_distance 12
  base_elevation 2
  zone 10

  land_position 55 80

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

Everything else may stay as it is. Generate the map and see. I take for granted that `SPAWN_TERRAIN` is defined in a part you did not send.

---

### 466

> **They ask:** check this please
>
> ```rms
> <OBJECTS_GENERATION>
> /* far gold */
> create_object GOLD {
>   number_of_objects 4
>   group_placement_radius 3
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 23
>       max_distance_to_players 8
>     percent_chance 50
>       min_distance_to_players 27
>       max_distance_to_players 32
>   end_random
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
> }
>
> /* near stone */
> create_object STONE {
>   number_of_objects 5
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 18
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
> }
>
> /* far stone */
> create_object STONE {
>   number_of_objects 4
>   group_placement_radius 2
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   start_random
>     percent_chance 50
>       min_distance_to_players 20
>       max_distance_to_players 24
>     percent_chance 50
>       min_distance_to_players 22
>       max_distance_to_players 27
>   set_circular_placement
>   min_distance_group_placement 4
>   max_distance_to_other_zones 4
>   avoid_forest_zone 2
> }
>
> /* sheep - one less because of the the fish */
> create_object DLC_PIG {
>   number_of_objects 3
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 8
>   set_circular_placement
>   avoid_forest_zone 2
> }
> ```

**Vitruvius:** `start_random` is opened and never closed: `end_random` is missing. Without it the lots do not end where you meant.

The piece mended:

```rms
create_object STONE {
  number_of_objects 4
  group_placement_radius 2
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  start_random
    percent_chance 50
      min_distance_to_players 20
      max_distance_to_players 24
    percent_chance 50
      min_distance_to_players 22
      max_distance_to_players 27
  end_random
  set_circular_placement
  min_distance_group_placement 4
  max_distance_to_other_zones 4
  avoid_forest_zone 2
}
```

Nothing else here troubles me. Try it in the game.

---

### 467

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <TERRAIN_GENERATION>
> /* SECONDARY PATCH
>
> if DESERT_MAP
> create_terrain DESERT
> {
>   base_terrain                   DIRT
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   5
>   set_scale_by_size
> }
> elseif FROZEN_MAP
> create_terrain GRASS_SNOW
> {
>   base_terrain                   SNOW
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   5
>   set_scale_by_size
> }
> else
> create_terrain GRASS3
> {
>   base_terrain                   GRASS
>   number_of_clumps               24
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
>
> // TERTIARY PATCH
>
> if DESERT_MAP
>    create_terrain GRAS3
> {
>   base_terrain                   DIRT
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> elseif FROZEN_MAP
>    create_terrain DIRT
> {
>   base_terrain                   DIRT_SNOW
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> }
> else
> create_terrain DIRT3
> {
>   base_terrain                   GRASS
>   number_of_clumps               30
>   spacing_to_other_terrain_types 1
>   land_percent                   2
>   set_scale_by_size
> }
> endif
> ```

**Vitruvius:** Four things are wrong, from top to bottom.

**1.** This remark is never closed. To the game everything after `/*` is remark until its own `*/` comes, so the script after it is not read.

```rms
/* SECONDARY PATCH */
```

**2.** `//` begins no remark in a map script, though it does in many languages. The game reads these words as commands. Remarks stand between `/*` and `*/`.

```rms
/* TERTIARY PATCH */
```

**3.** There is no `GRAS3`. The name is `GRASS3`. The game does not complain of a name it does not know, so you only see it on the map.

```rms
create_terrain GRASS3
{
  base_terrain                   DIRT
  number_of_clumps               30
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
```

**4.** Count the braces at `create_terrain DIRT`: one is opened and two are closed.

```rms
create_terrain DIRT
{
  base_terrain                   DIRT_SNOW
  number_of_clumps               30
  spacing_to_other_terrain_types 1
  land_percent                   2
  set_scale_by_size
}
```

Everything else may stay as it is. Generate the map and see.

---

### 468

> **They ask:** Something in here is broken.
>
> ```rms
> <TERRAIN_GENERATION>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   GRASS
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain GRASS
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain GRASS
> {
>   base_terrain                   DIRT2
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DIRT3
> {
>   base_terrain                   DESERT
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_DRYGRASS
> {
>   base_terrain                   LEAVES
>   land_percent                   100
>   number_of_clumps               1000
> }
>
> create_terrain DLC_FORESTAUTUMN
> {
>   base_terrain                   DLC_DRYGRASS
>   land_percent                   10
>   number_of_clumps               60
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> }
>
> create_terrain DLC_FORESTDEAD
> {
>   base_terrain                   GRASS
>   land_percent                   200
>   number_of_clumps               30
> spacing_to_other_terrain_types 3
> set_avoid_player_start_areas
> }
>
> /*
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               2
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               2
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               2
> terrain_mask 1
> }
>
> create_terrain SNOW
> {
>   base_terrain                   DIRT3
>   land_percent                   1
>   number_of_clumps               2
> terrain_mask 1
> }
> */
>
> create_terrain SNOW
> {
>   base_terrain                   GRASS
>   land_percent                   4
>   number_of_clumps               94
> terrain_mask 2
> }
> ```

**Vitruvius:** A percentage cannot pass 100, and here it does. I took the zeros away, which leaves 2. If you meant another share, write that.

So it should stand:

```rms
create_terrain DLC_FORESTDEAD
{
  base_terrain                   GRASS
  land_percent                   2
  number_of_clumps               30
spacing_to_other_terrain_types 3
set_avoid_player_start_areas
}
```

I have read it, not played it: generate it once and look.

---

### 469

> **They ask:** Just show me the faulty line and its cure.
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> base_terrain GRASS
>
> create_player_lands
> {
>   terrain_type  GASS
>   land_percent                     20
>   base_size                        13
>   border_fuzziness                 15
>   clumping_factor                  15
> }
>
> create_land
> {
>   terrain_type  WATER
>   land_percent                     80
>   left_border                      15
>   right_border                     15
>   top_border                       15
>   bottom_border                    15
>   border_fuzziness                 15
>   clumping_factor                  5
>   other_zone_avoidance_distance    2
> }
> ```

**Vitruvius:** Wrong:

```rms
terrain_type  GASS
```

Right:

```rms
terrain_type  GRASS
```

`GASS` is a slip for `GRASS`. Names must be right to the last letter, and the game gives no warning.

---

### 470

> **They ask:** Are my chances right?
>
> ```rms
> /* ****************************************************** */
>
> <LAND_GENERATION>
> start_random
> percent_chance 65
>   #define SUMMER_MAP
> percent_chance 25
>   #define WINTER_MAP
> end_random
>
> base_terrain                     WATER
>
> create_player_lands
> {
> if WINTER_MAP
>   terrain_type                     SNOW
> else
>   terrain_type                     DIRT
> endif
>
>   land_percent                      100
>   base_size                           9
>   set_zone_by_team
> if SUMMER_MAP
>   other_zone_avoidance_distance       3
> elseif WINTER_MAP
>   other_zone_avoidance_distance       6
> endif
>
> }
>
> /* ***************************************** */
> <TERRAIN_GENERATION>
> if WINTER_MAP
> create_terrain SNOW_FOREST
> {
>   base_terrain                   SNOW
>   spacing_to_other_terrain_types 4
>   land_percent                   12
>   number_of_clumps               20
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> else
> create_terrain PINE_FOREST
> {
>   base_terrain                   DIRT
>   spacing_to_other_terrain_types 4
>   land_percent                   12
>   number_of_clumps               20
>   set_avoid_player_start_areas
>   set_scale_by_groups
> }
> endif
> ```

**Vitruvius:** The chances add up to only 90. In the rest of the games none of them is drawn. Together they should make 100, so I raised the first of them.

So it should stand:

```rms
start_random
percent_chance 75
  #define SUMMER_MAP
percent_chance 25
  #define WINTER_MAP
end_random
```

I found nothing else wrong in what you sent.

---

### 471

> **They ask:** There are several mistakes in here. Find them all.
>
> ```rms
> <OBJECTS_GENERATION>
> /* near forage */
> create_object DLC_ORANGEBUSH {
>   number_of_objects 4
>   group_placement_radius 1
>   set_tight_grouping
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 11
>   set_circular_placement
>   min_distance_group_placement 3
>   avoid_forest_zone 2
>   avoid_actor_area 2009
> }
>
> /* near gold */
> create_object GOLD {
>   number_of_objects 4
>   number_of_groups 2
>   group_placement_radius 1
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
>   max_distance_to_other_zones 4
>   temp_min_distance_group_placement 8
>   avoid_forest_zone 3
>   avoid_actor_area 6730
> }
> ```

**Vitruvius:** Two things are wrong, from top to bottom.

**1.** `set_tight_grouping` and `set_loose_grouping` exclude each other: the members of a group lie close together or apart, not both. Keep one. I kept `set_tight_grouping`, which stands first; if you want the other, change the word.

```rms
create_object DLC_ORANGEBUSH {
  number_of_objects 4
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 11
  set_circular_placement
  min_distance_group_placement 3
  avoid_forest_zone 2
  avoid_actor_area 2009
}
```

**2.** For things that belong to nobody, such as GOLD, `set_place_for_every_player` works only together with `set_gaia_object_only`. That line is gone.

```rms
create_object GOLD {
  number_of_objects 4
  number_of_groups 2
  group_placement_radius 1
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
  max_distance_to_other_zones 4
  temp_min_distance_group_placement 8
  avoid_forest_zone 3
  avoid_actor_area 6730
}
```

I have read it, not played it: generate it once and look.

---

[Next page](wounds_v1_17.md)
