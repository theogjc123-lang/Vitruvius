# The first map from the workshop: the crossing of the Rubicon

**The wish:** Two great islands with a shallow ford between them, and rich gold in the middle. Make it feel like the crossing of the Rubicon.

## The plan

- **Players:** grouped by team, one team on each island
- **Lands:** grass everywhere; one land of 45 percent for each player; a ford of shallows as land 11 in the middle
- **Heights:** six gentle hills that look down on the river, of up to 3 steps
- **Forests:** woods of 10 percent in 10 clumps on both banks, then small groves by the water
- **Ground:** patches of dirt where armies have marched, and shallows
- **Roads and fords:** a road from every town to the others, with shallows where it meets the river
- **Town:** one Town Center, villagers, a scout and 4 sheep
- **Near resources:** 6 berries, 7 gold, 5 stone, 2 boars and 3 deer
- **Far resources:** a rich mine of 10 gold at the ford on land 11, two gold mines for each player on the banks, and 5 relics
- **Wild things:** fish in the river, a few wolves, hawks and reeds

## What the script holds

- lines: 231
- lands: 2
- kinds of ground: 4
- hills: 1
- connections: 1
- objects: 15
- parts with two versions: 0

## What happened on the way

- Heights: the checker took out `elevation 3`.
- Wild things: the checker took out create_object REED {...}.

## What the checker still finds

- Nothing. It reads names, places and a little sense; only the game shows whether the map works and whether it is fun.

Built by Vitruvius-Tertius. **Not tested in the game, and not a pattern for lessons.** The lands and the far resources were written a second time, after our checker learned to refuse a ford as large as the whole map.

## The script

```rms
/* Two great islands with a shallow ford between them, and rich gold in the middle. Make it feel like the crossing of the Rubicon.
   Wish: Two great islands with a shallow ford between them, and rich gold in the middle. Make it feel like the crossing of the Rubicon.
   Built in parts by Vitruvius, checked by a program and not yet by the game. */

<PLAYER_SETUP>

/* ===== Players ===== */
grouped_by_team

<LAND_GENERATION>

/* ===== Lands ===== */
/* one land for every player */
base_terrain WATER
create_player_lands 
{
terrain_type GRASS
land_percent 45
base_size 14
left_border 6
right_border 6
top_border 6
bottom_border 6
set_zone_by_team
other_zone_avoidance_distance 22
}

/* the ford of shallows */
create_land
{
terrain_type SHALLOW
land_percent 5
land_id 11
land_position 50 50
}

<ELEVATION_GENERATION>

/* ===== Heights ===== */
/* hills behind the towns */
create_elevation        6
{
  base_terrain 			GRASS
  number_of_clumps 		1
  spacing 			10
  set_scale_by_size
}

<TERRAIN_GENERATION>

/* ===== Forests ===== */
/* the great wood */
create_terrain FOREST {
	base_terrain GRASS
	land_percent 10
	number_of_clumps 10
	set_scale_by_groups
	spacing_to_other_terrain_types 2
}

/* the small groves */
create_terrain FOREST {
	base_terrain GRASS
	land_percent 3
	number_of_clumps 10
	set_scale_by_groups
	spacing_to_other_terrain_types 1
}

/* ===== Ground ===== */
/* bare earth */
create_terrain DIRT {
	base_terrain GRASS
	land_percent 10
	number_of_clumps 30
	set_scale_by_groups
	terrain_mask 1
}
/* shallows */
create_terrain SHALLOW {
	base_terrain GRASS
	land_percent 2
	number_of_clumps 5
	terrain_mask 1
	spacing_to_other_terrain_types 2
	set_scale_by_groups
}

<CONNECTION_GENERATION>

/* ===== Roads and fords ===== */
/* the way between the towns */
create_connect_teams_lands
{
replace_terrain FOREST ROAD2
replace_terrain WATER SHALLOW
terrain_cost FOREST 2
terrain_cost WATER 7
terrain_cost GRASS 3
terrain_size WATER 1 0
terrain_size GRASS 1 0
terrain_size FOREST 1 0
}

<OBJECTS_GENERATION>

/* ===== Town ===== */
/* the Town Center */
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}

/* villagers */
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}

/* a scout */
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}

/* 4 sheep near the town */
create_object SHEEP {
  set_gaia_object_only
  number_of_objects 4
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 12
}

/* ===== Near resources ===== */
/* berries by the town */
create_object FORAGE {
  number_of_objects 6
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 10
  max_distance_to_players 12
}
/* gold by the town */
create_object GOLD {
  number_of_objects 7
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 11
  max_distance_to_players 14
}
/* stone by the town */
create_object STONE {
  number_of_objects 5
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 13
  max_distance_to_players 17
}
/* boar by the town */
create_object BOAR {
  number_of_objects 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 9
  max_distance_to_players 12
}
/* deer by the town */
create_object DEER {
  number_of_objects 3
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 24
}

/* ===== Far resources ===== */
/* gold worth fighting for */
create_object GOLD {
  number_of_objects 10
  number_of_groups 2
  set_tight_grouping
  place_on_specific_land_id 11
  set_gaia_object_only
  min_distance_to_players 10
  temp_min_distance_group_placement 6
}

/* stone worth fighting for */
create_object STONE {
  number_of_objects 5
  number_of_groups 1
  set_tight_grouping
  place_on_specific_land_id 11
  set_gaia_object_only
  min_distance_to_players 10
  temp_min_distance_group_placement 6
}

/* relics worth fighting for */
create_object RELIC {
  number_of_objects 5
  min_distance_group_placement 1
  temp_min_distance_group_placement 20
  terrain_to_place_on SHALLOW
}

/* ===== Wild things ===== */
/* wolves */
create_object WOLF {
	number_of_objects 3
	set_scaling_to_map_size
}

/* hawks */
create_object HAWK {
	number_of_objects 1
	set_scaling_to_map_size
}

/* fish */
create_object FISH {
	terrain_to_place_on SHALLOW
	set_place_for_every_player
	min_distance_to_players 6
	max_distance_to_players 6
	set_circular_placement
	force_placement
}

```
