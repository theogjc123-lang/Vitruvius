# File types, the first lessons, page 1 of 1

### 1

> **They ask:** This is the full untruncated random map rms/Zetnus/ZN@KingOfTheHole.rms. Using only this file, explain how the center is built, what land_id 10 is for, how elevation and height_limits interact, and how the three resource rings differ. Do not describe commands that are not written here.
>
> /*
> KING OF THE HOLE
>
> Most recent update: 05 May 2022
> By: Zetnus
> Zetnus@outlook.com
>
>
> suggested settings:
> -king of the hill
> -tiny map size
> -free for fall
>
>
> Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub
>
>
> */
>
> #const ROCK_KOTH 40
>
> #const OUTLAW 158
> #const MONKEY_BOY 860
>
> /* =================================================================================================== */
> <PLAYER_SETUP>
> random_placement
> ai_info_map_type SOCOTRA 0 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain DLC_SAVANNAH
>
> create_player_lands {
> 	terrain_type DLC_CRACKED
> 	land_percent 100
> 	base_size 8
> 	top_border 19
> 	right_border 19
> 	left_border 19
> 	bottom_border 19
> 	zone 1
> 	base_elevation 5
> 	circle_radius 24 0
> }
>
> create_land {
> 	terrain_type ROCK_KOTH
> 	land_percent 0
> 	base_size 12
> 	land_position 50 50
> 	zone 1
> 	land_id 10
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
>
> create_elevation 5 {
> 	base_terrain DLC_CRACKED
> 	number_of_tiles 9320
> 	number_of_clumps 99
> 	set_scale_by_size
> 	enable_balanced_elevation
> }
>
> create_elevation 7 {
> 	base_terrain DLC_SAVANNAH
> 	number_of_tiles 9320
> 	number_of_clumps 99
> 	set_scale_by_size
> 	enable_balanced_elevation
> }
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> create_terrain DLC_DRAGONFOREST {
> 	base_terrain DLC_SAVANNAH
> 	land_percent 100
> 	number_of_clumps 999
> 	height_limits 7 8
> }
>
> create_terrain DLC_QUICKSAND {
> 	base_terrain ROCK_KOTH
> 	land_percent 100
> 	number_of_clumps 999
> 	height_limits 2 4
> 	terrain_mask 2
> }
>
> create_terrain DESERT {
> 	base_terrain DLC_QUICKSAND
> 	land_percent 100
> 	number_of_clumps 999
> 	height_limits 4 5
> 	terrain_mask 2
> }
>
> create_terrain DLC_DIRT4 {
> 	base_terrain DLC_CRACKED
> 	land_percent 10
> 	number_of_clumps 5
> 	set_scale_by_groups
> 	terrain_mask 1
> }
>
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> /* ring around the center */
> create_object DLC_BAOBABTREE {
> 	number_of_objects 9320
> 	terrain_to_place_on DESERT
> 	resource_delta -190
> }
>
> create_object TOWN_CENTER {
> 	set_place_for_every_player
> 	max_distance_to_players 0
> }
>
> /* center */
> create_object MAP_REVEALER {
> 	set_place_for_every_player
> 	number_of_objects 9320
> 	terrain_to_place_on ROCK_KOTH
> }
> create_object MONKEY_BOY {
> 	place_on_specific_land_id 10
> 	terrain_to_place_on ROCK_KOTH
> 	number_of_objects 8
> 	set_scaling_to_player_number
> 	set_gaia_object_only
> 	min_distance_to_players 6
> 	max_distance_to_players 6
> 	temp_min_distance_group_placement 4
> }
> create_object IRON_BOAR {
> 	place_on_specific_land_id 10
> 	terrain_to_place_on ROCK_KOTH
> 	number_of_objects 12
> 	set_scaling_to_player_number
> 	set_gaia_object_only
> 	min_distance_to_players 6
> 	temp_min_distance_group_placement 3
> }
> create_object RABID_WOLF {
> 	place_on_specific_land_id 10
> 	terrain_to_place_on ROCK_KOTH
> 	number_of_objects 16
> 	set_scaling_to_player_number
> 	set_gaia_object_only
> 	min_distance_to_players 6
> 	temp_min_distance_group_placement 2
> }
> create_object OUTLAW {
> 	place_on_specific_land_id 10
> 	terrain_to_place_on ROCK_KOTH
> 	number_of_objects 16
> 	set_scaling_to_player_number
> 	set_gaia_object_only
> 	min_distance_to_players 6
> 	max_distance_to_players 8
> 	temp_min_distance_group_placement 1
> }
> create_object DLC_LION {
> 	place_on_specific_land_id 10
> 	terrain_to_place_on ROCK_KOTH
> 	number_of_objects 16
> 	set_scaling_to_player_number
> 	set_gaia_object_only
> 	min_distance_to_players 6
> 	temp_min_distance_group_placement 1
> }
> create_object DIRE_WOLF {
> 	place_on_specific_land_id 10
> 	terrain_to_place_on ROCK_KOTH
> 	number_of_objects 16
> 	set_scaling_to_player_number
> 	set_gaia_object_only
> 	min_distance_to_players 6
> 	temp_min_distance_group_placement 1
> }
>
> create_object VILLAGER {
> 	set_place_for_every_player
> 	min_distance_to_players 3
> 	max_distance_to_players 6
> }
>
> /* Regicide support */
> if REGICIDE
> 	create_object KING {
> 		set_place_for_every_player
> 		min_distance_to_players 3
> 		max_distance_to_players 5
> 		set_circular_placement
> 	}
> endif
>
> create_object RELIC {
> 	set_place_for_every_player
> 	number_of_objects 2
> 	set_gaia_object_only
> 	min_distance_to_players 4
> 	max_distance_to_players 6
> 	set_circular_placement
> }
>
> /* more resources */
> create_object DLC_ORANGEBUSH {
> 	number_of_objects 5
> 	number_of_groups 2
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 6
> 	max_distance_to_players 12
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 6
> }
> create_object GOLD {
> 	number_of_objects 5
> 	number_of_groups 2
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	max_distance_to_players 12
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 6
> }
> create_object STONE {
> 	number_of_objects 4
> 	number_of_groups 2
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	max_distance_to_players 12
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 6
> }
>
> create_object DLC_ELEPHANT {
> 	number_of_objects 2
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	max_distance_to_players 12
> 	set_circular_placement
> 	temp_min_distance_group_placement 4
> }
>
> create_object DLC_GOAT {
> 	terrain_to_place_on DLC_CRACKED
> 	number_of_objects 3
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 8
> 	max_distance_to_players 14
> 	set_circular_placement
> }
>
> create_object GAZELLE {
> 	number_of_objects 8
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 10
> 	max_distance_to_players 19
> 	set_circular_placement
> 	avoid_actor_area 13
> }
>
>
> /* scattered resources */
> create_object DLC_ORANGEBUSH {
> 	number_of_objects 4
> 	number_of_groups 2
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_scaling_to_player_number
> 	min_distance_to_players 20
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 20
> }
> create_object GOLD {
> 	number_of_objects 4
> 	number_of_groups 2
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_scaling_to_player_number
> 	min_distance_to_players 20
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 20
> }
> create_object STONE {
> 	number_of_objects 3
> 	number_of_groups 2
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_scaling_to_player_number
> 	min_distance_to_players 20
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 20
> }
>
>
>
>

**Vitruvius:** Suggested settings in the header are king of the hill, tiny map size, and free for all. Constants are ROCK_KOTH 40, OUTLAW 158, and MONKEY_BOY 860.

<PLAYER_SETUP> is random_placement, ai_info_map_type SOCOTRA 0 0 0, and behavior_version 1.

The map base is DLC_SAVANNAH. create_player_lands paints DLC_CRACKED at land_percent 100, base_size 8, a border of 19 on every side, zone 1, base_elevation 5, and circle_radius 24 0. The center is a separate create_land: terrain ROCK_KOTH, land_percent 0, base_size 12, land_position 50 50, the same zone 1, and land_id 10. land_percent 0 with a base_size still places a fixed pad; the id is what later objects use to stay on that pad.

Elevation is two balanced passes, both number_of_tiles 9320, number_of_clumps 99, set_scale_by_size, enable_balanced_elevation. create_elevation 5 is limited to DLC_CRACKED. create_elevation 7 is limited to DLC_SAVANNAH. Terrain then cuts by height: DLC_DRAGONFOREST replaces DLC_SAVANNAH only at height_limits 7 8; DLC_QUICKSAND replaces ROCK_KOTH at height_limits 2 4 with terrain_mask 2; DESERT replaces that quicksand at height_limits 4 5, also mask 2. A small DLC_DIRT4 patch (10 percent, 5 clumps, terrain_mask 1) sits on DLC_CRACKED with no height limit.

Objects use land_id 10 only for the center garrison, all of them terrain_to_place_on ROCK_KOTH, set_gaia_object_only, set_scaling_to_player_number, and min_distance_to_players 6: MONKEY_BOY 8, IRON_BOAR 12, RABID_WOLF 16, OUTLAW 16 (that one also has max_distance_to_players 8), DLC_LION 16, and DIRE_WOLF 16. MAP_REVEALER is also forced onto ROCK_KOTH, 9320 copies, for every player. The comment above DLC_BAOBABTREE calls it the ring around the center: 9320 trees on DESERT with resource_delta -190. The file does not say what -190 subtracts.

The player start is a town center at max_distance_to_players 0, then villagers at distance 3 to 6. A king is added only inside if REGICIDE, distance 3 to 5, set_circular_placement. Two relics per player use the same circular placement at distance 4 to 6.

The near resource ring is set_place_for_every_player and set_circular_placement, mostly max distance 12: DLC_ORANGEBUSH, GOLD, and STONE as tight groups (5, 5, and 4 objects, 2 groups), DLC_ELEPHANT 2, DLC_GOAT 3 restricted to DLC_CRACKED at distance 8 to 14, and GAZELLE 8 at distance 10 to 19 with avoid_actor_area 13. The far ring drops set_place_for_every_player, sets min_distance_to_players 20, adds set_scaling_to_player_number, and uses a temp spacing of 20: orange bush and gold at 4 objects, stone at 3, each in 2 tight groups.

---

### 2

> **They ask:** This is the full untruncated random map rms/Zetnus/ZN@RingNomad.rms. Explain the land layout, the paired water conversions, and what create_connect_all_players_land is told to do. Then contrast the inner GRASS2 resources with the outer GRASS resources. Stay inside this file. The header says it only works in DE.
>
> /* Ring Nomad */
>
> /*
>
> Most recent update: 06 April 2022
>
> By: Zetnus
> Zetnus@outlook.com
>
> -created for Spring Brawl
> -only works in DE
>
> Learn about random map scripting: https://docs.google.com/document/d/e/2PACX-1vR_I1I9u-hI2FFm-EYyjoM_-9dNJFOfTaIgr05wXNbdpv9tI18b6r18ARULy3Jqyvlq6-lc2VjX6xP4/pub
>
>
> */
>
>
> /* =================================================================================================== */
> <PLAYER_SETUP>
> random_placement
> nomad_resources
> ai_info_map_type CUSTOM 1 0 0
> behavior_version 1
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain GRASS
>
> create_player_lands {
> 	land_percent 18
> 	terrain_type DLC_WATER5
> 	base_size 14
> 	circle_radius 30 0
> 	left_border 8
> 	right_border 8
> 	top_border 8
> 	bottom_border 8
> 	other_zone_avoidance_distance 5
> 	border_fuzziness 0
> }
>
> create_land {
> 	land_percent 100
> 	terrain_type GRASS2
> 	land_position 50 50
> 	left_border 22
> 	right_border 22
> 	top_border 22
> 	bottom_border 22
> }
>
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> #const UNDERBRUSH 71
>
> /* forests */
> create_terrain FOREST {
> 	base_terrain GRASS
> 	land_percent 7
> 	number_of_clumps 14
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
> }
> create_terrain FOREST {
> 	base_terrain GRASS2
> 	land_percent 3
> 	number_of_clumps 5
> 	set_scale_by_groups
> 	spacing_to_other_terrain_types 2
> }
>
> /* cosmetic terrain mixing */
> create_terrain DIRT2 {
> 	base_terrain GRASS
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
> create_terrain LEAVES {
> 	base_terrain GRASS
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
> create_terrain UNDERBRUSH {
> 	base_terrain GRASS
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
> create_terrain DLC_DIRT4 {
> 	base_terrain GRASS
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
>
> create_terrain DLC_JUNGLEGRASS {
> 	base_terrain GRASS2
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
> create_terrain UNDERBRUSH {
> 	base_terrain GRASS2
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
> create_terrain LEAVES {
> 	base_terrain GRASS2
> 	land_percent 8
> 	number_of_clumps 30
> 	terrain_mask 1
> }
>
> /* water mixing */
> create_terrain WATER {
> 	base_terrain DLC_WATER5
> 	land_percent 100
> 	number_of_clumps 999
> 	spacing_to_other_terrain_types 1
> 	terrain_mask 1
> }
> create_terrain WATER {
> 	base_terrain DLC_WATER5
> 	land_percent 100
> 	number_of_clumps 999
> 	spacing_to_other_terrain_types 2
> }
> create_terrain MED_WATER {
> 	base_terrain WATER
> 	land_percent 100
> 	number_of_clumps 999
> 	spacing_to_other_terrain_types 1
> 	terrain_mask 1
> }
> create_terrain MED_WATER {
> 	base_terrain WATER
> 	land_percent 100
> 	number_of_clumps 999
> 	spacing_to_other_terrain_types 2
> }
> create_terrain DEEP_WATER {
> 	base_terrain MED_WATER
> 	land_percent 100
> 	number_of_clumps 999
> 	spacing_to_other_terrain_types 1
> 	terrain_mask 1
> }
> create_terrain DEEP_WATER {
> 	base_terrain MED_WATER
> 	land_percent 100
> 	number_of_clumps 999
> 	spacing_to_other_terrain_types 2
> }
> create_terrain DLC_WATER4 {
> 	base_terrain DEEP_WATER
> 	land_percent 100
> 	number_of_clumps 999
> 	spacing_to_other_terrain_types 1
> 	terrain_mask 1
> }
> create_terrain DLC_WATER4 {
> 	base_terrain DEEP_WATER
> 	land_percent 100
> 	number_of_clumps 999
> 	spacing_to_other_terrain_types 2
> }
>
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
>
> create_connect_all_players_land {
> 	replace_terrain GRASS SHALLOW
> 	replace_terrain BEACH SHALLOW
> 	replace_terrain FOREST SHALLOW
>
> 	terrain_cost GRASS 2
> 	terrain_cost FOREST 2
> 	terrain_cost DLC_WATER5 2
> 	terrain_cost WATER 2
> 	terrain_cost MED_WATER 2
> 	terrain_cost DEEP_WATER 2
> 	terrain_cost DLC_WATER4 2
> 	terrain_cost SHALLOW 1
> 	terrain_cost BEACH 15
> 	terrain_cost GRASS2 15
>
> 	terrain_size GRASS 2 0
> 	terrain_size FOREST 2 0
> 	terrain_size SHALLOW 2 0
> }
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> #const DEAD_FISHTRAP 278
>
> create_object TRANSPORT_SHIP {
> 	set_place_for_every_player
> 	max_distance_to_players 0
> }
> create_object VILLAGER {
> 	ignore_terrain_restrictions
> 	number_of_objects 3
> 	set_place_for_every_player
> 	min_distance_to_players 1
> 	find_closest
> 	force_placement
> }
>
> if REGICIDE
> 	create_object KING {
> 		ignore_terrain_restrictions
> 		set_place_for_every_player
> 		min_distance_to_players 1
> 		find_closest
> 		force_placement
> 	}
> endif
>
> /* DE relic balance */
> create_object RELIC {
> 	max_distance_to_other_zones 2
> 	avoid_forest_zone 2
> 	min_distance_to_players 25
> 	set_circular_placement
> 	min_distance_group_placement 1
> 	if TINY_MAP
> 		number_of_objects 5
> 		temp_min_distance_group_placement 35
> 	elseif SMALL_MAP
> 		number_of_objects 5
> 		temp_min_distance_group_placement 38
> 	elseif MEDIUM_MAP
> 		number_of_objects 5
> 		temp_min_distance_group_placement 38
> 	elseif LARGE_MAP
> 		number_of_objects 7
> 		temp_min_distance_group_placement 48
> 	elseif HUGE_MAP
> 		number_of_objects 8
> 		temp_min_distance_group_placement 52
> 	else
> 		number_of_objects 999
> 		temp_min_distance_group_placement 52
> 	endif
> }
>
> /* scatter resources evenly across the map */
>
> /* inner resources */
> create_object FORAGE {
>     number_of_groups 9999
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	number_of_objects 6
> 	temp_min_distance_group_placement 26
> 	avoid_forest_zone 3
> 	terrain_to_place_on GRASS2
> }
> create_object GOLD {
> 	number_of_groups 9999
> 	number_of_objects 6
> 	temp_min_distance_group_placement 24
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> 	terrain_to_place_on GRASS2
> }
> create_object STONE {
> 	number_of_groups 9999
> 	number_of_objects 4
> 	temp_min_distance_group_placement 24
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> 	terrain_to_place_on GRASS2
> }
> create_object SHEEP {
> 	number_of_groups 9999
> 	number_of_objects 2
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 20
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS2
> }
> create_object DEER {
> 	number_of_groups 9999
> 	number_of_objects 3
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 21
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS2
> }
> create_object BOAR {
> 	number_of_groups 9999
> 	number_of_objects 1
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 24
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS2
> }
>
> /* outer resources - less dense */
> create_object FORAGE {
>     number_of_groups 9999
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	number_of_objects 6
> 	temp_min_distance_group_placement 36
> 	avoid_forest_zone 3
> 	terrain_to_place_on GRASS
> }
> create_object GOLD {
> 	number_of_groups 9999
> 	number_of_objects 6
> 	temp_min_distance_group_placement 34
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> 	terrain_to_place_on GRASS
> }
> create_object STONE {
> 	number_of_groups 9999
> 	number_of_objects 4
> 	temp_min_distance_group_placement 34
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> 	terrain_to_place_on GRASS
> }
> create_object SHEEP {
> 	number_of_groups 9999
> 	number_of_objects 2
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 30
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS
> }
> create_object DEER {
> 	number_of_groups 9999
> 	number_of_objects 3
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 31
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS
> }
> create_object BOAR {
> 	number_of_groups 9999
> 	number_of_objects 1
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 34
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS
> }
>
>
> /* fish */
> create_object SHORE_FISH {
> 	number_of_objects 9999
> 	set_gaia_object_only
> 	min_distance_group_placement  3
> 	temp_min_distance_group_placement 7
> }
> create_object MARLIN2 {
> 	number_of_objects 9999
> 	terrain_to_place_on DLC_WATER4
> 	set_gaia_object_only
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 12
> 	max_distance_to_other_zones 7
> }
> create_object SALMON {
> 	number_of_objects 9999
> 	set_gaia_object_only
> 	max_distance_to_other_zones 4
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 12
> }
> create_object DORADO {
> 	number_of_objects 9999
> 	set_gaia_object_only
> 	max_distance_to_other_zones 4
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 8
> }
>
> /* birds */
> create_object HAWK {
> 	number_of_objects 6
> 	set_scaling_to_map_size
> }
>
>

**Vitruvius:** The header says the map was made for Spring Brawl and only works in DE. <PLAYER_SETUP> is random_placement, nomad_resources, ai_info_map_type CUSTOM 1 0 0, and behavior_version 1. There is no town center in the file.

base_terrain is GRASS. Player lands are not grass: terrain_type DLC_WATER5, land_percent 18, base_size 14, circle_radius 30 0, an 8-tile border on every side, other_zone_avoidance_distance 5, and border_fuzziness 0. A second create_land is the middle: GRASS2, land_percent 100, land_position 50 50, and a 22-tile border on every side. So the playable reading of this file is a water band for the players and a grass center held off the edges by those borders.

#const UNDERBRUSH 71 is used. Forests are small: FOREST on GRASS at 7 percent and 14 clumps, FOREST on GRASS2 at 3 percent and 5 clumps, both spacing 2 and set_scale_by_groups. Cosmetic patches at 8 percent and 30 clumps, all terrain_mask 1, are DIRT2, LEAVES, UNDERBRUSH, and DLC_DIRT4 on GRASS, then DLC_JUNGLEGRASS, UNDERBRUSH, and LEAVES on GRASS2.

Water is a chain of full replacements (land_percent 100, 999 clumps), and each step is written twice. The first of the pair sets spacing_to_other_terrain_types 1 and terrain_mask 1. The second sets spacing 2 and no mask. The chain is DLC_WATER5 to WATER, WATER to MED_WATER, MED_WATER to DEEP_WATER, DEEP_WATER to DLC_WATER4.

<CONNECTION_GENERATION> has one create_connect_all_players_land. It replaces GRASS, BEACH, and FOREST with SHALLOW. Terrain costs are 2 for GRASS, FOREST, and every water type in the chain, 1 for SHALLOW, and 15 for BEACH and GRASS2. terrain_size is 2 0 for GRASS, FOREST, and SHALLOW. GRASS2 is expensive to cross and is not a replace target, so the connector is pushed to cut the outer grass and forest into shallows rather than the center.

Starts are a transport ship at max_distance_to_players 0, then 3 villagers with ignore_terrain_restrictions, find_closest, and force_placement. The king, if REGICIDE, uses the same force placement. Relics use max_distance_to_other_zones 2, avoid_forest_zone 2, min_distance_to_players 25, set_circular_placement, and the usual TINY through HUGE counts (5, 5, 5, 7, 8) with an else of 999.

Inner resources are terrain_to_place_on GRASS2 with number_of_groups 9999: forage 6 at temp spacing 26, gold 6 at 24, stone 4 at 24, sheep 2 at 20, deer 3 at 21, boar 1 at 24. The outer copies are the same object counts on GRASS, but the temp spacings are 10 larger (36, 34, 34, 30, 31, 34). The comment above them says the outer set is less dense. Fish are separate fill loops of 9999: SHORE_FISH, MARLIN2 only on DLC_WATER4, SALMON, and DORADO. HAWK is 6 with set_scaling_to_map_size. #const DEAD_FISHTRAP 278 is declared and never used in this file.

---

### 3

> **They ask:** This is the full untruncated random map rms/Zetnus/ZN@Pamirs.rms. The header says wood is only in the mountains and that nomad resources were removed. Show where the file actually does those things. Also explain the empty elevation section, the cliff block, the repeated terrain conversions, and both connection passes. Do not invent behavior for effect_amount beyond the arguments written here.
>
> /*  Pamir Mountains
> Tajikistan
>
> by Zetnus
> zetnus@outlook.com
> Zetnus#6414 on Discord
>
> A gravelly mountain range sometimes called the roof of the world.
>
> Players begin as nomads in the plains and must choose where to settle.
> Wood is found exclusively in the mountains where it can be difficult to construct a town center.
>
> updates:
> -removed nomad resources, so you have to build a lumber camp while exploring for a good TC spot
> -doubled villager counts
> -mountain percentage increased again
> */
>
>
> /* terrains */
> #const CLIFF_TERRAIN 16
> #const GRAVEL 70
> #const WET_GRAVEL 81
> #const BUSH_FOREST 89
>
> /* objects */
> #const ONGRID_PLACEHOLDER_1 278
> #const BUSH_A 302
> #const ROCK2 1323
> #const FALCON 1056
> #const TERRAIN_BLOCKER 1613
>
>
> /* =================================================================================================== */
> <PLAYER_SETUP>
> random_placement
>
> ai_info_map_type MONGOLIA 1 0 0
> behavior_version 1
>
> effect_amount GAIA_UPGRADE_UNIT BUSH_A DLC_DRAGONTREE 0
> effect_amount GAIA_SET_ATTRIBUTE ROCK ATTR_OCCLUSION_MODE 2
> effect_amount GAIA_SET_ATTRIBUTE ROCK2 ATTR_OCCLUSION_MODE 2
>
> /* =================================================================================================== */
> <LAND_GENERATION>
>
> base_terrain WATER
>
> create_player_lands {
> 	terrain_type BUSH_FOREST
> 	land_percent 25
> 	base_size 1
> 	zone 1
> 	clumping_factor -100
> 	base_elevation 5
> }
>
> /* =================================================================================================== */
> <ELEVATION_GENERATION>
> /* required for land base elevation to work */
>
> /* =================================================================================================== */
> <CLIFF_GENERATION>
>
> /* curliness - the percent chance of turning rather than going straight at any given tile */
> cliff_curliness 5
>
> /* spacing to other cliffs */
> min_distance_cliffs 3 /* 9 tiles */
>
> /* distance from water */
> min_terrain_distance 0
>
> min_number_of_cliffs 9320
> max_number_of_cliffs 9320
> min_length_of_cliff 4
> max_length_of_cliff 8
>
> /* =================================================================================================== */
> <TERRAIN_GENERATION>
>
> color_correction CC_DESERT
>
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
> create_terrain DLC_ROADGRAVEL { base_terrain CLIFF_TERRAIN land_percent 100 number_of_clumps 9320 }
>
> create_terrain GRAVEL { base_terrain WATER land_percent 100 number_of_clumps 9320 }
> create_terrain WET_GRAVEL { base_terrain GRAVEL land_percent 100 number_of_clumps 9320 height_limits 0 0 }
>
> create_terrain DLC_DESERTGRAVEL { base_terrain BUSH_FOREST land_percent 100 number_of_clumps 9320 terrain_mask 1 }
> create_terrain DLC_DESERTGRAVEL { base_terrain BUSH_FOREST land_percent 100 number_of_clumps 9320 terrain_mask 1 }
> create_terrain DLC_DESERTGRAVEL { base_terrain BUSH_FOREST land_percent 100 number_of_clumps 9320 terrain_mask 1 }
> create_terrain DLC_DESERTGRAVEL { base_terrain BUSH_FOREST land_percent 100 number_of_clumps 9320 terrain_mask 1 }
> create_terrain DLC_DESERTGRAVEL { base_terrain BUSH_FOREST land_percent 100 number_of_clumps 9320 terrain_mask 1 }
>
> create_terrain DLC_DESERTGRAVEL { base_terrain GRAVEL land_percent 100 number_of_clumps 9320 height_limits 4 6 terrain_mask 2 }
>
> create_terrain DIRT3 { base_terrain WET_GRAVEL land_percent 100 number_of_clumps 9320 height_limits 0 0 terrain_mask 2 spacing_to_other_terrain_types 1 }
>
> create_terrain WET_GRAVEL { base_terrain DIRT3 land_percent 100 number_of_clumps 9320 terrain_mask 2 spacing_to_other_terrain_types 4 set_flat_terrain_only }
>
> create_terrain DLC_DRYGRASS { base_terrain WET_GRAVEL land_percent 100 number_of_clumps 9320 spacing_to_other_terrain_types 4 set_flat_terrain_only }
> create_terrain WET_GRAVEL { base_terrain DLC_DRYGRASS land_percent 100 number_of_clumps 9320 terrain_mask 2 spacing_to_other_terrain_types 4 set_flat_terrain_only }
>
> create_terrain PINE_FOREST { base_terrain WET_GRAVEL land_percent 1 number_of_clumps 15 set_scale_by_groups spacing_to_other_terrain_types 3 terrain_mask 2 }
>
> /* =================================================================================================== */
> <CONNECTION_GENERATION>
> create_connect_all_lands {
> replace_terrain CLIFF_TERRAIN DLC_ROADGRAVEL
> replace_terrain WATER ICE
> replace_terrain BEACH DLC_ROADGRAVEL
> terrain_size CLIFF_TERRAIN 999 0
> terrain_size GRAVEL 999 0
> terrain_size BUSH_FOREST 999 0
> terrain_size DLC_DESERTGRAVEL 999 0
> }
>
> create_connect_all_lands {
> replace_terrain BEACH DLC_DESERTGRAVEL
> replace_terrain BUSH_FOREST DLC_DESERTGRAVEL
> terrain_cost CLIFF_TERRAIN 9999
> terrain_size BUSH_FOREST 2 0
> terrain_size BEACH 2 0
> terrain_size DLC_DESERTGRAVEL 0 0
> }
>
>
> /* =================================================================================================== */
> <OBJECTS_GENERATION>
>
> create_object TERRAIN_BLOCKER {
> 	number_of_groups 9320
> 	number_of_objects 200
> 	terrain_to_place_on ICE
> }
>
> create_object DLC_SAVANNAHPATCH {
> 	number_of_groups 24
> 	set_scaling_to_map_size
> 	number_of_objects 2
> 	group_variance 1
> 	layer_to_place_on DLC_DRYGRASS
> }
> create_object DLC_SAVANNAHPATCH {
> 	number_of_groups 24
> 	set_scaling_to_map_size
> 	number_of_objects 2
> 	group_variance 1
> 	terrain_to_place_on DIRT3
> }
>
> create_object ROCK {
> 	ignore_terrain_restrictions
> 	number_of_groups 9320
> 	number_of_objects 4
> 	temp_min_distance_group_placement 8
> 	terrain_to_place_on DLC_ROADGRAVEL
> }
> create_object ROCK {
> 	number_of_groups 9320
> 	number_of_objects 4
> 	temp_min_distance_group_placement 8
> 	terrain_to_place_on BUSH_FOREST
> }
> create_object ROCK2 {
> 	ignore_terrain_restrictions
> 	number_of_groups 9320
> 	number_of_objects 200
> 	terrain_to_place_on DLC_ROADGRAVEL
> }
> create_object ROCK2 {
> 	number_of_groups 9320
> 	number_of_objects 200
> 	terrain_to_place_on BUSH_FOREST
> }
>
> create_object VILLAGER {
> 	number_of_objects 6
> 	set_place_for_every_player
> 	terrain_to_place_on WET_GRAVEL
> 	temp_min_distance_group_placement 15
> 	min_distance_group_placement 1
> 	avoid_forest_zone 1
> 	actor_area 1
> 	actor_area_radius 7
> 	avoid_actor_area 1
> }
> create_object HORSE_B {
> 	set_place_for_every_player
> 	layer_to_place_on DLC_DRYGRASS
> 	min_distance_group_placement 4
> 	avoid_forest_zone 2
> 	actor_area 2
> 	actor_area_radius 10
> 	avoid_actor_area 1
> 	avoid_actor_area 2
> }
> if REGICIDE create_object KING {
> 	set_place_for_every_player
> 	layer_to_place_on DLC_DRYGRASS
> 	min_distance_group_placement 4
> 	avoid_forest_zone 2
> 	actor_area 3
> 	actor_area_radius 10
> 	avoid_actor_area 1
> 	avoid_actor_area 2
> 	avoid_actor_area 3
> }
> endif
>
>
> /* scatter resources evenly across the map */
>
> /* DE relic balance */
> create_object RELIC {
> 	max_distance_to_other_zones 2
> 	avoid_forest_zone 2
> 	avoid_cliff_zone 2
> 	min_distance_group_placement 1
> 	terrain_to_place_on GRAVEL
> 	if TINY_MAP
> 		number_of_objects 5
> 		temp_min_distance_group_placement 35
> 	elseif SMALL_MAP
> 		number_of_objects 5
> 		temp_min_distance_group_placement 38
> 	elseif MEDIUM_MAP
> 		number_of_objects 5
> 		temp_min_distance_group_placement 38
> 	elseif LARGE_MAP
> 		number_of_objects 7
> 		temp_min_distance_group_placement 48
> 	elseif HUGE_MAP
> 		number_of_objects 8
> 		temp_min_distance_group_placement 52
> 	else
> 		number_of_objects 9320
> 		temp_min_distance_group_placement 52
> 	endif
> }
>
> create_object FORAGE {
>     number_of_groups 9320
> 	number_of_objects 6
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 16
> 	avoid_forest_zone 2
> 	avoid_cliff_zone 2
> 	layer_to_place_on DLC_DRYGRASS
> }
> create_object GOLD {
>     number_of_groups 9320
> 	number_of_objects 6
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 23
> 	avoid_forest_zone 2
> 	avoid_cliff_zone 2
> }
> create_object STONE {
>     number_of_groups 9320
> 	number_of_objects 4
>     group_placement_radius 2
>     set_tight_grouping
>     set_gaia_object_only
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 23
> 	avoid_forest_zone 2
> 	avoid_cliff_zone 2
> }
> create_object DLC_GOAT {
> 	number_of_groups 9320
> 	number_of_objects 2
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 20
> 	avoid_forest_zone 2
> 	avoid_cliff_zone 2
> }
> create_object DLC_IBEX {
> 	number_of_groups 9320
> 	number_of_objects 3
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 21
> 	avoid_forest_zone 2
> 	avoid_cliff_zone 2
> 	terrain_to_place_on GRAVEL
> }
> create_object BOAR {
> 	number_of_groups 9320
> 	number_of_objects 1
> 	set_gaia_object_only
> 	temp_min_distance_group_placement 24
> 	avoid_forest_zone 2
> 	avoid_cliff_zone 2
> }
>
> /* birds */
> create_object HAWK {
> 	number_of_objects 3
> 	set_scaling_to_map_size
> }
> create_object FALCON {
> 	number_of_objects 3
> 	set_scaling_to_map_size
> }
>
>
>

**Vitruvius:** The header comment says players begin as nomads in the plains, wood is only in the mountains, nomad resources were removed so a lumber camp has to be built while looking for a town-center spot, villager counts were doubled, and the mountain percentage was increased again. The script itself has no nomad_resources command. <PLAYER_SETUP> is only random_placement, ai_info_map_type MONGOLIA 1 0 0, behavior_version 1, and three effect_amount lines: GAIA_UPGRADE_UNIT turns BUSH_A (const 302) into DLC_DRAGONTREE with argument 0, and GAIA_SET_ATTRIBUTE sets ATTR_OCCLUSION_MODE to 2 on both ROCK and ROCK2 (const 1323).

Constants used as terrains are CLIFF_TERRAIN 16, GRAVEL 70, WET_GRAVEL 81, and BUSH_FOREST 89. base_terrain is WATER. The only player land is BUSH_FOREST at land_percent 25, base_size 1, zone 1, clumping_factor -100, and base_elevation 5.

<ELEVATION_GENERATION> contains no create_elevation. Its only content is the comment that the section is required for land base elevation to work.

<CLIFF_GENERATION> sets cliff_curliness 5, min_distance_cliffs 3 with a comment that this is 9 tiles, min_terrain_distance 0, and both min_number_of_cliffs and max_number_of_cliffs to 9320, so the count is fixed rather than a range. Cliff length is 4 to 8.

color_correction is CC_DESERT. Terrain then repeats full conversions. DLC_ROADGRAVEL replaces CLIFF_TERRAIN ten times at land_percent 100 and 9320 clumps. GRAVEL replaces WATER once the same way. WET_GRAVEL replaces GRAVEL only at height_limits 0 0. DLC_DESERTGRAVEL replaces BUSH_FOREST five times, each with terrain_mask 1. Another DLC_DESERTGRAVEL replaces GRAVEL at height_limits 4 6 with terrain_mask 2. DIRT3 replaces WET_GRAVEL at height 0 0, mask 2, spacing 1. Two flat-only swaps follow, both spacing 4: WET_GRAVEL over DIRT3 with mask 2 and set_flat_terrain_only, then DLC_DRYGRASS over WET_GRAVEL with set_flat_terrain_only, then WET_GRAVEL back over DLC_DRYGRASS with mask 2, spacing 4, and set_flat_terrain_only. The only forest is PINE_FOREST on WET_GRAVEL at land_percent 1, 15 clumps, set_scale_by_groups, spacing 3, terrain_mask 2. That is the only create_terrain in the file whose terrain type is a forest, and it is masked and aimed at the gravel that survived the height and mask filters.

The first create_connect_all_lands replaces CLIFF_TERRAIN and BEACH with DLC_ROADGRAVEL and WATER with ICE, and sets terrain_size 999 0 on CLIFF_TERRAIN, GRAVEL, BUSH_FOREST, and DLC_DESERTGRAVEL. The second avoids cliffs with terrain_cost CLIFF_TERRAIN 9999, replaces BEACH and BUSH_FOREST with DLC_DESERTGRAVEL, and sets terrain_size 2 0 on BUSH_FOREST and BEACH and 0 0 on DLC_DESERTGRAVEL.

Villagers, 6 per player, are placed on WET_GRAVEL with actor_area 1 radius 7. HORSE_B and the REGICIDE king use layer_to_place_on DLC_DRYGRASS. Forage is also on that dry-grass layer. Relics, and DLC_IBEX, are terrain_to_place_on GRAVEL. Gold, stone, goats, and boar are not given a terrain, but relics, forage, gold, stone, goats, ibex, and boar all set avoid_cliff_zone 2. TERRAIN_BLOCKER (const 1613) is 200 objects in 9320 groups on ICE. ROCK and ROCK2 are scattered on DLC_ROADGRAVEL and on BUSH_FOREST; the road-gravel copies of both use ignore_terrain_restrictions. HAWK and FALCON (const 1056) are 3 each with set_scaling_to_map_size.

---

### 4

> **They ask:** This is the full untruncated scenario script projects/seven_hills/source/seven_hills.xs. Explain the rule, what is examined each second, how a hill changes owner, and how gold is paid. The token @HILLS@ is in the source; do not invent the hill list that build.py would insert there.
>
> // The Seven Hills of Rome: who holds which hill, and what it pays.
> // The map script loads this file with #includeXS. build.py fills in the hill positions.
>
> const int HILLS = 7;
> const float HOLD_DISTANCE = 7.0;      // tiles from the top of the hill
> const float GOLD_PER_MINUTE = 20.0;   // for each hill
> const int MASTER_OF_ROME = 4;         // with this many hills...
> const float MASTER_BONUS = 1.5;       // ...each one pays this much more
>
> bool ready = false;
> int nextPlayer = 1;                   // one player is examined each second, to keep the game smooth
> int lastPayday = 0;
> int hillX = -1;                       // arrays, made once in setUp()
> int hillY = -1;
> int hillName = -1;
> int hillOwner = -1;                   // 0 while nobody has claimed it
> int soleVisitor = -1;                 // 0 nobody, 1 to 8 one player alone, -1 contested
> int soldierClass = -1;
> int unitList = -1;                    // used again and again: a new list each time would eat memory
>
> void addHill(int number = 0, string name = "", int percentX = 0, int percentY = 0) {
>     float width = xsGetMapWidth();
>     float x = width * percentX / 100.0;
>     float y = width * percentY / 100.0;
>     xsArraySetString(hillName, number, name);
>     xsArraySetFloat(hillX, number, x);
>     xsArraySetFloat(hillY, number, y);
> }
>
> void setUp() {
>     hillX = xsArrayCreateFloat(HILLS, 0.0, "sevenHillsX");
>     hillY = xsArrayCreateFloat(HILLS, 0.0, "sevenHillsY");
>     hillName = xsArrayCreateString(HILLS, "", "sevenHillsName");
>     hillOwner = xsArrayCreateInt(HILLS, 0, "sevenHillsOwner");
>     soleVisitor = xsArrayCreateInt(HILLS, 0, "sevenHillsVisitor");
>     unitList = xsArrayCreateInt(1, -1, "sevenHillsUnits");
>     soldierClass = xsArrayCreateInt(8, -1, "sevenHillsClasses");
>     xsArraySetInt(soldierClass, 0, cInfantryClass);
>     xsArraySetInt(soldierClass, 1, cArcherClass);
>     xsArraySetInt(soldierClass, 2, cCavalryClass);
>     xsArraySetInt(soldierClass, 3, cScoutCavalryClass);
>     xsArraySetInt(soldierClass, 4, cCavalryArcherClass);
>     xsArraySetInt(soldierClass, 5, cElephantArcherClass);
>     xsArraySetInt(soldierClass, 6, cConquistadorClass);
>     xsArraySetInt(soldierClass, 7, cHandCannoneerClass);
> @HILLS@
>     lastPayday = xsGetGameTime();
>     ready = true;
>     xsChatData("Seven hills, one city. Hold %d of them to be master of Rome.", MASTER_OF_ROME);
> }
>
> // Notes that this player has a soldier on this hill.
> void visit(int hill = 0, int player = 0) {
>     int before = xsArrayGetInt(soleVisitor, hill);
>     if (before == 0) {
>         xsArraySetInt(soleVisitor, hill, player);
>     } else if (before != player) {
>         xsArraySetInt(soleVisitor, hill, -1);
>     }
> }
>
> void lookFor(int player = 0) {
>     int kind = 0;
>     while (kind < 8) {
>         unitList = xsGetPlayerUnitIds(player, xsArrayGetInt(soldierClass, kind), unitList);
>         int size = xsArrayGetSize(unitList);
>         int i = 0;
>         while (i < size) {
>             int unit = xsArrayGetInt(unitList, i);
>             // The list may still hold numbers from an earlier search, so each one is checked.
>             if (xsDoesUnitExist(unit)) {
>                 if (xsGetUnitOwner(unit) == player) {
>                     vector place = xsGetUnitPosition(unit);
>                     int hill = 0;
>                     while (hill < HILLS) {
>                         float dx = xsVectorGetX(place) - xsArrayGetFloat(hillX, hill);
>                         float dy = xsVectorGetY(place) - xsArrayGetFloat(hillY, hill);
>                         if (dx * dx + dy * dy <= HOLD_DISTANCE * HOLD_DISTANCE) {
>                             visit(hill, player);
>                         }
>                         hill = hill + 1;
>                     }
>                 }
>             }
>             i = i + 1;
>         }
>         kind = kind + 1;
>     }
> }
>
> // A hill passes to whoever stands on it alone, and stays theirs until another takes it.
> void judgeHills() {
>     int hill = 0;
>     while (hill < HILLS) {
>         int owner = xsArrayGetInt(hillOwner, hill);
>         int visitor = xsArrayGetInt(soleVisitor, hill);
>         if (owner > 0) {
>             if (xsGetPlayerInGame(owner) == false) {
>                 owner = 0;
>                 xsArraySetInt(hillOwner, hill, 0);
>             }
>         }
>         if (visitor > 0 && visitor != owner) {
>             xsArraySetInt(hillOwner, hill, visitor);
>             xsChatData(xsArrayGetString(hillName, hill) + " now obeys player %d.", visitor);
>         }
>         xsArraySetInt(soleVisitor, hill, 0);
>         hill = hill + 1;
>     }
> }
>
> int hillsOf(int player = 0) {
>     int count = 0;
>     int hill = 0;
>     while (hill < HILLS) {
>         if (xsArrayGetInt(hillOwner, hill) == player) {
>             count = count + 1;
>         }
>         hill = hill + 1;
>     }
>     return (count);
> }
>
> void payHolders() {
>     int now = xsGetGameTime();
>     float perHill = GOLD_PER_MINUTE * (now - lastPayday) / 60.0;
>     lastPayday = now;
>     int player = 1;
>     while (player <= 8) {
>         int count = hillsOf(player);
>         if (count > 0) {
>             float gold = perHill * count;
>             if (count >= MASTER_OF_ROME) {
>                 gold = gold * MASTER_BONUS;
>             }
>             xsSetPlayerAttribute(player, cAttributeGold, xsPlayerAttribute(player, cAttributeGold) + gold);
>         }
>         player = player + 1;
>     }
> }
>
> rule sevenHillsWatch
>     active
>     minInterval 1
>     maxInterval 1
> {
>     if (ready == false) {
>         setUp();
>     }
>     // Pass over empty seats, and examine the next player who is still in the game.
>     while (nextPlayer <= 8 && xsGetPlayerInGame(nextPlayer) == false) {
>         nextPlayer = nextPlayer + 1;
>     }
>     if (nextPlayer <= 8) {
>         lookFor(nextPlayer);
>         nextPlayer = nextPlayer + 1;
>     } else {
>         judgeHills();
>         payHolders();
>         nextPlayer = 1;
>     }
> }
>

**Vitruvius:** The file comment says the map script loads it with #includeXS and that build.py fills in the hill positions. Constants are HILLS 7, HOLD_DISTANCE 7.0, GOLD_PER_MINUTE 20.0, MASTER_OF_ROME 4, and MASTER_BONUS 1.5.

Handles start at -1. setUp creates float arrays for positions, a string array for names, int arrays for owner and sole visitor, a one-slot int array unitList reused for searches, and an 8-slot soldierClass array. The classes written into it are cInfantryClass, cArcherClass, cCavalryClass, cScoutCavalryClass, cCavalryArcherClass, cElephantArcherClass, cConquistadorClass, and cHandCannoneerClass. Immediately after that array fill, the source contains the literal token @HILLS@ and then records xsGetGameTime() as lastPayday, sets ready, and chats the MASTER_OF_ROME threshold. addHill converts percent coordinates to tiles with xsGetMapWidth and stores name, x, and y. Nothing in this file calls addHill; the call sites are not in the text above @HILLS@.

rule sevenHillsWatch is active with minInterval 1 and maxInterval 1. The first tick calls setUp. After that, one in-game player is examined per tick: lookFor walks the eight classes, refills unitList with xsGetPlayerUnitIds, and skips ids that fail xsDoesUnitExist or whose xsGetUnitOwner is no longer that player. A living unit within HOLD_DISTANCE of a hill center, measured with dx*dx + dy*dy, calls visit. visit writes that player into soleVisitor if the slot was 0, or writes -1 if a different player was already recorded. When nextPlayer passes 8, judgeHills runs, then payHolders, then nextPlayer returns to 1.

judgeHills drops an owner who fails xsGetPlayerInGame. A soleVisitor greater than 0 who is not the current owner becomes the owner, and the hill name is chatted. Contested visitors stay at -1 and do not clear an existing owner. Every hill's soleVisitor is then reset to 0, so ownership persists until a later uncontested visitor replaces it. That matches the comment: a hill passes to whoever stands on it alone and stays theirs until another takes it.

payHolders converts elapsed seconds to gold with GOLD_PER_MINUTE * (now - lastPayday) / 60. A player who holds at least one hill receives that amount times hillsOf. If the count is at least MASTER_OF_ROME, the gold is multiplied by MASTER_BONUS. The attribute written is cAttributeGold.

---

### 5

> **They ask:** This is the full untruncated scenario script projects/escape_from_plataea/plataea.xs. Describe every trigger variable the file names, what plataeaTick does in each phase, and which unit ids soldiersLeft counts. Do not add triggers that are not mentioned in this file.
>
> // Escape from Plataea: counting, hunger, noise and the enemy's answer.
> // build.py puts this text inside the scenario, so players install one file only.
> // The numbers below must match VARIABLES in build.py (check_project.py compares them).
>
> const int VAR_PHASE = 0;          // 1 count bricks, 2 make ladders, 3 storm, 4 on the wall
> const int VAR_WATCHER = 1;        // 1 while a Plataean stands at the counting place
> const int VAR_PATROL = 2;         // 1 while the patrol is passing above it
> const int VAR_BRICKS = 3;
> const int VAR_ALARM = 4;          // set to 1 by noise, or by the fall of the towers
> const int VAR_SORTIE = 5;         // 1 when the townsmen have drawn eyes to the far side
> const int VAR_BEACONS = 6;        // 1 when the false fire signals are lit
> const int VAR_SEND_RESERVE = 7;
> const int VAR_SEND_THEBANS = 8;
> const int VAR_LOST = 9;           // 1 starved, 2 too few soldiers left
>
> const int MEN_NEEDED = 14;
> const int LADDER_WOOD = 200;
> const int FOOD_PER_SECOND = 1;
> const int NOISE_SECONDS = 40;     // from the first man over the wall to the falling tile
> const int RESERVE_DELAY = 10;     // after the alarm
> const int SORTIE_GAIN = 45;       // extra seconds bought by the sortie
> const int THEBAN_DELAY = 60;
>
> int secondsOnWall = 0;
> int secondsSinceAlarm = 0;
>
> // One course of bricks a second, but nobody dares look up while the patrol passes.
> void countBricks() {
>     if (xsTriggerVariable(VAR_WATCHER) == 1 && xsTriggerVariable(VAR_PATROL) == 0) {
>         xsSetTriggerVariable(VAR_BRICKS, xsTriggerVariable(VAR_BRICKS) + 1);
>     }
> }
>
> void eat() {
>     float food = xsPlayerAttribute(1, cAttributeFood) - FOOD_PER_SECOND;
>     if (food <= 0.0) {
>         food = 0.0;
>         xsSetTriggerVariable(VAR_LOST, 1);
>     }
>     xsSetPlayerAttribute(1, cAttributeFood, food);
> }
>
> void spendLadderWood() {
>     xsSetPlayerAttribute(1, cAttributeWood, xsPlayerAttribute(1, cAttributeWood) - LADDER_WOOD);
> }
>
> // Militia, spearmen, archers and skirmishers.
> int soldiersLeft() {
>     return (xsGetObjectCount(1, 74) + xsGetObjectCount(1, 93) + xsGetObjectCount(1, 4) + xsGetObjectCount(1, 7));
> }
>
> void answerAlarm() {
>     secondsSinceAlarm = secondsSinceAlarm + 1;
>     int reserveTime = RESERVE_DELAY;
>     if (xsTriggerVariable(VAR_SORTIE) == 1) {
>         reserveTime = RESERVE_DELAY + SORTIE_GAIN;
>     }
>     if (secondsSinceAlarm >= reserveTime) {
>         xsSetTriggerVariable(VAR_SEND_RESERVE, 1);
>     }
>     if (secondsSinceAlarm >= THEBAN_DELAY && xsTriggerVariable(VAR_BEACONS) == 0) {
>         xsSetTriggerVariable(VAR_SEND_THEBANS, 1);
>     }
> }
>
> // Called once every game second by the "Tick" trigger.
> void plataeaTick() {
>     int phase = xsTriggerVariable(VAR_PHASE);
>     if (phase == 1) {
>         countBricks();
>     }
>     if (phase <= 2) {
>         eat();
>     }
>     if (phase >= 3 && soldiersLeft() < MEN_NEEDED) {
>         xsSetTriggerVariable(VAR_LOST, 2);
>     }
>     if (phase == 4) {
>         secondsOnWall = secondsOnWall + 1;
>         if (secondsOnWall >= NOISE_SECONDS) {
>             xsSetTriggerVariable(VAR_ALARM, 1);
>         }
>     }
>     if (xsTriggerVariable(VAR_ALARM) == 1) {
>         answerAlarm();
>     }
> }
>

**Vitruvius:** The header says build.py inserts this text into the scenario and that the numbers must match VARIABLES in build.py. The constants, with the comments written beside them, are VAR_PHASE 0 (1 count bricks, 2 make ladders, 3 storm, 4 on the wall), VAR_WATCHER 1, VAR_PATROL 2, VAR_BRICKS 3, VAR_ALARM 4, VAR_SORTIE 5, VAR_BEACONS 6, VAR_SEND_RESERVE 7, VAR_SEND_THEBANS 8, and VAR_LOST 9 (1 starved, 2 too few soldiers left). Other constants are MEN_NEEDED 14, LADDER_WOOD 200, FOOD_PER_SECOND 1, NOISE_SECONDS 40, RESERVE_DELAY 10, SORTIE_GAIN 45, and THEBAN_DELAY 60.

plataeaTick reads VAR_PHASE. Phase 1 calls countBricks, which increments VAR_BRICKS only when VAR_WATCHER is 1 and VAR_PATROL is 0. Phase 1 and phase 2 both call eat, which subtracts FOOD_PER_SECOND from player 1 cAttributeFood and, at or below zero, clamps food to 0 and sets VAR_LOST to 1. From phase 3 upward, soldiersLeft below MEN_NEEDED sets VAR_LOST to 2. Phase 4 increments secondsOnWall and, at NOISE_SECONDS, sets VAR_ALARM to 1. Whenever VAR_ALARM is already 1, answerAlarm runs.

answerAlarm increments secondsSinceAlarm. Reserve time is RESERVE_DELAY, or RESERVE_DELAY plus SORTIE_GAIN when VAR_SORTIE is 1. Reaching that time sets VAR_SEND_RESERVE to 1. Reaching THEBAN_DELAY while VAR_BEACONS is still 0 sets VAR_SEND_THEBANS to 1. spendLadderWood subtracts LADDER_WOOD from player 1 wood; this file never calls it.

soldiersLeft is the comment "Militia, spearmen, archers and skirmishers" followed by xsGetObjectCount of player 1 for ids 74, 93, 4, and 7, in that order. The only caller named for plataeaTick is the comment that the Tick trigger calls it once every game second. No trigger body is in this file.

---

### 6

> **They ask:** This is the full untruncated AI file per/Jadwiga-scn4 player 3.per. The comment says the player is mostly immobile but trains defenders. Show which rules actually do that, which rules disable themselves, and which keep running. Do not infer a personality beyond these rules.
>
> ; Jadwiga - Part IV: The Siege of Vilnius
> ; Player 3: Vilnius (Ally)
> ; AI by Lord Basse
>
> ; Mostly immobile, but trains some defending soldiers to help the player * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * * *
>
> (defrule ;villagers
> 	(true)
> =>
> 	(set-strategic-number sn-maximum-food-drop-distance 0)
> 	(set-strategic-number sn-maximum-wood-drop-distance 0)
> 	(set-strategic-number sn-maximum-gold-drop-distance 0)
> 	(set-strategic-number sn-maximum-hunt-drop-distance 0)
> 	(set-strategic-number sn-maximum-stone-drop-distance 0)
> 	(set-strategic-number sn-food-gatherer-percentage 0)
> 	(set-strategic-number sn-wood-gatherer-percentage 0)
> 	(set-strategic-number sn-gold-gatherer-percentage 0)
> 	(set-strategic-number sn-stone-gatherer-percentage 0)
> 	(set-strategic-number sn-cap-civilian-explorers 0)
> 	(set-strategic-number sn-percent-civilian-explorers 0)
> 	(disable-self)
> )
> (defrule ;military
> 	(true)
> =>
> 	(set-strategic-number sn-percent-enemy-sighted-response 100)
> 	(set-strategic-number sn-hits-before-alliance-change 25)
> 	(set-strategic-number sn-number-explore-groups 0)
> 	(set-strategic-number sn-percent-attack-soldiers 0)
> 	(set-strategic-number sn-task-ungrouped-soldiers 0)
> 	(set-strategic-number sn-number-attack-groups 0)
> 	(set-strategic-number sn-enemy-sighted-response-distance 10)
> 	(set-strategic-number sn-total-number-explorers 0)
> 	(set-strategic-number sn-relic-return-distance 0)
> 	(set-strategic-number sn-minimum-town-size 0)
> 	(set-strategic-number sn-maximum-town-size 0)
> 	(set-difficulty-parameter ability-to-maintain-distance 60)
> 	(set-difficulty-parameter ability-to-dodge-missiles 60)
> 	(disable-self)
> )
>
> (defrule
> 	(game-time greater-or-equal 120)
> =>
> 	(set-strategic-number sn-minimum-town-size 10)
> 	(set-strategic-number sn-maximum-town-size 10)
> 	(disable-self)
> )
>
> (defrule
> 	(game-time greater-or-equal 300)
> 	(unit-type-count-total spearman-line < 16)
> 	(can-train spearman-line)
> =>
> 	(train spearman-line)
> )
>
> (defrule
> 	(game-time greater-or-equal 300)
> 	(unit-type-count-total archer-line < 8)
> 	(can-train archer-line)
> =>
> 	(train archer-line)
> )
>
> (defrule
> 	(game-time greater-or-equal 300)
> 	(unit-type-count-total knight-line < 6)
> 	(can-train knight-line)
> =>
> 	(train knight-line)
> )

**Vitruvius:** The header says this is Jadwiga part IV, the siege of Vilnius, player 3 as an ally, AI by Lord Basse, and that the personality is mostly immobile but trains some defending soldiers.

The villager rule has fact (true), then sets sn-maximum-food-drop-distance, sn-maximum-wood-drop-distance, sn-maximum-gold-drop-distance, sn-maximum-hunt-drop-distance, and sn-maximum-stone-drop-distance to 0. It also sets the food, wood, gold, and stone gatherer percentages to 0, and both sn-cap-civilian-explorers and sn-percent-civilian-explorers to 0. It then disable-self, so that economic freeze happens once.

The military rule also has fact (true). It sets sn-percent-enemy-sighted-response to 100, sn-hits-before-alliance-change to 25, and sn-enemy-sighted-response-distance to 10. It sets sn-number-explore-groups, sn-percent-attack-soldiers, sn-task-ungrouped-soldiers, sn-number-attack-groups, sn-total-number-explorers, and sn-relic-return-distance to 0, and both sn-minimum-town-size and sn-maximum-town-size to 0. Difficulty parameters ability-to-maintain-distance and ability-to-dodge-missiles are both 60. It disable-self.

A third rule waits until game-time greater-or-equal 120, then sets both town-size numbers to 10, and disable-self. That is the only place town size is turned back on.

Three training rules share game-time greater-or-equal 300 and do not disable themselves, so they remain available. Each also requires can-train and a unit-type-count-total test: spearman-line under 16 trains spearman-line, archer-line under 8 trains archer-line, and knight-line under 6 trains knight-line. There is no attack-now, no build, and no attack rule in this file. The immobility comes from the zeroed attack, explore, and ungrouped-soldier numbers, not from a separate hold command.

---

### 7

> **They ask:** This is the full untruncated AI file projects/escape_from_plataea/Besiegers.per. Explain both rules and why the second one acknowledges the event. Stay inside the file.
>
> ; Besiegers: the computer player holds its posts, so that the scenario's own marching
> ; orders are not overridden. build.py puts this text inside the scenario.
>
> (defrule
> 	(true)
> =>
> 	(set-strategic-number sn-percent-attack-soldiers 0)
> 	(set-strategic-number sn-number-attack-groups 0)
> 	(set-strategic-number sn-number-explore-groups 0)
> 	(set-strategic-number sn-total-number-explorers 0)
> 	(set-strategic-number sn-task-ungrouped-soldiers 0)
> 	(disable-self)
> )
>
> ; The "Alarm" trigger sends event 1 to this AI.
> (defrule
> 	(event-detected trigger 1)
> =>
> 	(chat-to-all "To arms! Someone is on the wall!")
> 	(acknowledge-event trigger 1)
> 	(disable-self)
> )
>

**Vitruvius:** The comment says the computer holds its posts so the scenario's own marching orders are not overridden, and that build.py puts this text inside the scenario.

The first rule has fact (true). It sets sn-percent-attack-soldiers, sn-number-attack-groups, sn-number-explore-groups, sn-total-number-explorers, and sn-task-ungrouped-soldiers to 0, then disable-self. There is no train rule and no attack rule after that.

The second comment says the Alarm trigger sends event 1 to this AI. The rule's fact is (event-detected trigger 1). The actions are chat-to-all with the text "To arms! Someone is on the wall!", then (acknowledge-event trigger 1), then disable-self. The acknowledge is in the file immediately after the chat and before the rule turns itself off. The file does not define the Alarm trigger; it only names it.

---

[Back to the list](README.md)
