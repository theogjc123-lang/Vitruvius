# The workshop: from the plan to a part of the map, page 29 of 29

### 387

> **They ask:** We build a map script together, part by part. The wish: wolf hill
>
> The plan:
> Theme: As the wish says
> Players: in a circle
> Lands: drygrass everywhere; a leaves land of 80 percent, 3 steps high; one drygrass land of 6 percent for every player
> Heights: a few gentle hills
> Forests: forestautumn of 3 percent in 180 clumps on leaves
> Ground: patches of dirt in the grass
> Roads and fords: all players can reach each other
> Town: one Town Center, villagers, a scout and sheep
> Near resources: berries, gold, stone, boars and deer
> Far resources: more gold and stone, and five relics
> Wild things: 4 hawks, more on larger maps
>
> Already on the map: the ground is not yet laid.
>
> The words of `<LAND_GENERATION>`:
> - `base_terrain`
> - `create_player_lands` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
> - `create_land` may hold: terrain_type TYPE; land_percent %; base_size N; set_circular_base; land_position % %; circle_radius % %; left_border %; right_border %; top_border %; bottom_border %; border_fuzziness %; clumping_factor N; base_elevation N; zone N; set_zone_by_team; set_zone_randomly; other_zone_avoidance_distance N; min_placement_distance N; land_id N
>
> Examples from real maps. Learn the form; the choice must fit the plan:
> From the map Alpine Lakes:
> ```rms
> <LAND_GENERATION>
>
> base_terrain DLC_DRYGRASS
>
> create_player_lands
> {
> terrain_type SNOW
>   land_percent 24
>   base_size 12
>   border_fuzziness 20
> clumping_factor 6
> left_border 12
> right_border 12
> top_border 12
> bottom_border 12
> other_zone_avoidance_distance 14
> base_elevation 7
> set_zone_by_team
> }
>
>
> /* *********************************** */
> ```
> From the map SYNC_Golden_Crater:
> ```rms
> <LAND_GENERATION>
>
> base_terrain DIRT
>
> create_player_lands
> {
> terrain_type DIRT
> land_percent 100
> base_size 15
> base_elevation 6
> clumping_factor 15
> border_fuzziness 5
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
>
> create_land
> {
> terrain_type LEAVES
> land_percent 100
> top_border 36
> bottom_border 36
> right_border 36
> left_border 36
> }
> ```
>
> Now write part 2 of 10 and nothing else: first `base_terrain`, then the land of the players with `create_player_lands`, then every other land of the plan with `create_land`, each with its own `land_id` from 11 upwards. The plan says: drygrass everywhere; a leaves land of 80 percent, 3 steps high; one drygrass land of 6 percent for every player
>
> Give one ```rms block that begins with `<LAND_GENERATION>`, with a short remark above each command that says what it is for, such as `/* one land for every player */`. No words outside the block.

**Vitruvius:** ```rms
<LAND_GENERATION>
/* drygrass everywhere */
base_terrain DLC_DRYGRASS

/* a leaves land of 80 percent, 3 steps high */
create_land {
  terrain_type LEAVES
  land_percent 80
  left_border 24
  right_border 24
  top_border 24
  bottom_border 24
  border_fuzziness 14
  base_elevation 3
}

/* one drygrass land of 6 percent for every player */
create_player_lands {
  terrain_type DLC_DRYGRASS
  land_percent 6
  base_size 12
  border_fuzziness 1
  clumping_factor 15
  left_border 8
  right_border 8
  top_border 8
  bottom_border 8
  other_zone_avoidance_distance 0
  base_elevation 0
  set_zone_by_team
  circle_radius 31
}
```

---

[Back to the list](README.md)
