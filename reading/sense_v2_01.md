# Scripts to read with sense, page 1 of 2

### 1

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(unit-type-count-total my-unique-unit-line < 10)
> 	(difficulty == easy)
> 	(not(town-under-attack))
> 	(not(event-detected trigger 13)) ; no production if fortress razed
> =>
> 	(train my-unique-unit-line)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-train my-unique-unit-line)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(unit-type-count-total my-unique-unit-line < 10)
	(can-train my-unique-unit-line)
	(difficulty == easy)
	(not(town-under-attack))
	(not(event-detected trigger 13)) ; no production if fortress razed
=>
	(train my-unique-unit-line)
)
```

I changed only that.

---

### 2

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(building-type-count market less-than 1)
> =>
> 	(build market)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-build market)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(building-type-count market less-than 1)
	(can-build market)
=>
	(build market)
)
```

Nothing else was touched.

---

### 3

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(goal 1 1)
> 	(civilian-population greater-or-equal 10)
> 	(unit-type-count-total trebuchet-set < 3)
> =>
> 	(train trebuchet)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-train trebuchet)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(goal 1 1)
	(civilian-population greater-or-equal 10)
	(unit-type-count-total trebuchet-set < 3)
	(can-train trebuchet)
=>
	(train trebuchet)
)
```

---

### 4

> **They ask:** Something is wrong with the stone beside the towns. What did I forget?
>
> ```rms
> create_object STONE {
> 	number_of_objects 4
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_place_for_every_player
> 	start_random
> 		percent_chance 50
> 			min_distance_to_players 20
> 			max_distance_to_players 24
> 		percent_chance 50
> 			min_distance_to_players 22
> 			max_distance_to_players 27
> 	end_random
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 4
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Stone should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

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
	terrain_to_place_on GRASS
}
```

I changed only that.

---

### 5

> **They ask:** Something is wrong with the gold beside the towns. What did I forget?
>
> ```rms
> create_object GOLD {
> 	number_of_objects 6
> 	number_of_groups 2
> 	temp_min_distance_group_placement 8
> 	group_placement_radius 3
> 	set_tight_grouping
> 	set_place_for_every_player
> 	min_distance_to_players 10
> 	max_distance_to_players 16
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 3
> 	avoid_forest_zone 3
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Gold should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

```rms
create_object GOLD {
	number_of_objects 6
	number_of_groups 2
	temp_min_distance_group_placement 8
	group_placement_radius 3
	set_tight_grouping
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 10
	max_distance_to_players 16
	set_circular_placement
	min_distance_group_placement 4
	max_distance_to_other_zones 3
	avoid_forest_zone 3
}
```

The checker finds nothing more, but only the game can prove it.

---

### 6

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(building-type-count stable less-than 2)
> =>
> 	(build stable)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-build stable)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(building-type-count stable less-than 2)
	(can-build stable)
=>
	(build stable)
)
```

---

### 7

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(current-age >= feudal-age)
> 	(unit-type-count-total spearman-line < 8)
> =>
> 	(train spearman-line)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-train spearman-line)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(current-age >= feudal-age)
	(unit-type-count-total spearman-line < 8)
	(can-train spearman-line)
=>
	(train spearman-line)
)
```

---

### 8

> **They ask:** Something is wrong with the gold beside the towns. What did I forget?
>
> ```rms
> create_object GOLD {
> 	number_of_objects 5
> 	number_of_groups 2
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_place_for_every_player
> 	min_distance_to_players 7
> 	max_distance_to_players 12
> 	set_circular_placement
> 	min_distance_group_placement 2
> 	temp_min_distance_group_placement 6
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Gold should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

```rms
create_object GOLD {
	number_of_objects 5
	number_of_groups 2
	group_placement_radius 2
	set_tight_grouping
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 7
	max_distance_to_players 12
	set_circular_placement
	min_distance_group_placement 2
	temp_min_distance_group_placement 6
}
```

I cannot run the game, so generate it once and look.

---

### 9

> **They ask:** Something is wrong with the stone beside the towns. What did I forget?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE {
>   number_of_objects 4
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 21
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Stone should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 10

> **They ask:** Something is wrong with the gold beside the towns. What did I forget?
>
> ```rms
> create_object GOLD {
> 	if TINY_MAP
> 		number_of_groups 2
> 		set_place_for_every_player
> 		avoid_actor_area 1028
> 		temp_min_distance_group_placement 22
> 	else
> 		number_of_groups 9320
> 		min_distance_to_players 25
> 		temp_min_distance_group_placement 18
> 	endif
> 	set_circular_placement
> 	number_of_objects 3
> 	group_placement_radius 2
> 	set_tight_grouping
> 	avoid_actor_area 1028
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 2
> 	avoid_forest_zone 2
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Gold should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

```rms
create_object GOLD {
	if TINY_MAP
		number_of_groups 2
		set_place_for_every_player
		avoid_actor_area 1028
		temp_min_distance_group_placement 22
	else
		number_of_groups 9320
		min_distance_to_players 25
		temp_min_distance_group_placement 18
	endif
	set_circular_placement
	number_of_objects 3
	group_placement_radius 2
	set_tight_grouping
	set_gaia_object_only
	avoid_actor_area 1028
	min_distance_group_placement 4
	max_distance_to_other_zones 2
	avoid_forest_zone 2
}
```

---

### 11

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(current-age >= feudal-age)
> =>
> 	(research ri-horse-collar)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-research ri-horse-collar)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(current-age >= feudal-age)
	(can-research ri-horse-collar)
=>
	(research ri-horse-collar)
)
```

The checker finds nothing more, but only the game can prove it.

---

### 12

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(unit-type-count-total my-unique-unit-line < 15)
> 	(up-compare-goal gl-mine g:< gl-most-soldiers)
> =>
> 	(train my-unique-unit-line)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-train my-unique-unit-line)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(current-age >= castle-age)
	(unit-type-count-total my-unique-unit-line < 15)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train my-unique-unit-line)
=>
	(train my-unique-unit-line)
)
```

I changed only that.

---

### 13

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(goal 1 1)
> 	(civilian-population greater-or-equal 20)
> 	(unit-type-count-total scout-cavalry-line < 12)
> 	(difficulty == moderate)
> =>
> 	(train scout-cavalry-line)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-train scout-cavalry-line)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(goal 1 1)
	(civilian-population greater-or-equal 20)
	(unit-type-count-total scout-cavalry-line < 12)
	(can-train scout-cavalry-line)
	(difficulty == moderate)
=>
	(train scout-cavalry-line)
)
```

---

### 14

> **They ask:** This AI rule passes for finished, but is it sound?
>
> ```per
> (defrule
> 	(goal gl-state state-plough)
> 	(current-age >= feudal-age)
> 	(unit-type-count-total spearman-line < guard-size)
> =>
> 	(train spearman-line)
> )
> ```

**Vitruvius:** It gives the order without asking first whether it can be obeyed. `(can-train spearman-line)` belongs among the conditions: it asks for the price, the age and the building in one breath.

```per
(defrule
	(goal gl-state state-plough)
	(current-age >= feudal-age)
	(unit-type-count-total spearman-line < guard-size)
	(can-train spearman-line)
=>
	(train spearman-line)
)
```

I have read it, not run it, so try it in the game.

---

### 15

> **They ask:** I never see any DLC_ORANGEBUSH. Why?
>
> ```rms
> create_object DLC_ORANGEBUSH {
> 	number_of_objects 6
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 13
> 	max_distance_to_players 9
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> 	terrain_to_place_on GRASS3
> 	actor_area 11
> 	actor_area_radius 11
> }
> ```

**Vitruvius:** The two distances of DLC_ORANGEBUSH had changed places. At least 13 tiles away and at most 9: no tile on the map can satisfy both. It should be at least 9 and at most 13.

```rms
create_object DLC_ORANGEBUSH {
	number_of_objects 6
	group_placement_radius 2
	set_tight_grouping
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 9
	max_distance_to_players 13
	set_circular_placement
	min_distance_group_placement 4
	avoid_forest_zone 3
	terrain_to_place_on GRASS3
	actor_area 11
	actor_area_radius 11
}
```

I have read it, not run it, so try it in the game.

---

### 16

> **They ask:** Something is wrong with the stone beside the towns. What did I forget?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE {
>   number_of_objects 7
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 16
>   max_distance_to_players 21
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Stone should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 16
  max_distance_to_players 21
  set_circular_placement
  min_distance_group_placement 3
}
```

The rest stands as you wrote it.

---

### 17

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(resource-found wood)
> 	(building-type-count-total lumber-camp < 3)
> 	(building-type-count-total lumber-camp >= 8)
> 	(dropsite-min-distance wood > 5)
> 	(can-build lumber-camp)
> =>
> 	(build lumber-camp)
> 	(chat-local-to-self "wood place")
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 3 and at least 8 of the same thing. Keep `(building-type-count-total lumber-camp < 3)`, which is the limit you want.

```per
(defrule
	(resource-found wood)
	(building-type-count-total lumber-camp < 3)
	(dropsite-min-distance wood > 5)
	(can-build lumber-camp)
=>
	(build lumber-camp)
	(chat-local-to-self "wood place")
)
```

---

### 18

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(goal 1 1)
> 	(goal 3 1)
> 	(unit-type-count-total cavalry-archer-line < 5)
> 	(unit-type-count-total cavalry-archer-line >= 10)
> 	(can-train cavalry-archer-line)
> 	(difficulty == easy)
> =>
> 	(train cavalry-archer-line)
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 5 and at least 10 of the same thing. Keep `(unit-type-count-total cavalry-archer-line < 5)`, which is the limit you want.

```per
(defrule
	(goal 1 1)
	(goal 3 1)
	(unit-type-count-total cavalry-archer-line < 5)
	(can-train cavalry-archer-line)
	(difficulty == easy)
=>
	(train cavalry-archer-line)
)
```

I have read it, not run it, so try it in the game.

---

### 19

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(current-age >= castle-age)
> 	(unit-type-count-total knight-line < 20)
> 	(unit-type-count-total knight-line >= 27)
> 	(up-compare-goal gl-mine g:< gl-most-soldiers)
> 	(can-train knight-line)
> =>
> 	(train knight-line)
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 20 and at least 27 of the same thing. Keep `(unit-type-count-total knight-line < 20)`, which is the limit you want.

```per
(defrule
	(current-age >= castle-age)
	(unit-type-count-total knight-line < 20)
	(up-compare-goal gl-mine g:< gl-most-soldiers)
	(can-train knight-line)
=>
	(train knight-line)
)
```

Nothing else was touched.

---

### 20

> **They ask:** I never see any BOAR. Why?
>
> ```rms
> create_object BOAR {
>   number_of_objects 1
>   number_of_groups 2
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 19
>   max_distance_to_players 14
> }
> ```

**Vitruvius:** The two distances of BOAR had changed places. At least 19 tiles away and at most 14: no tile on the map can satisfy both. It should be at least 14 and at most 19.

```rms
create_object BOAR {
  number_of_objects 1
  number_of_groups 2
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 19
}
```

I cannot run the game, so generate it once and look.

---

### 21

> **They ask:** I never see any DLC_ORANGEBUSH. Why?
>
> ```rms
> create_object DLC_ORANGEBUSH {
> 	number_of_objects 6
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 13
> 	max_distance_to_players 9
> 	set_circular_placement
> 	min_distance_group_placement 5
> 	avoid_forest_zone 3
> 	actor_area 11
> 	actor_area_radius 11
> }
> ```

**Vitruvius:** The two distances of DLC_ORANGEBUSH had changed places. At least 13 tiles away and at most 9: no tile on the map can satisfy both. It should be at least 9 and at most 13.

```rms
create_object DLC_ORANGEBUSH {
	number_of_objects 6
	group_placement_radius 2
	set_tight_grouping
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 9
	max_distance_to_players 13
	set_circular_placement
	min_distance_group_placement 5
	avoid_forest_zone 3
	actor_area 11
	actor_area_radius 11
}
```

I have read it, not run it, so try it in the game.

---

### 22

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(current-age >= feudal-age)
> 	(unit-type-count-total skirmisher-line < 8)
> 	(unit-type-count-total skirmisher-line >= 15)
> 	(can-train skirmisher-line)
> =>
> 	(train skirmisher-line)
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 8 and at least 15 of the same thing. Keep `(unit-type-count-total skirmisher-line < 8)`, which is the limit you want.

```per
(defrule
	(current-age >= feudal-age)
	(unit-type-count-total skirmisher-line < 8)
	(can-train skirmisher-line)
=>
	(train skirmisher-line)
)
```

I have read it, not run it, so try it in the game.

---

### 23

> **They ask:** Something is wrong with the gold beside the towns. What did I forget?
>
> ```rms
> create_object GOLD {
> 	number_of_objects 4
> 	group_placement_radius 3
> 	set_tight_grouping
> 	set_place_for_every_player
> 	min_distance_to_players 12
> 	max_distance_to_players 16
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 4
> 	avoid_forest_zone 2
> 	terrain_to_place_on GRASS
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Gold should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

```rms
create_object GOLD {
	number_of_objects 4
	group_placement_radius 3
	set_tight_grouping
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 12
	max_distance_to_players 16
	set_circular_placement
	min_distance_group_placement 4
	max_distance_to_other_zones 4
	avoid_forest_zone 2
	terrain_to_place_on GRASS
}
```

---

### 24

> **They ask:** Something is wrong with the gold beside the towns. What did I forget?
>
> ```rms
> create_object GOLD {
> 	number_of_objects 4
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_place_for_every_player
> 	min_distance_to_players 16
> 	max_distance_to_players 20
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	max_distance_to_other_zones 4
> 	avoid_forest_zone 3
> 	avoid_actor_area 87
> 	actor_area 88
> 	actor_area_radius 9
> 	find_closest_to_map_center
> 	avoid_actor_area 7016
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Gold should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

```rms
create_object GOLD {
	number_of_objects 4
	group_placement_radius 2
	set_tight_grouping
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 16
	max_distance_to_players 20
	set_circular_placement
	min_distance_group_placement 4
	max_distance_to_other_zones 4
	avoid_forest_zone 3
	avoid_actor_area 87
	actor_area 88
	actor_area_radius 9
	find_closest_to_map_center
	avoid_actor_area 7016
}
```

I have read it, not run it, so try it in the game.

---

### 25

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(building-type-count-total mill < 1)
> 	(building-type-count-total mill >= 9)
> 	(unit-type-count-total villager >= 10)
> 	(can-build mill)
> =>
> 	(build mill)
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 1 and at least 9 of the same thing. Keep `(building-type-count-total mill < 1)`, which is the limit you want.

```per
(defrule
	(building-type-count-total mill < 1)
	(unit-type-count-total villager >= 10)
	(can-build mill)
=>
	(build mill)
)
```

I changed only that.

---

### 26

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(unit-type-count-total camel-line < 10)
> 	(unit-type-count-total camel-line >= 18)
> 	(can-train camel-line)
> 	(difficulty == moderate)
> 	(building-type-count town-center greater-or-equal 1) ; no production if eco destroyed
> =>
> 	(train camel-line)
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 10 and at least 18 of the same thing. Keep `(unit-type-count-total camel-line < 10)`, which is the limit you want.

```per
(defrule
	(unit-type-count-total camel-line < 10)
	(can-train camel-line)
	(difficulty == moderate)
	(building-type-count town-center greater-or-equal 1) ; no production if eco destroyed
=>
	(train camel-line)
)
```

I have read it, not run it, so try it in the game.

---

### 27

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(goal 1 1)
> 	(unit-type-count-total spearman-line < 20)
> 	(unit-type-count-total spearman-line >= 28)
> 	(can-train spearman-line)
> 	(difficulty == moderate)
> 	(unit-type-count-total barracks greater-or-equal 3)
> =>
> 	(train spearman-line)
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 20 and at least 28 of the same thing. Keep `(unit-type-count-total spearman-line < 20)`, which is the limit you want.

```per
(defrule
	(goal 1 1)
	(unit-type-count-total spearman-line < 20)
	(can-train spearman-line)
	(difficulty == moderate)
	(unit-type-count-total barracks greater-or-equal 3)
=>
	(train spearman-line)
)
```

The checker finds nothing more, but only the game can prove it.

---

### 28

> **They ask:** Something is wrong with the stone beside the towns. What did I forget?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object STONE {
>   number_of_objects 4
>   set_tight_grouping
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 15
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** `set_gaia_object_only` is missing. Stone should belong to nobody, and in real maps that line stands wherever a mine or a bush is placed for every player.

```rms
<OBJECTS_GENERATION>
create_object STONE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

The rest stands as you wrote it.

---

### 29

> **They ask:** I never see any GOLD. Why?
>
> ```rms
> create_object GOLD {
> 	number_of_groups 3
> 	number_of_objects 4
> 	group_placement_radius 3
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 35
> 	max_distance_to_players 25
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	temp_min_distance_group_placement 14
> }
> ```

**Vitruvius:** The two distances of GOLD had changed places. At least 35 tiles away and at most 25: no tile on the map can satisfy both. It should be at least 25 and at most 35.

```rms
create_object GOLD {
	number_of_groups 3
	number_of_objects 4
	group_placement_radius 3
	set_tight_grouping
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 25
	max_distance_to_players 35
	set_circular_placement
	min_distance_group_placement 4
	temp_min_distance_group_placement 14
}
```

I cannot run the game, so generate it once and look.

---

### 30

> **They ask:** I never see any FORAGE. Why?
>
> ```rms
> <OBJECTS_GENERATION>
> create_object FORAGE {
>   number_of_objects 4
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The two distances of FORAGE had changed places. At least 15 tiles away and at most 10: no tile on the map can satisfy both. It should be at least 10 and at most 15.

```rms
<OBJECTS_GENERATION>
create_object FORAGE {
  number_of_objects 4
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

Nothing else was touched.

---

### 31

> **They ask:** I never see any SHEEP. Why?
>
> ```rms
> create_object SHEEP {
>   number_of_objects 2
>   number_of_groups 2
>   set_tight_grouping
>   set_place_for_every_player
>   set_gaia_object_only
>   min_distance_to_players 20
>   max_distance_to_players 14
> }
> ```

**Vitruvius:** The two distances of SHEEP had changed places. At least 20 tiles away and at most 14: no tile on the map can satisfy both. It should be at least 14 and at most 20.

```rms
create_object SHEEP {
  number_of_objects 2
  number_of_groups 2
  set_tight_grouping
  set_place_for_every_player
  set_gaia_object_only
  min_distance_to_players 14
  max_distance_to_players 20
}
```

The rest stands as you wrote it.

---

### 32

> **They ask:** I never see any GOLD. Why?
>
> ```rms
> <OBJECTS_GENERATION>
> if REGICIDE
>   create_object KING {
>     set_place_for_every_player
>   }
> endif
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 15
>   max_distance_to_players 10
>   set_circular_placement
>   min_distance_group_placement 3
> }
> ```

**Vitruvius:** The two distances of GOLD had changed places. At least 15 tiles away and at most 10: no tile on the map can satisfy both. It should be at least 10 and at most 15.

```rms
<OBJECTS_GENERATION>
if REGICIDE
  create_object KING {
    set_place_for_every_player
  }
endif
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 15
  set_circular_placement
  min_distance_group_placement 3
}
```

---

### 33

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(goal 1 1)
> 	(goal 3 1)
> 	(unit-type-count-total scout-cavalry-line < 6)
> 	(unit-type-count-total scout-cavalry-line >= 11)
> 	(can-train scout-cavalry-line)
> 	(difficulty == easy)
> =>
> 	(train scout-cavalry-line)
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 6 and at least 11 of the same thing. Keep `(unit-type-count-total scout-cavalry-line < 6)`, which is the limit you want.

```per
(defrule
	(goal 1 1)
	(goal 3 1)
	(unit-type-count-total scout-cavalry-line < 6)
	(can-train scout-cavalry-line)
	(difficulty == easy)
=>
	(train scout-cavalry-line)
)
```

I changed only that.

---

### 34

> **They ask:** I never see any FORAGE. Why?
>
> ```rms
> create_object FORAGE {
> 	number_of_objects 6
> 	group_placement_radius 2
> 	set_tight_grouping
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 13
> 	max_distance_to_players 9
> 	set_circular_placement
> 	min_distance_group_placement 4
> 	avoid_forest_zone 3
> 	actor_area 11
> 	actor_area_radius 11
> }
> ```

**Vitruvius:** The two distances of FORAGE had changed places. At least 13 tiles away and at most 9: no tile on the map can satisfy both. It should be at least 9 and at most 13.

```rms
create_object FORAGE {
	number_of_objects 6
	group_placement_radius 2
	set_tight_grouping
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 9
	max_distance_to_players 13
	set_circular_placement
	min_distance_group_placement 4
	avoid_forest_zone 3
	actor_area 11
	actor_area_radius 11
}
```

I changed only that.

---

### 35

> **They ask:** This rule never fires. Tell me why.
>
> ```per
> (defrule
> 	(goal gl-state state-sword)
> 	(unit-type-count-total militiaman-line < 16)
> 	(unit-type-count-total militiaman-line >= 21)
> 	(can-train militiaman-line)
> =>
> 	(train militiaman-line)
> )
> ```

**Vitruvius:** It asks for two things that cannot be true together: fewer than 16 and at least 21 of the same thing. Keep `(unit-type-count-total militiaman-line < 16)`, which is the limit you want.

```per
(defrule
	(goal gl-state state-sword)
	(unit-type-count-total militiaman-line < 16)
	(can-train militiaman-line)
=>
	(train militiaman-line)
)
```

---

### 36

> **They ask:** I never see any DLC_TIGER. Why?
>
> ```rms
> create_object DLC_TIGER {
> 	number_of_objects 2
> 	set_gaia_object_only
> 	set_place_for_every_player
> 	min_distance_to_players 40
> 	max_distance_to_players 35
> 	set_circular_placement
> 	temp_min_distance_group_placement 15
> 	avoid_forest_zone 2
> 	min_distance_group_placement 1
> }
> ```

**Vitruvius:** The two distances of DLC_TIGER had changed places. At least 40 tiles away and at most 35: no tile on the map can satisfy both. It should be at least 35 and at most 40.

```rms
create_object DLC_TIGER {
	number_of_objects 2
	set_gaia_object_only
	set_place_for_every_player
	min_distance_to_players 35
	max_distance_to_players 40
	set_circular_placement
	temp_min_distance_group_placement 15
	avoid_forest_zone 2
	min_distance_group_placement 1
}
```

The checker finds nothing more, but only the game can prove it.

---

### 37

> **They ask:** Every player starts with 4 Town Centers. I wanted one.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
>   base_size 9
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 12
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas 11
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   number_of_objects 4
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** `number_of_objects 4` stands inside the Town Center, and the block is carried out once for every player: so each receives 4. Without that line each receives one.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

---

### 38

> **They ask:** Every player starts with 4 Town Centers. I wanted one.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
> }
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   actor_area 50
>   actor_area_radius 15
>   number_of_objects 4
> }
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 8
>   set_tight_grouping
>   set_gaia_object_only
>   avoid_actor_area 50
> }
> ```

**Vitruvius:** `number_of_objects 4` stands inside the Town Center, and the block is carried out once for every player: so each receives 4. Without that line each receives one.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
  actor_area 50
  actor_area_radius 15
}
create_object GOLD {
  number_of_objects 5
  number_of_groups 8
  set_tight_grouping
  set_gaia_object_only
  avoid_actor_area 50
}
```

I have read it, not run it, so try it in the game.

---

### 39

> **They ask:** Every player starts with 4 Town Centers. I wanted one.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
>   base_size 9
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   number_of_objects 4
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> ```

**Vitruvius:** `number_of_objects 4` stands inside the Town Center, and the block is carried out once for every player: so each receives 4. Without that line each receives one.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
```

The checker finds nothing more, but only the game can prove it.

---

### 40

> **They ask:** Every player starts with 5 Town Centers. I wanted one.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
>   base_size 9
> }
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 12
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas 11
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   number_of_objects 5
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** `number_of_objects 5` stands inside the Town Center, and the block is carried out once for every player: so each receives 5. Without that line each receives one.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 12
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

Nothing else was touched.

---

### 41

> **They ask:** My AI repeats the same line without end!
>
> ```per
> (defrule
> 	(true)
> =>
> 	(set-goal gl-state state-plough)
> 	(set-strategic-number sn-number-attack-groups 0)
> 	(set-strategic-number sn-percent-enemy-sighted-response 100)
> 	(set-strategic-number sn-enemy-sighted-response-distance 30)
> 	(set-strategic-number sn-gather-defense-units 1)
> 	(chat-to-all "I ask for four acres and a quiet road.")
> )
> ```

**Vitruvius:** The condition stays true, so the rule fires every time the AI reads its rules. `(disable-self)` makes it speak once.

```per
(defrule
	(true)
=>
	(set-goal gl-state state-plough)
	(set-strategic-number sn-number-attack-groups 0)
	(set-strategic-number sn-percent-enemy-sighted-response 100)
	(set-strategic-number sn-enemy-sighted-response-distance 30)
	(set-strategic-number sn-gather-defense-units 1)
	(chat-to-all "I ask for four acres and a quiet road.")
	(disable-self)
)
```

I have read it, not run it, so try it in the game.

---

### 42

> **They ask:** Every player starts with 5 Town Centers. I wanted one.
>
> ```rms
> create_object TOWN_CENTER {
> 	set_place_for_every_player
> 	max_distance_to_players 0
> 	actor_area 1040
> 	actor_area_radius 40 /* to keep neutral resources away */
> 	number_of_objects 5
> }
> ```

**Vitruvius:** `number_of_objects 5` stands inside the Town Center, and the block is carried out once for every player: so each receives 5. Without that line each receives one.

```rms
create_object TOWN_CENTER {
	set_place_for_every_player
	max_distance_to_players 0
	actor_area 1040
	actor_area_radius 40 /* to keep neutral resources away */
}
```

I have read it, not run it, so try it in the game.

---

### 43

> **They ask:** Every player starts with 4 Town Centers. I wanted one.
>
> ```rms
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
> }
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   number_of_objects 4
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   set_circular_placement
>   min_distance_to_players 12
>   max_distance_to_players 12
> }
> ```

**Vitruvius:** `number_of_objects 4` stands inside the Town Center, and the block is carried out once for every player: so each receives 4. Without that line each receives one.

```rms
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  set_circular_placement
  min_distance_to_players 12
  max_distance_to_players 12
}
```

I cannot run the game, so generate it once and look.

---

### 44

> **They ask:** Every player starts with 2 Town Centers. I wanted one.
>
> ```rms
> create_object TOWN_CENTER {
> 	set_place_for_every_player
> 	find_closest
> 	terrain_to_place_on DLC_DESERTGRAVEL
> 	actor_area 1
> 	actor_area_radius 0
> 	number_of_objects 2
> }
> ```

**Vitruvius:** `number_of_objects 2` stands inside the Town Center, and the block is carried out once for every player: so each receives 2. Without that line each receives one.

```rms
create_object TOWN_CENTER {
	set_place_for_every_player
	find_closest
	terrain_to_place_on DLC_DESERTGRAVEL
	actor_area 1
	actor_area_radius 0
}
```

I have read it, not run it, so try it in the game.

---

### 45

> **They ask:** Every player starts with 2 Town Centers. I wanted one.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 30
>   base_size 9
>   circle_radius 38
> }
> /* The prize: one raised land in the centre, on ground of its own. */
> create_land {
>   terrain_type DIRT
>   land_position 50 50
>   base_size 6
>   number_of_tiles 160
>   base_elevation 4
> }
>
> <ELEVATION_GENERATION>
>
> <TERRAIN_GENERATION>
> create_terrain FOREST {
>   base_terrain GRASS
>   land_percent 8
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 5
>   set_avoid_player_start_areas 11
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   number_of_objects 2
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 10
>   max_distance_to_players 13
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 12
>   max_distance_to_players 16
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 14
>   max_distance_to_players 18
> }
> /* Extra gold only on the hill, found by its terrain. */
> create_object GOLD {
>   number_of_objects 5
>   number_of_groups 2
>   set_tight_grouping
>   set_gaia_object_only
>   terrain_to_place_on DIRT
> }
> ```

**Vitruvius:** `number_of_objects 2` stands inside the Town Center, and the block is carried out once for every player: so each receives 2. Without that line each receives one.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 30
  base_size 9
  circle_radius 38
}
/* The prize: one raised land in the centre, on ground of its own. */
create_land {
  terrain_type DIRT
  land_position 50 50
  base_size 6
  number_of_tiles 160
  base_elevation 4
}

<ELEVATION_GENERATION>

<TERRAIN_GENERATION>
create_terrain FOREST {
  base_terrain GRASS
  land_percent 8
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 5
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 10
  max_distance_to_players 13
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 12
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 14
  max_distance_to_players 18
}
/* Extra gold only on the hill, found by its terrain. */
create_object GOLD {
  number_of_objects 5
  number_of_groups 2
  set_tight_grouping
  set_gaia_object_only
  terrain_to_place_on DIRT
}
```

I cannot run the game, so generate it once and look.

---

### 46

> **They ask:** My AI repeats the same line without end!
>
> ```per
> (defconst greeting "Ave! Your walls look tired.")
>
> (defrule
> 	(true)
> =>
> 	(chat-to-all greeting)
> )
> ```

**Vitruvius:** The condition stays true, so the rule fires every time the AI reads its rules. `(disable-self)` makes it speak once.

```per
(defconst greeting "Ave! Your walls look tired.")

(defrule
	(true)
=>
	(chat-to-all greeting)
	(disable-self)
)
```

Nothing else was touched.

---

### 47

> **They ask:** Every player starts with 3 Town Centers. I wanted one.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands {
>   terrain_type SNOW
>   land_percent 40
>   base_size 9
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   land_percent 12
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas 11
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   max_distance_to_players 0
>   number_of_objects 3
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** `number_of_objects 3` stands inside the Town Center, and the block is carried out once for every player: so each receives 3. Without that line each receives one.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain SNOW_FOREST {
  base_terrain SNOW
  land_percent 12
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

I cannot run the game, so generate it once and look.

---

### 48

> **They ask:** The Town Centers stand at the edge of the players' land and not in the middle.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
> <LAND_GENERATION>
> base_terrain GRASS
> create_player_lands {
>   terrain_type GRASS
>   land_percent 40
> }
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   min_distance_to_players 24
>   max_distance_to_players 30
> }
> create_object VILLAGER {
>   number_of_objects 3
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 6
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 8
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** The Town Center was told to stay at least 24 tiles from the middle of its own land. The town belongs in the middle, so the distance should be `max_distance_to_players 0`, with no least distance.

```rms
<PLAYER_SETUP>
random_placement
<LAND_GENERATION>
base_terrain GRASS
create_player_lands {
  terrain_type GRASS
  land_percent 40
}
<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  number_of_objects 3
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 6
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 8
  max_distance_to_players 9
}
```

I cannot run the game, so generate it once and look.

---

### 49

> **They ask:** The Town Centers stand at the edge of the players' land and not in the middle.
>
> ```rms
> create_object TOWN_CENTER {
> 	set_place_for_every_player
> 	terrain_to_place_on DLC_MANGROVESHALLOW
> 	min_distance_to_players 19
> 	max_distance_to_players 25
> }
> ```

**Vitruvius:** The Town Center was told to stay at least 19 tiles from the middle of its own land. The town belongs in the middle, so the distance should be `max_distance_to_players 0`, with no least distance.

```rms
create_object TOWN_CENTER {
	set_place_for_every_player
	terrain_to_place_on DLC_MANGROVESHALLOW
	max_distance_to_players 0
}
```

The rest stands as you wrote it.

---

### 50

> **They ask:** The Town Centers stand at the edge of the players' land and not in the middle.
>
> ```rms
> <PLAYER_SETUP>
> random_placement
>
> <LAND_GENERATION>
> base_terrain SNOW
> create_player_lands {
>   terrain_type SNOW
>   land_percent 40
>   base_size 9
> }
>
> <TERRAIN_GENERATION>
> create_terrain SNOW_FOREST {
>   base_terrain SNOW
>   land_percent 12
>   number_of_clumps 12
>   set_scale_by_groups
>   spacing_to_other_terrain_types 4
>   set_avoid_player_start_areas 11
> }
>
> <OBJECTS_GENERATION>
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   min_distance_to_players 21
>   max_distance_to_players 27
> }
> create_object VILLAGER {
>   set_place_for_every_player
>   min_distance_to_players 5
>   max_distance_to_players 7
> }
> create_object SCOUT {
>   set_place_for_every_player
>   min_distance_to_players 6
>   max_distance_to_players 8
> }
> create_object FORAGE {
>   number_of_objects 6
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 9
>   max_distance_to_players 12
> }
> create_object GOLD {
>   number_of_objects 7
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 11
>   max_distance_to_players 16
> }
> create_object STONE {
>   number_of_objects 5
>   set_tight_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 13
>   max_distance_to_players 19
> }
> create_object SHEEP {
>   number_of_objects 4
>   set_loose_grouping
>   set_gaia_object_only
>   set_place_for_every_player
>   min_distance_to_players 7
>   max_distance_to_players 9
> }
> ```

**Vitruvius:** The Town Center was told to stay at least 21 tiles from the middle of its own land. The town belongs in the middle, so the distance should be `max_distance_to_players 0`, with no least distance.

```rms
<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain SNOW
create_player_lands {
  terrain_type SNOW
  land_percent 40
  base_size 9
}

<TERRAIN_GENERATION>
create_terrain SNOW_FOREST {
  base_terrain SNOW
  land_percent 12
  number_of_clumps 12
  set_scale_by_groups
  spacing_to_other_terrain_types 4
  set_avoid_player_start_areas 11
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
create_object VILLAGER {
  set_place_for_every_player
  min_distance_to_players 5
  max_distance_to_players 7
}
create_object SCOUT {
  set_place_for_every_player
  min_distance_to_players 6
  max_distance_to_players 8
}
create_object FORAGE {
  number_of_objects 6
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 9
  max_distance_to_players 12
}
create_object GOLD {
  number_of_objects 7
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 11
  max_distance_to_players 16
}
create_object STONE {
  number_of_objects 5
  set_tight_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 13
  max_distance_to_players 19
}
create_object SHEEP {
  number_of_objects 4
  set_loose_grouping
  set_gaia_object_only
  set_place_for_every_player
  min_distance_to_players 7
  max_distance_to_players 9
}
```

I changed only that.

---

### 51

> **They ask:** The Town Centers stand at the edge of the players' land and not in the middle.
>
> ```rms
> create_object TOWN_CENTER {
>   set_place_for_every_player
>   min_distance_to_players 18
>   max_distance_to_players 24
> }
> ```

**Vitruvius:** The Town Center was told to stay at least 18 tiles from the middle of its own land. The town belongs in the middle, so the distance should be `max_distance_to_players 0`, with no least distance.

```rms
create_object TOWN_CENTER {
  set_place_for_every_player
  max_distance_to_players 0
}
```

I cannot run the game, so generate it once and look.

---

### 52

> **They ask:** The Town Centers stand at the edge of the players' land and not in the middle.
>
> ```rms
> create_object TOWN_CENTER {
> 	set_place_for_every_player
> 	min_distance_to_players 15
> 	max_distance_to_players 21
> 	actor_area 1028
> 	actor_area_radius 28
> }
> ```

**Vitruvius:** The Town Center was told to stay at least 15 tiles from the middle of its own land. The town belongs in the middle, so the distance should be `max_distance_to_players 0`, with no least distance.

```rms
create_object TOWN_CENTER {
	set_place_for_every_player
	max_distance_to_players 0
	actor_area 1028
	actor_area_radius 28
}
```

I have read it, not run it, so try it in the game.

---

### 53

> **They ask:** The Town Centers stand at the edge of the players' land and not in the middle.
>
> ```rms
> create_object TOWN_CENTER {
> 	set_place_for_every_player
> 	min_distance_to_players 20
> 	max_distance_to_players 26
> 	if REGICIDE	second_object KEEP endif
> }
> ```

**Vitruvius:** The Town Center was told to stay at least 20 tiles from the middle of its own land. The town belongs in the middle, so the distance should be `max_distance_to_players 0`, with no least distance.

```rms
create_object TOWN_CENTER {
	set_place_for_every_player
	max_distance_to_players 0
	if REGICIDE	second_object KEEP endif
}
```

Nothing else was touched.

---

[Next page](sense_v2_02.md)
