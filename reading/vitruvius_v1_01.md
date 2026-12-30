# Facts: units, technologies, terrain, commands, page 1 of 7

### 1

> **They ask:** How do I use `random_placement` in a random map script?

**Vitruvius:** `random_placement` goes in `<PLAYER_SETUP>`, as a command of its own. It takes no arguments. Game versions: All. Do not combine it with: grouped_by_team.

---

### 2

> **They ask:** Where does `grouped_by_team` belong in an .rms file, and what does it take?

**Vitruvius:** `grouped_by_team` goes in `<PLAYER_SETUP>`, as a command of its own. It takes no arguments. Game versions: UP/HD/DE. Do not combine it with: random_placement. Requires: Team Together box ticked in the lobby (on by default).

---

### 3

> **They ask:** Explain the syntax of `direct_placement` for map scripting.

**Vitruvius:** `direct_placement` goes in `<PLAYER_SETUP>`, as a command of its own. It takes no arguments. Game versions: UP/DE.

---

### 4

> **They ask:** how does nomad_resources work

**Vitruvius:** `nomad_resources` goes in `<PLAYER_SETUP>`, as a command of its own. It takes no arguments. Game versions: UP/HD/DE.

---

### 5

> **They ask:** where do i put force_nomad_treaty?? the game ignores it

**Vitruvius:** `force_nomad_treaty` goes in `<PLAYER_SETUP>`, as a command of its own. It takes no arguments. Game versions: DE only.

---

### 6

> **They ask:** whats behavior_version and how many numbers does it need

**Vitruvius:** `behavior_version` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 1 argument: a whole number. Game versions: DE only.

---

### 7

> **They ask:** Someone's map uses `override_map_size`. What does it expect, and where does it go?

**Vitruvius:** `override_map_size` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 1 argument: a whole number. Game versions: DE only.

---

### 8

> **They ask:** How do I use `set_gaia_civilization` in a random map script?

**Vitruvius:** `set_gaia_civilization` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 1 argument: a whole number. Game versions: DE only.

---

### 9

> **They ask:** Where does `ai_info_map_type` belong in an .rms file, and what does it take?

**Vitruvius:** `ai_info_map_type` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 4 arguments: a constant name, then a whole number, then a whole number, then a whole number. Game versions: All.

---

### 10

> **They ask:** Explain the syntax of `effect_amount` for map scripting.

**Vitruvius:** `effect_amount` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 4 arguments: a constant name, then a constant name, then a constant name, then a number that may have decimals. Game versions: UP/DE.

---

### 11

> **They ask:** how does effect_percent work

**Vitruvius:** `effect_percent` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 4 arguments: a constant name, then a constant name, then a constant name, then a number that may have decimals. Game versions: UP/DE.

---

### 12

> **They ask:** where do i put guard_state?? the game ignores it

**Vitruvius:** `guard_state` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 4 arguments: a constant name, then a constant name, then a number that may have decimals, then a whole number. Game versions: UP/DE.

---

### 13

> **They ask:** whats terrain_state and how many numbers does it need

**Vitruvius:** `terrain_state` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 4 arguments: a whole number, then a whole number, then a whole number, then a whole number. Game versions: UP only.

---

### 14

> **They ask:** Someone's map uses `weather_type`. What does it expect, and where does it go?

**Vitruvius:** `weather_type` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 4 arguments: a whole number, then a whole number, then a whole number, then a whole number. Game versions: UP only.

---

### 15

> **They ask:** How do I use `water_definition` in a random map script?

**Vitruvius:** `water_definition` goes in `<PLAYER_SETUP>`, as a command of its own. It takes 1 argument: a whole number. Game versions: DE only.

---

### 16

> **They ask:** Where does `base_terrain` in <LAND_GENERATION> belong in an .rms file, and what does it take?

**Vitruvius:** `base_terrain` goes in `<LAND_GENERATION>`, as a command of its own. It takes 1 argument: a constant name. Game versions: All.

---

### 17

> **They ask:** Explain the syntax of `base_terrain` in <ELEVATION_GENERATION> for map scripting.

**Vitruvius:** `base_terrain` goes in `<ELEVATION_GENERATION>`, inside a `create_elevation` block. It takes 1 argument: a constant name. Game versions: All.

---

### 18

> **They ask:** how does base_terrain in <TERRAIN_GENERATION> work

**Vitruvius:** `base_terrain` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a constant name. Game versions: All.

---

### 19

> **They ask:** where do i put base_layer in <LAND_GENERATION>?? the game ignores it

**Vitruvius:** `base_layer` goes in `<LAND_GENERATION>`, as a command of its own. It takes 1 argument: a constant name. Game versions: DE only.

---

### 20

> **They ask:** whats base_layer in <ELEVATION_GENERATION> and how many numbers does it need

**Vitruvius:** `base_layer` goes in `<ELEVATION_GENERATION>`, inside a `create_elevation` block. It takes 1 argument: a constant name. Game versions: DE only.

---

### 21

> **They ask:** Someone's map uses `base_layer` in <TERRAIN_GENERATION>. What does it expect, and where does it go?

**Vitruvius:** `base_layer` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a constant name. Game versions: DE only.

---

### 22

> **They ask:** How do I use `enable_waves` in a random map script?

**Vitruvius:** `enable_waves` goes in `<LAND_GENERATION>`, as a command of its own. It takes 1 argument: a whole number. Game versions: DE only.

---

### 23

> **They ask:** Where does `create_player_lands` belong in an .rms file, and what does it take?

**Vitruvius:** `create_player_lands` goes in `<LAND_GENERATION>`, as a command of its own. It takes no arguments. Game versions: All.

---

### 24

> **They ask:** Explain the syntax of `create_land` for map scripting.

**Vitruvius:** `create_land` goes in `<LAND_GENERATION>`, as a command of its own. It takes no arguments. Game versions: All.

---

### 25

> **They ask:** how does terrain_type work

**Vitruvius:** `terrain_type` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a constant name. Game versions: All.

---

### 26

> **They ask:** where do i put land_percent in <LAND_GENERATION>?? the game ignores it

**Vitruvius:** `land_percent` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a percentage. Game versions: All. Do not combine it with: number_of_tiles.

---

### 27

> **They ask:** whats land_percent in <TERRAIN_GENERATION> and how many numbers does it need

**Vitruvius:** `land_percent` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a percentage. Game versions: All. Do not combine it with: number_of_tiles.

---

### 28

> **They ask:** Someone's map uses `number_of_tiles` in <LAND_GENERATION>. What does it expect, and where does it go?

**Vitruvius:** `number_of_tiles` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: All. Do not combine it with: land_percent.

---

### 29

> **They ask:** How do I use `number_of_tiles` in <ELEVATION_GENERATION> in a random map script?

**Vitruvius:** `number_of_tiles` goes in `<ELEVATION_GENERATION>`, inside a `create_elevation` block. It takes 1 argument: a whole number. Game versions: All.

---

### 30

> **They ask:** Where does `number_of_tiles` in <TERRAIN_GENERATION> belong in an .rms file, and what does it take?

**Vitruvius:** `number_of_tiles` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a whole number. Game versions: All. Do not combine it with: land_percent.

---

### 31

> **They ask:** Explain the syntax of `base_size` for map scripting.

**Vitruvius:** `base_size` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: All.

---

### 32

> **They ask:** how does set_circular_base work

**Vitruvius:** `set_circular_base` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes no arguments. Game versions: DE only.

---

### 33

> **They ask:** where do i put generate_mode?? the game ignores it

**Vitruvius:** `generate_mode` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: DE only.

---

### 34

> **They ask:** whats land_position and how many numbers does it need

**Vitruvius:** `land_position` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 2 arguments: a percentage, then a percentage. Game versions: All.

---

### 35

> **They ask:** Someone's map uses `circle_radius`. What does it expect, and where does it go?

**Vitruvius:** `circle_radius` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 2 arguments: a percentage, then a percentage. The last argument may be left out. Game versions: DE only.

---

### 36

> **They ask:** How do I use `left_border` in a random map script?

**Vitruvius:** `left_border` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a percentage. Game versions: All.

---

### 37

> **They ask:** Where does `right_border` belong in an .rms file, and what does it take?

**Vitruvius:** `right_border` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a percentage. Game versions: All.

---

### 38

> **They ask:** Explain the syntax of `top_border` for map scripting.

**Vitruvius:** `top_border` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a percentage. Game versions: All.

---

### 39

> **They ask:** how does bottom_border work

**Vitruvius:** `bottom_border` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a percentage. Game versions: All.

---

### 40

> **They ask:** where do i put border_fuzziness?? the game ignores it

**Vitruvius:** `border_fuzziness` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a percentage. Game versions: All.

---

### 41

> **They ask:** whats clumping_factor in <LAND_GENERATION> and how many numbers does it need

**Vitruvius:** `clumping_factor` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: All.

---

### 42

> **They ask:** Someone's map uses `clumping_factor` in <TERRAIN_GENERATION>. What does it expect, and where does it go?

**Vitruvius:** `clumping_factor` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a whole number. Game versions: All.

---

### 43

> **They ask:** How do I use `land_conformity` in a random map script?

**Vitruvius:** `land_conformity` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a percentage. Game versions: DE only.

---

### 44

> **They ask:** Where does `base_elevation` belong in an .rms file, and what does it take?

**Vitruvius:** `base_elevation` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: UP/HD/DE. Requires: <ELEVATION_GENERATION> section (can be empty).

---

### 45

> **They ask:** Explain the syntax of `assign_to_player` for map scripting.

**Vitruvius:** `assign_to_player` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: All. Do not combine it with: assign_to.

---

### 46

> **They ask:** how does assign_to work

**Vitruvius:** `assign_to` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 4 arguments: a constant name, then a whole number, then a whole number, then a whole number. Game versions: UP/DE. Do not combine it with: assign_to_player.

---

### 47

> **They ask:** where do i put zone?? the game ignores it

**Vitruvius:** `zone` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: All. Do not combine it with: set_zone_by_team / set_zone_randomly.

---

### 48

> **They ask:** whats set_zone_by_team and how many numbers does it need

**Vitruvius:** `set_zone_by_team` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes no arguments. Game versions: All. Do not combine it with: zone / set_zone_randomly.

---

### 49

> **They ask:** Someone's map uses `set_zone_randomly`. What does it expect, and where does it go?

**Vitruvius:** `set_zone_randomly` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes no arguments. Game versions: All. Do not combine it with: zone / set_zone_by_team.

---

### 50

> **They ask:** How do I use `other_zone_avoidance_distance` in a random map script?

**Vitruvius:** `other_zone_avoidance_distance` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: All.

---

### 51

> **They ask:** Where does `min_placement_distance` belong in an .rms file, and what does it take?

**Vitruvius:** `min_placement_distance` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: All.

---

### 52

> **They ask:** Explain the syntax of `land_id` for map scripting.

**Vitruvius:** `land_id` goes in `<LAND_GENERATION>`, inside a `create_player_lands` or `create_land` block. It takes 1 argument: a whole number. Game versions: All.

---

### 53

> **They ask:** how does create_elevation work

**Vitruvius:** `create_elevation` goes in `<ELEVATION_GENERATION>`, as a command of its own. It takes 1 argument: a whole number. Game versions: All.

---

### 54

> **They ask:** where do i put number_of_clumps in <ELEVATION_GENERATION>?? the game ignores it

**Vitruvius:** `number_of_clumps` goes in `<ELEVATION_GENERATION>`, inside a `create_elevation` block. It takes 1 argument: a whole number. Game versions: All.

---

### 55

> **They ask:** whats number_of_clumps in <TERRAIN_GENERATION> and how many numbers does it need

**Vitruvius:** `number_of_clumps` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a whole number. Game versions: All.

---

### 56

> **They ask:** Someone's map uses `set_scale_by_size` in <ELEVATION_GENERATION>. What does it expect, and where does it go?

**Vitruvius:** `set_scale_by_size` goes in `<ELEVATION_GENERATION>`, inside a `create_elevation` block. It takes no arguments. Game versions: All. Do not combine it with: set_scale_by_groups.

---

### 57

> **They ask:** How do I use `set_scale_by_size` in <TERRAIN_GENERATION> in a random map script?

**Vitruvius:** `set_scale_by_size` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes no arguments. Game versions: All. Do not combine it with: set_scale_by_groups.

---

### 58

> **They ask:** Where does `set_scale_by_groups` in <ELEVATION_GENERATION> belong in an .rms file, and what does it take?

**Vitruvius:** `set_scale_by_groups` goes in `<ELEVATION_GENERATION>`, inside a `create_elevation` block. It takes no arguments. Game versions: All. Do not combine it with: set_scale_by_size.

---

### 59

> **They ask:** Explain the syntax of `set_scale_by_groups` in <TERRAIN_GENERATION> for map scripting.

**Vitruvius:** `set_scale_by_groups` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes no arguments. Game versions: All. Do not combine it with: set_scale_by_size.

---

### 60

> **They ask:** how does spacing work

**Vitruvius:** `spacing` goes in `<ELEVATION_GENERATION>`, inside a `create_elevation` block. It takes 1 argument: a whole number. Game versions: All.

---

### 61

> **They ask:** where do i put enable_balanced_elevation?? the game ignores it

**Vitruvius:** `enable_balanced_elevation` goes in `<ELEVATION_GENERATION>`, inside a `create_elevation` block. It takes no arguments. Game versions: DE only.

---

### 62

> **They ask:** whats cliff_type and how many numbers does it need

**Vitruvius:** `cliff_type` goes in `<CLIFF_GENERATION>`, as a command of its own. It takes 1 argument: a constant name. Game versions: DE only.

---

### 63

> **They ask:** Someone's map uses `min_number_of_cliffs`. What does it expect, and where does it go?

**Vitruvius:** `min_number_of_cliffs` goes in `<CLIFF_GENERATION>`, as a command of its own. It takes 1 argument: a whole number. Game versions: All.

---

### 64

> **They ask:** How do I use `max_number_of_cliffs` in a random map script?

**Vitruvius:** `max_number_of_cliffs` goes in `<CLIFF_GENERATION>`, as a command of its own. It takes 1 argument: a whole number. Game versions: All.

---

### 65

> **They ask:** Where does `min_length_of_cliff` belong in an .rms file, and what does it take?

**Vitruvius:** `min_length_of_cliff` goes in `<CLIFF_GENERATION>`, as a command of its own. It takes 1 argument: a whole number. Game versions: All.

---

### 66

> **They ask:** Explain the syntax of `max_length_of_cliff` for map scripting.

**Vitruvius:** `max_length_of_cliff` goes in `<CLIFF_GENERATION>`, as a command of its own. It takes 1 argument: a whole number. Game versions: All.

---

### 67

> **They ask:** how does cliff_curliness work

**Vitruvius:** `cliff_curliness` goes in `<CLIFF_GENERATION>`, as a command of its own. It takes 1 argument: a percentage. Game versions: All.

---

### 68

> **They ask:** where do i put min_distance_cliffs?? the game ignores it

**Vitruvius:** `min_distance_cliffs` goes in `<CLIFF_GENERATION>`, as a command of its own. It takes 1 argument: a whole number. Game versions: All.

---

### 69

> **They ask:** whats min_terrain_distance and how many numbers does it need

**Vitruvius:** `min_terrain_distance` goes in `<CLIFF_GENERATION>`, as a command of its own. It takes 1 argument: a whole number. Game versions: All.

---

### 70

> **They ask:** Someone's map uses `color_correction`. What does it expect, and where does it go?

**Vitruvius:** `color_correction` goes in `<TERRAIN_GENERATION>`, as a command of its own. It takes 1 argument: a constant name. Game versions: DE only.

---

### 71

> **They ask:** How do I use `create_terrain` in a random map script?

**Vitruvius:** `create_terrain` goes in `<TERRAIN_GENERATION>`, as a command of its own. It takes 1 argument: a constant name. Game versions: All.

---

### 72

> **They ask:** Where does `beach_terrain` belong in an .rms file, and what does it take?

**Vitruvius:** `beach_terrain` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a constant name. Game versions: DE only.

---

### 73

> **They ask:** Explain the syntax of `terrain_mask` for map scripting.

**Vitruvius:** `terrain_mask` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a whole number. Game versions: DE only.

---

### 74

> **They ask:** how does spacing_to_other_terrain_types work

**Vitruvius:** `spacing_to_other_terrain_types` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a whole number. Game versions: All.

---

### 75

> **They ask:** where do i put spacing_to_specific_terrain?? the game ignores it

**Vitruvius:** `spacing_to_specific_terrain` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 2 arguments: a constant name, then a whole number. Game versions: DE only.

---

### 76

> **They ask:** whats set_flat_terrain_only and how many numbers does it need

**Vitruvius:** `set_flat_terrain_only` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes no arguments. Game versions: All. Requires: spacing_to_other_terrain_types > 0.

---

### 77

> **They ask:** Someone's map uses `set_avoid_player_start_areas`. What does it expect, and where does it go?

**Vitruvius:** `set_avoid_player_start_areas` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 1 argument: a whole number. The last argument may be left out. Game versions: All.

---

### 78

> **They ask:** How do I use `height_limits` in a random map script?

**Vitruvius:** `height_limits` goes in `<TERRAIN_GENERATION>`, inside a `create_terrain` block. It takes 2 arguments: a whole number, then a whole number. Game versions: All.

---

### 79

> **They ask:** Where does `accumulate_connections` belong in an .rms file, and what does it take?

**Vitruvius:** `accumulate_connections` goes in `<CONNECTION_GENERATION>`, as a command of its own. It takes no arguments. Game versions: DE only.

---

### 80

> **They ask:** Explain the syntax of `create_connect_all_players_land` for map scripting.

**Vitruvius:** `create_connect_all_players_land` goes in `<CONNECTION_GENERATION>`, as a command of its own. It takes no arguments. Game versions: All.

---

### 81

> **They ask:** how does create_connect_teams_lands work

**Vitruvius:** `create_connect_teams_lands` goes in `<CONNECTION_GENERATION>`, as a command of its own. It takes no arguments. Game versions: All.

---

### 82

> **They ask:** where do i put create_connect_all_lands?? the game ignores it

**Vitruvius:** `create_connect_all_lands` goes in `<CONNECTION_GENERATION>`, as a command of its own. It takes no arguments. Game versions: All.

---

### 83

> **They ask:** whats create_connect_same_land_zones and how many numbers does it need

**Vitruvius:** `create_connect_same_land_zones` goes in `<CONNECTION_GENERATION>`, as a command of its own. It takes no arguments. Game versions: All.

---

### 84

> **They ask:** Someone's map uses `create_connect_land_zones`. What does it expect, and where does it go?

**Vitruvius:** `create_connect_land_zones` goes in `<CONNECTION_GENERATION>`, as a command of its own. It takes 2 arguments: a whole number, then a whole number. Game versions: DE only.

---

### 85

> **They ask:** How do I use `create_connect_to_nonplayer_land` in a random map script?

**Vitruvius:** `create_connect_to_nonplayer_land` goes in `<CONNECTION_GENERATION>`, as a command of its own. It takes no arguments. Game versions: DE only.

---

### 86

> **They ask:** Where does `default_terrain_replacement` belong in an .rms file, and what does it take?

**Vitruvius:** `default_terrain_replacement` goes in `<CONNECTION_GENERATION>`, inside a `create_connect_all_players_land` or `create_connect_teams_lands` or `create_connect_all_lands` or `create_connect_same_land_zones` or `create_connect_land_zones` or `create_connect_to_nonplayer_land` block. It takes 1 argument: a constant name. Game versions: All.

---

### 87

> **They ask:** Explain the syntax of `replace_terrain` for map scripting.

**Vitruvius:** `replace_terrain` goes in `<CONNECTION_GENERATION>`, inside a `create_connect_all_players_land` or `create_connect_teams_lands` or `create_connect_all_lands` or `create_connect_same_land_zones` or `create_connect_land_zones` or `create_connect_to_nonplayer_land` block. It takes 2 arguments: a constant name, then a constant name. Game versions: All.

---

### 88

> **They ask:** how does terrain_cost work

**Vitruvius:** `terrain_cost` goes in `<CONNECTION_GENERATION>`, inside a `create_connect_all_players_land` or `create_connect_teams_lands` or `create_connect_all_lands` or `create_connect_same_land_zones` or `create_connect_land_zones` or `create_connect_to_nonplayer_land` block. It takes 2 arguments: a constant name, then a number that may have decimals. Game versions: All.

---

### 89

> **They ask:** where do i put terrain_size?? the game ignores it

**Vitruvius:** `terrain_size` goes in `<CONNECTION_GENERATION>`, inside a `create_connect_all_players_land` or `create_connect_teams_lands` or `create_connect_all_lands` or `create_connect_same_land_zones` or `create_connect_land_zones` or `create_connect_to_nonplayer_land` block. It takes 3 arguments: a constant name, then a whole number, then a whole number. Game versions: All.

---

### 90

> **They ask:** whats create_actor_area and how many numbers does it need

**Vitruvius:** `create_actor_area` goes in `<OBJECTS_GENERATION>`, as a command of its own. It takes 4 arguments: a whole number, then a whole number, then a whole number, then a whole number. Game versions: DE only.

---

### 91

> **They ask:** Someone's map uses `create_object_group`. What does it expect, and where does it go?

**Vitruvius:** `create_object_group` goes in `<OBJECTS_GENERATION>`, as a command of its own. It takes 1 argument: a constant name. Game versions: DE only.

---

### 92

> **They ask:** How do I use `add_object` in a random map script?

**Vitruvius:** `add_object` goes in `<OBJECTS_GENERATION>`, inside a `create_object_group` block. It takes 2 arguments: a constant name, then a percentage. Game versions: DE only.

---

### 93

> **They ask:** Where does `create_object` belong in an .rms file, and what does it take?

**Vitruvius:** `create_object` goes in `<OBJECTS_GENERATION>`, as a command of its own. It takes 1 argument: a constant name. Game versions: All.

---

### 94

> **They ask:** Explain the syntax of `number_of_objects` for map scripting.

**Vitruvius:** `number_of_objects` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 95

> **They ask:** how does number_of_groups work

**Vitruvius:** `number_of_groups` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 96

> **They ask:** where do i put group_variance?? the game ignores it

**Vitruvius:** `group_variance` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 97

> **They ask:** whats group_placement_radius and how many numbers does it need

**Vitruvius:** `group_placement_radius` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 98

> **They ask:** Someone's map uses `set_tight_grouping`. What does it expect, and where does it go?

**Vitruvius:** `set_tight_grouping` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: All. Do not combine it with: set_loose_grouping.

---

### 99

> **They ask:** How do I use `set_loose_grouping` in a random map script?

**Vitruvius:** `set_loose_grouping` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: All. Do not combine it with: set_tight_grouping.

---

### 100

> **They ask:** Where does `min_connected_tiles` belong in an .rms file, and what does it take?

**Vitruvius:** `min_connected_tiles` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: DE only. Requires: objects being placed in groups.

---

### 101

> **They ask:** Explain the syntax of `resource_delta` for map scripting.

**Vitruvius:** `resource_delta` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: UP/DE.

---

### 102

> **They ask:** how does second_object work

**Vitruvius:** `second_object` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a constant name. Game versions: DE only.

---

### 103

> **They ask:** where do i put set_scaling_to_map_size?? the game ignores it

**Vitruvius:** `set_scaling_to_map_size` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: All. Do not combine it with: set_scaling_to_player_number.

---

### 104

> **They ask:** whats set_scaling_to_player_number and how many numbers does it need

**Vitruvius:** `set_scaling_to_player_number` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: All. Do not combine it with: set_scaling_to_map_size.

---

### 105

> **They ask:** Someone's map uses `set_place_for_every_player`. What does it expect, and where does it go?

**Vitruvius:** `set_place_for_every_player` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: All. Do not combine it with: place_on_specific_land_id.

---

### 106

> **They ask:** How do I use `place_on_specific_land_id` in a random map script?

**Vitruvius:** `place_on_specific_land_id` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All. Do not combine it with: set_place_for_every_player.

---

### 107

> **They ask:** Where does `avoid_other_land_zones` belong in an .rms file, and what does it take?

**Vitruvius:** `avoid_other_land_zones` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: DE only. Requires: set_place_for_every_player or place_on_specific_land_id.

---

### 108

> **They ask:** Explain the syntax of `generate_for_first_land_only` for map scripting.

**Vitruvius:** `generate_for_first_land_only` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Requires: set_place_for_every_player or place_on_specific_land_id.

---

### 109

> **They ask:** how does set_gaia_object_only work

**Vitruvius:** `set_gaia_object_only` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: All.

---

### 110

> **They ask:** where do i put set_gaia_unconvertible?? the game ignores it

**Vitruvius:** `set_gaia_unconvertible` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Do not combine it with: set_building_captureable. Requires: set_gaia_object_only.

---

### 111

> **They ask:** whats set_building_capturable and how many numbers does it need

**Vitruvius:** `set_building_capturable` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Do not combine it with: set_gaia_unconverible.

---

### 112

> **They ask:** Someone's map uses `make_indestructible`. What does it expect, and where does it go?

**Vitruvius:** `make_indestructible` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only.

---

### 113

> **They ask:** How do I use `min_distance_to_players` in a random map script?

**Vitruvius:** `min_distance_to_players` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 114

> **They ask:** Where does `max_distance_to_players` belong in an .rms file, and what does it take?

**Vitruvius:** `max_distance_to_players` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 115

> **They ask:** Explain the syntax of `set_circular_placement` for map scripting.

**Vitruvius:** `set_circular_placement` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only.

---

### 116

> **They ask:** how does terrain_to_place_on work

**Vitruvius:** `terrain_to_place_on` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a constant name. Game versions: All.

---

### 117

> **They ask:** where do i put layer_to_place_on?? the game ignores it

**Vitruvius:** `layer_to_place_on` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a constant name. Game versions: DE only.

---

### 118

> **They ask:** whats ignore_terrain_restrictions and how many numbers does it need

**Vitruvius:** `ignore_terrain_restrictions` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Requires: set_place_for_every_player or place_on_specific_land_id.

---

### 119

> **They ask:** Someone's map uses `max_distance_to_other_zones`. What does it expect, and where does it go?

**Vitruvius:** `max_distance_to_other_zones` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 120

> **They ask:** How do I use `place_on_forest_zone` in a random map script?

**Vitruvius:** `place_on_forest_zone` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Do not combine it with: avoid_forest_zone.

---

### 121

> **They ask:** Where does `avoid_forest_zone` belong in an .rms file, and what does it take?

**Vitruvius:** `avoid_forest_zone` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. The last argument may be left out. Game versions: DE only. Do not combine it with: place_on_forest_zone.

---

### 122

> **They ask:** Explain the syntax of `avoid_cliff_zone` for map scripting.

**Vitruvius:** `avoid_cliff_zone` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: DE only.

---

### 123

> **They ask:** how does min_distance_to_map_edge work

**Vitruvius:** `min_distance_to_map_edge` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: DE only.

---

### 124

> **They ask:** where do i put min_distance_group_placement?? the game ignores it

**Vitruvius:** `min_distance_group_placement` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 125

> **They ask:** whats temp_min_distance_group_placement and how many numbers does it need

**Vitruvius:** `temp_min_distance_group_placement` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: All.

---

### 126

> **They ask:** Someone's map uses `find_closest`. What does it expect, and where does it go?

**Vitruvius:** `find_closest` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Requires: set_place_for_every_player or place_on_specific_land_id.

---

### 127

> **They ask:** How do I use `find_closest_to_map_center` in a random map script?

**Vitruvius:** `find_closest_to_map_center` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Requires: set_place_for_every_player or place_on_specific_land_id.

---

### 128

> **They ask:** Where does `find_closest_to_map_edge` belong in an .rms file, and what does it take?

**Vitruvius:** `find_closest_to_map_edge` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Requires: set_place_for_every_player or place_on_specific_land_id.

---

### 129

> **They ask:** Explain the syntax of `enable_tile_shuffling` for map scripting.

**Vitruvius:** `enable_tile_shuffling` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only.

---

### 130

> **They ask:** where do i put force_placement?? the game ignores it

**Vitruvius:** `force_placement` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only.

---

### 131

> **They ask:** whats actor_area and how many numbers does it need

**Vitruvius:** `actor_area` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: DE only.

---

### 132

> **They ask:** Someone's map uses `actor_area_radius`. What does it expect, and where does it go?

**Vitruvius:** `actor_area_radius` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: DE only. Requires: actor_area.

---

### 133

> **They ask:** How do I use `override_actor_radius_if_required` in a random map script?

**Vitruvius:** `override_actor_radius_if_required` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only. Requires: actor_area_to_place_in.

---

### 134

> **They ask:** Where does `actor_area_to_place_in` belong in an .rms file, and what does it take?

**Vitruvius:** `actor_area_to_place_in` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: DE only.

---

### 135

> **They ask:** Explain the syntax of `avoid_actor_area` for map scripting.

**Vitruvius:** `avoid_actor_area` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes 1 argument: a whole number. Game versions: DE only.

---

### 136

> **They ask:** how does avoid_all_actor_areas work

**Vitruvius:** `avoid_all_actor_areas` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: DE only.

---

### 137

> **They ask:** whats match_player_civ and how many numbers does it need

**Vitruvius:** `match_player_civ` goes in `<OBJECTS_GENERATION>`, inside a `create_object` block. It takes no arguments. Game versions: Star Wars Galactic Battlegrounds only!!!.

---

### 138

> **They ask:** What does `sn-percent-civilian-explorers` do in an AI script?

**Vitruvius:** Caps the number of villagers assigned to explore to the given percentage. It is strategic number 0, and its default is 34.

---

### 139

> **They ask:** Explain the strategic number `sn-percent-civilian-builders`.

**Vitruvius:** AoE1 only. Controls the normal, formula-based percentage of builders allocated. It is strategic number 1, and its default is 0. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 140

> **They ask:** In a .per file, what is `sn-percent-civilian-gatherers` for?

**Vitruvius:** AoE1 only. Controls the normal, formula-based percentage of gatherers allocated. It is strategic number 2, and its default is 66. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 141

> **They ask:** whats sn-cap-civilian-explorers do

**Vitruvius:** Caps the number of civilian explorers allocated. Ignored when set to -1. It is strategic number 3, and its default is 2.

---

### 142

> **They ask:** found sn-cap-civilian-builders in someones ai file, what is it?

**Vitruvius:** Caps the number of builders allocated. Factored in after the percentage is calculated. It is strategic number 4, and its default is 2.

---

### 143

> **They ask:** should i touch sn-cap-civilian-gatherers or leave it alone, what does it even do

**Vitruvius:** Caps the number of gatherers allocated. Factored in after the percentage is calculated. Ignored when set to -1 It is strategic number 5, and its default is -1.

---

### 144

> **They ask:** In a .per file, what is `sn-minimum-attack-group-size` for?

**Vitruvius:** Sets the minimum size of land-based attack groups. A group must meet its minimum size as one of the tasking prerequisites. The game can change this itself during the game. It is strategic number 16, and its default is 4.

---

### 145

> **They ask:** found sn-total-number-explorers in someones ai file, what is it?

**Vitruvius:** Caps the total number of land explorers allocated. It is strategic number 18, and its default is 4.

---

### 146

> **They ask:** should i touch sn-percent-enemy-sighted-response or leave it alone, what does it even do

**Vitruvius:** Sets the percentage of idle troops that will respond to another unit being attacked. It is strategic number 19, and its default is 50.

---

### 147

> **They ask:** I keep seeing `sn-enemy-sighted-response-distance` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Sets the distance inside of which units will be candidates for response to an enemy attack. It is strategic number 20, and its default is 25.

---

### 148

> **They ask:** Explain the strategic number `sn-sentry-distance`.

**Vitruvius:** Sets the distance at which the town is defended. It is strategic number 22, and its default is 12.

---

### 149

> **They ask:** should i touch sn-maximum-attack-group-size or leave it alone, what does it even do

**Vitruvius:** Sets the maximum size of land-based attack groups. It is strategic number 26, and its default is 10.

---

### 150

> **They ask:** found sn-percent-exploration-required in someones ai file, what is it?

**Vitruvius:** Sets the minimum amount of exploration that a computer player must have accomplished before being allowed to retask civilian explorers. It is strategic number 32, and its default is 100.

---

### 151

> **They ask:** I keep seeing `sn-zero-priority-distance` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Sets the distance at which a computer player's order for a unit is set to a priority of 0. It is strategic number 34, and its default is 50.

---

### 152

> **They ask:** What does `sn-minimum-civilian-explorers` do in an AI script?

**Vitruvius:** Sets a minimum number of civilian explorers. It is strategic number 35, and its default is 0. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 153

> **They ask:** Explain the strategic number `sn-number-attack-groups`.

**Vitruvius:** Sets the desired number of land-based attack groups. Sn-percent-attack-soldiers generally works better. It is strategic number 36, and its default is 0.

---

### 154

> **They ask:** I keep seeing `sn-attack-group-gather-spacing` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Controls the relative proximity (to the group gather point) that grouped units must be in before the group is considered gathered. It is strategic number 41, and its default is 4.

---

### 155

> **They ask:** What does `sn-number-explore-groups` do in an AI script?

**Vitruvius:** Sets the desired number of land-based soldier exploration groups. It is strategic number 42, and its default is 0.

---

### 156

> **They ask:** Explain the strategic number `sn-minimum-explore-group-size`.

**Vitruvius:** Sets the minimum size of land-based soldier exploration groups. A group must meet its minimum size as one of the tasking prerequisites. It is strategic number 43, and its default is 1. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 157

> **They ask:** In a .per file, what is `sn-maximum-explore-group-size` for?

**Vitruvius:** Sets the maximum size of land-based soldier exploration groups. It is strategic number 44, and its default is 1. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 158

> **They ask:** In a .per file, what is `sn-number-boat-attack-groups` for?

**Vitruvius:** Sets the desired number of boat attack groups. Setting sn-percent-attack-boat usually works better. It is strategic number 58, and its default is 0.

---

### 159

> **They ask:** whats sn-minimum-boat-attack-group-size do

**Vitruvius:** Sets the minimum size of boat attack groups. A group must meet its minimum size as one of the tasking prerequisites. It is strategic number 59, and its default is 1.

---

### 160

> **They ask:** found sn-maximum-boat-attack-group-size in someones ai file, what is it?

**Vitruvius:** Sets the maximum size of boat attack groups. It is strategic number 60, and its default is 5.

---

### 161

> **They ask:** should i touch sn-number-boat-explore-groups or leave it alone, what does it even do

**Vitruvius:** Sets the desired number of military boat exploration groups. This is not affected by sn-total-number-explorers. It is strategic number 61, and its default is 0.

---

### 162

> **They ask:** I keep seeing `sn-minimum-boat-explore-group-size` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Sets the minimum size of boat exploration groups. It is strategic number 62, and its default is 1. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 163

> **They ask:** What does `sn-maximum-boat-explore-group-size` do in an AI script?

**Vitruvius:** Sets the maximum size of boat exploration groups. It is strategic number 63, and its default is 2. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 164

> **They ask:** In a .per file, what is `sn-sentry-distance-variation` for?

**Vitruvius:** Sets the amount of allowable variation in the defense distances. It is strategic number 72, and its default is 2.

---

### 165

> **They ask:** whats sn-minimum-town-size do

**Vitruvius:** Sets the minimum size of a computer player town. It is strategic number 73, and its default is 12.

---

### 166

> **They ask:** found sn-maximum-town-size in someones ai file, what is it?

**Vitruvius:** Sets the maximum size of a computer player town. It is strategic number 74, and its default is 20.

---

### 167

> **They ask:** should i touch sn-group-commander-selection-method or leave it alone, what does it even do

**Vitruvius:** Sets the method by which group commanders are selected. 0 selects the unit with the most hit points. 1 selects the unit with the fewest hit points. 2 selects the unit with the most range. The commander is set once during a group's creation and is only reset when the commander dies. It is strategic number 75, and its default is 3.

---

### 168

> **They ask:** I keep seeing `sn-consecutive-idle-unit-limit` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Sets the number of consecutive seconds that pass before a group is set to idle if all of its units are idle. This is only used during attack and retreat phases. It is strategic number 76, and its default is 15.

---

### 169

> **They ask:** In a .per file, what is `sn-camp-max-distance` for?

**Vitruvius:** Sets the maximum distance that lumber camps and mining camps may be placed from a Town Center. It is strategic number 86, and its default is 25.

---

### 170

> **They ask:** whats sn-mill-max-distance do

**Vitruvius:** Sets the maximum distance that mills may be placed from a Town Center. It is strategic number 87, and its default is 100.

---

### 171

> **They ask:** In a .per file, what is `sn-scale-minimum-attack-group-size` for?

**Vitruvius:** The scaling factor for the minimum attack group size. Added to sn-minimum-attack-group-size when the tactical AI does its scaling. It is strategic number 93, and its default is 1.

---

### 172

> **They ask:** whats sn-scale-maximum-attack-group-size do

**Vitruvius:** The scaling factor for the maximum attack group size. Added to sn-minimum-attack-group-size when the tactical AI does its scaling. It is strategic number 94, and its default is 0.

---

### 173

> **They ask:** What does `sn-attack-group-size-randomness` do in an AI script?

**Vitruvius:** The randomness factor in the attack group size. This sets a cap on the amount of randomness in the minimum attack group size. The randomness factor is set once (when the group is created) and will be between 0 and this number. It is strategic number 98, and its default is 1.

---

### 174

> **They ask:** Explain the strategic number `sn-scaling-frequency`.

**Vitruvius:** Sets the number of minutes that pass between each scaling inside the tactical AI. It is strategic number 99, and its default is 10.

---

### 175

> **They ask:** In a .per file, what is `sn-maximum-gaia-attack-response` for?

**Vitruvius:** The maximum number of villagers that respond to another civilian getting attacked by a Gaia animal. It is strategic number 100, and its default is 3.

---

### 176

> **They ask:** should i touch sn-attack-intelligence or leave it alone, what does it even do

**Vitruvius:** Specifies whether the intelligent attack system is used. The intelligent attack system tries to avoid enemy units when attacking and tries to attack from different sides. When used with the sn-attack-coordination set to 2, this can create multifront attacks. Must be 0 (to turn off) and 1 (to turn on). It is strategic number 103, and its default is 0.

---

### 177

> **They ask:** I keep seeing `sn-initial-attack-delay` in AI scripts. Could you tell me what it controls?

**Vitruvius:** The forced, initial delay before any computer player attacks (in seconds). It is strategic number 104, and its default is 0.

---

### 178

> **They ask:** Explain the strategic number `sn-special-attack-type1`.

**Vitruvius:** Set to 1 to target monasteries and monks carrying relics. It is strategic number 106, and its default is -1.

---

### 179

> **They ask:** In a .per file, what is `sn-special-attack-type2` for?

**Vitruvius:** Set to any unit, building, or group id to direct attacks. It is strategic number 107, and its default is -1.

---

### 180

> **They ask:** whats sn-special-attack-type3 do

**Vitruvius:** Set to 1 to target wonders. It is strategic number 108, and its default is -1.

---

### 181

> **They ask:** found sn-special-attack-influence1 in someones ai file, what is it?

**Vitruvius:** Sets the multiplier used for the special attack type 1 rating in computer player target evaluation. Must be > 0 to influence the computer player toward attacking the special type 1, < 0 to influence the computer player away from attacking the special type 1. It is strategic number 109, and its default is 0.

---

### 182

> **They ask:** should i touch sn-special-attack-influence2 or leave it alone, what does it even do

**Vitruvius:** Sets the multiplier used for the special attack type 2 rating in computer player target evaluation. Must be > 0 to influence the computer player toward attacking the special type 2, < 0 to influence the computer player away from attacking the special type 2. It is strategic number 110, and its default is 0.

---

### 183

> **They ask:** I keep seeing `sn-special-attack-influence3` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Sets the multiplier used for the special attack type 3 rating in computer player target evaluation. Must be > 0 to influence the computer player toward attacking the special type 3, < 0 to influence the computer player away from attacking the special type 3. It is strategic number 111, and its default is 0.

---

### 184

> **They ask:** What does `sn-minimum-water-body-size-for-dock` do in an AI script?

**Vitruvius:** The minimum number of tiles (in surface area) that a body of water must be for a Dock to be placed on it. It is strategic number 112, and its default is 300.

---

### 185

> **They ask:** should i touch sn-food-gatherer-percentage or leave it alone, what does it even do

**Vitruvius:** Set to configure food gatherers: foodGatherers = ( this + sn-food-modifier-percentage ) * gathererTotal * 0.01 + 0.5. It is strategic number 117, and its default is 0. Allowed range: 0 to 100.

---

### 186

> **They ask:** I keep seeing `sn-gold-gatherer-percentage` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to configure gold gatherers: goldGatherers = ( this + sn-gold-modifier-percentage ) * gathererTotal * 0.01 + 0.5. It is strategic number 118, and its default is 0. Allowed range: 0 to 100.

---

### 187

> **They ask:** What does `sn-stone-gatherer-percentage` do in an AI script?

**Vitruvius:** Set to configure stone gatherers: stoneGatherers = ( this + sn-stone-modifier-percentage ) * gathererTotal * 0.01 + 0.5. It is strategic number 119, and its default is 0. Allowed range: 0 to 100.

---

### 188

> **They ask:** Explain the strategic number `sn-wood-gatherer-percentage`.

**Vitruvius:** Set to configure wood gatherers: woodGatherers = ( this + sn-wood-modifier-percentage ) * gathererTotal * 0.01 + 0.5. It is strategic number 120, and its default is 0. Allowed range: 0 to 100.

---

### 189

> **They ask:** should i touch sn-group-leader-defense-distance or leave it alone, what does it even do

**Vitruvius:** Sets the defense distance for defenders of an important attack group leader. It is strategic number 131, and its default is 3.

---

### 190

> **They ask:** Explain the strategic number `sn-initial-attack-delay-type`.

**Vitruvius:** The type of initial attack delay. A value of 1 denotes a delay ended by the build list. A value of 2 uses the sn-initial-attack-delay timeout. A value of 3 allows the computer player to attack after he has been attacked by a non-Gaia player. A value of 0 allows any of the three occurrences to enable attacks. It is strategic number 134, and its default is 0.

---

### 191

> **They ask:** In a .per file, what is `sn-blot-exploration-map` for?

**Vitruvius:** This controls whether or not the computer player re-explores previously explored regions. A value of 1 has the computer player re-explore, a value of 0 does not. It is strategic number 135, and its default is 1.

---

### 192

> **They ask:** whats sn-blot-size do

**Vitruvius:** This controls the size of the area that a computer player marks for re-exploration. It is strategic number 136, and its default is 15.

---

### 193

> **They ask:** should i touch sn-add-starting-resource-food or leave it alone, what does it even do

**Vitruvius:** Cheat - adds extra food to starting resources. It is strategic number 138, and its default is 0.

---

### 194

> **They ask:** I keep seeing `sn-add-starting-resource-gold` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Cheat - adds extra gold to starting resources. It is strategic number 139, and its default is 0.

---

### 195

> **They ask:** What does `sn-add-starting-resource-stone` do in an AI script?

**Vitruvius:** Cheat - adds extra stone to starting resources. It is strategic number 140, and its default is 0.

---

### 196

> **They ask:** Explain the strategic number `sn-add-starting-resource-wood`.

**Vitruvius:** Cheat - adds extra wood to starting resources. It is strategic number 141, and its default is 0.

---

### 197

> **They ask:** whats sn-task-ungrouped-soldiers do

**Vitruvius:** Controls whether or not ungrouped computer player soldiers get tasked to spread out and guard the computer player's general town area. It is strategic number 143, and its default is 1. Allowed range: 1 to 1.

---

### 198

> **They ask:** Explain the strategic number `sn-retask-gather-amount`.

**Vitruvius:** The minimum amount that a gatherer must gather before the computer player allows him to be retasked to another resource type. Some code may override this. It is strategic number 148, and its default is 20.

---

### 199

> **They ask:** In a .per file, what is `sn-max-retask-gather-amount` for?

**Vitruvius:** The maximum amount that a gatherer can be told to gather before being allowed to be retasked. Some code may override this. It is strategic number 149, and its default is 40.

---

### 200

> **They ask:** In a .per file, what is `sn-food-modifier-percentage` for?

**Vitruvius:** Set to configure food gatherers: foodGatherers = ( sn-food-gatherer-percentage + this ) * gathererTotal * 0.01 + 0.5. It is strategic number 156, and its default is 0.

---

### 201

> **They ask:** whats sn-wood-modifier-percentage do

**Vitruvius:** Set to configure wood gatherers: woodGatherers = ( sn-wood-gatherer-percentage + this ) * gathererTotal * 0.01 + 0.5. It is strategic number 157, and its default is 0.

---

### 202

> **They ask:** found sn-stone-modifier-percentage in someones ai file, what is it?

**Vitruvius:** Set to configure stone gatherers: stoneGatherers = ( sn-stone-gatherer-percentage + this ) * gathererTotal * 0.01 + 0.5. It is strategic number 158, and its default is 0.

---

### 203

> **They ask:** should i touch sn-gold-modifier-percentage or leave it alone, what does it even do

**Vitruvius:** Set to configure gold gatherers: goldGatherers = ( sn-gold-gatherer-percentage + this ) * gathererTotal * 0.01 + 0.5. It is strategic number 159, and its default is 0.

---

### 204

> **They ask:** In a .per file, what is `sn-food-dropsite-distance` for?

**Vitruvius:** The maximum number of tiles a computer player likes to walk to drop off its food. It is strategic number 163, and its default is 3.

---

### 205

> **They ask:** whats sn-wood-dropsite-distance do

**Vitruvius:** The maximum number of tiles a computer player likes to walk to drop off its wood. It is strategic number 164, and its default is 3.

---

### 206

> **They ask:** found sn-stone-dropsite-distance in someones ai file, what is it?

**Vitruvius:** The maximum number of tiles a computer player likes to walk to drop off its stone. It is strategic number 165, and its default is 3.

---

### 207

> **They ask:** should i touch sn-gold-dropsite-distance or leave it alone, what does it even do

**Vitruvius:** The maximum number of tiles a computer player likes to walk to drop off its gold. It is strategic number 166, and its default is 3.

---

### 208

> **They ask:** I keep seeing `sn-initial-exploration-required` in AI scripts. Could you tell me what it controls?

**Vitruvius:** The percentage of the map that must be explored by a computer player before any building is allowed. It is strategic number 167, and its default is 2.

---

### 209

> **They ask:** What does `sn-random-placement-factor` do in an AI script?

**Vitruvius:** A number that gets added into the placement of the computer player to randomize building placement (off of the calculated ideal). It is strategic number 168, and its default is 50.

---

### 210

> **They ask:** found sn-percent-half-exploration in someones ai file, what is it?

**Vitruvius:** The percentage of map exploration that allows the computer player to task down to half the number of explorers. It is strategic number 179, and its default is 30.

---

### 211

> **They ask:** I keep seeing `sn-attack-winning-player` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Controls whether or not the computer player will attack the winning player (if there is more than one to choose from). It is strategic number 188, and its default is 1.

---

### 212

> **They ask:** should i touch sn-coop-share-information or leave it alone, what does it even do

**Vitruvius:** Controls whether or not allied computer players share information about what they uncover (this is not like Cartography; instead, it's analogous to two humans chatting). It is strategic number 194, and its default is 1.

---

### 213

> **They ask:** I keep seeing `sn-attack-winning-player-factor` in AI scripts. Could you tell me what it controls?

**Vitruvius:** The influence the sn-attack-winning-player will have on deciding who to attack if it's set to 1. It is strategic number 195, and its default is 25.

---

### 214

> **They ask:** What does `sn-coop-share-attacking` do in an AI script?

**Vitruvius:** Controls whether allied computer players can attack to defend each other. It is strategic number 196, and its default is 1.

---

[Next page](vitruvius_v1_02.md)
