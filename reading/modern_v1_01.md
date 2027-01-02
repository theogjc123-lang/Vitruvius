# Modern maps by others, page 1 of 1

### 1

> **They ask:** I want a tower in the middle of the map that belongs to nobody and shoots at everyone.

**Vitruvius:** A tower of Gaia normally does not fight. TechChariot takes a unit that does, the hero 686, and dresses him as a tower: picture, name, size, hit points, arrows. His speed is 0, so he cannot walk away.

Two more objects help: one that is seen through the fog, and one that makes the white dot on the small map.

> *[File of 18,989 characters, whole in the lesson itself.]*

The script is by TechChariot, published under the MIT licence. Keep the name in it if you pass it on. I have changed one word at 15 places: `min_distance_map_edge` is not in the guide, `min_distance_to_map_edge` is.

---

### 2

> **They ask:** I want sudden death on my map: lose your Town Center and you are out. No data mod, and not as a lobby setting.

**Vitruvius:** A real map can do that. TechChariot has shown a beautiful way:

1. With each Town Center stands an **invisible object** (1291).
2. `guard_state` with the flag 1 says: whoever no longer has this object, loses.
3. When a Town Center falls, it leaves a **Saboteur** where others leave rubble (`ATTR_BLOOD_ID 706`). He has no hit points, bursts at once and silently, and destroys the invisible object.
4. Nobody can build a second Town Center, for its technology (187) is switched off.

> *[File of 8,840 characters, whole in the lesson itself.]*

The script is by TechChariot, published under the MIT licence. Keep the name in it if you pass it on.

> **They ask:** I want to use the same thing in my own map. What exactly must I take over?

**Vitruvius:** Four pieces:

- the block from `/* Initializing Objects */` to the line that disables `TC_TECH`. It belongs into `<PLAYER_SETUP>`.
- your Town Center must bring the object along:

```
create_object TOWN_CENTER { set_place_for_every_player find_closest second_object SPECIAL_OBJECT }
```

- nothing else on your map may give players another Town Center.
- `#const ROCK2` and the blocks about trade and rocks are his own taste. You do not need them.

The important word is `second_object`. Without it nobody has the invisible object, and then `guard_state` would let everyone lose at the beginning.

---

### 3

> **They ask:** Can an rms calculate sine and cosine? I want to place things on a circle.

**Vitruvius:** Yes, and Travis Westura has shown how. The game only knows `+ - * / %`, so he uses an old approximation by the Indian mathematician Bhaskara: for 0 to 180 degrees, sin x is about 4x(180 - x) / (40500 - x(180 - x)).

```
/*
 * This script uses an approximation to the sine function to compute values of
 * sine and cosine. This formula is an approximation for x in [0, 180] degrees:
 *     4x(180 - x) / (40500 - x(180 - x)).
 * See this Wikipedia page for details about the approximation formula:
 * https://en.wikipedia.org/wiki/Bh%C4%81skara_I%27s_sine_approximation_formula
 *
 * The cosine is calculated using the same formula.
 *
 * The map script shows output in two ways:
 * - Player resources:
 *   - Wood: The angle in degrees.
 *   - Food: The cosine of the angle, multiplied by 10000.
 *   - Gold: The sine of the angle, multiplied by 10000.
 * - The location of the Flag around the center, at a position determined by
 *   the computed cosine and sine values.
 */

#const DEGREES rnd(-10000,10000) /* Argument of the sine and cosine. */

/* sin(DEGREES) */
#const R (DEGREES % 360 + 360 % 360 * -1 + 180)
#const S (R * 2 + 1 % 2)
#const P (180 * S - R * R)
#const D (40500 - P)
#const SIN (S * 4 * P / D)

/* cos(DEGREES) */
#const CR (270 - R % 360 * -1 + 180)
#const CS (CR * 2 + 1 % 2)
#const CP (180 * CS - CR * CR)
#const CD (40500 - CP)
#const COS (CS * 4 * CP / CD)

#const RADIUS 20 /* Radius at which to place the Flag. */
#const CENTER 59 /* Center of the Scout-Flag circle for a Tiny-sized map. */
#const X (RADIUS * COS + CENTER) /* X coordinate of the Flag. */
#const Y (RADIUS * SIN + CENTER) /* Y coordinate of the Flag. */

<PLAYER_SETUP>
direct_placement

/* Clears the starting resources. */
effect_amount MOD_RESOURCE AMOUNT_STARTING_WOOD ATTR_ADD -200
effect_amount MOD_RESOURCE AMOUNT_STARTING_FOOD ATTR_ADD -200
effect_amount MOD_RESOURCE AMOUNT_STARTING_GOLD ATTR_ADD -100
effect_amount MOD_RESOURCE AMOUNT_STARTING_STONE ATTR_ADD -200

effect_amount MOD_RESOURCE AMOUNT_STARTING_WOOD ATTR_ADD DEGREES
effect_amount MOD_RESOURCE AMOUNT_STARTING_FOOD ATTR_ADD (COS * 10000)
effect_amount MOD_RESOURCE AMOUNT_STARTING_GOLD ATTR_ADD (SIN * 10000)
/* effect_amount MOD_RESOURCE AMOUNT_STARTING_STONE ATTR_ADD 0 */

<LAND_GENERATION>
base_terrain GRASS
create_land {
  terrain_type GRASS
  land_position 50 50
  assign_to_player 1
}

<OBJECTS_GENERATION>
create_actor_area CENTER CENTER 1 0
create_actor_area X Y 2 0

create_object SCOUT {
  set_place_for_every_player
  actor_area_to_place_in 1
}

create_object FLAG_A {
  actor_area_to_place_in 2
}
```

The map is a demonstration for a Tiny map: the wood you own is the angle, the food and gold are cosine and sine times 10000, and the flag stands at the place that results.

The script is by Travis Westura, published under the MIT licence. Keep the name in it if you pass it on.

> **They ask:** Why does he write (S * 4 * P / D) and not 4 * P / D * S?

**Vitruvius:** Both would be the same here, for there are only multiplications and a division. What matters is what he does **not** write: brackets within brackets, which the game does not allow, and a sum behind a product, which it would calculate in the wrong order.

That is why he cuts the formula into small named pieces, `R`, `S`, `P` and `D`. Each is one pair of brackets, and each is calculated strictly from left to right. `S` is the sign: 1 for the first half of the circle and -1 for the second.

---

[Back to the list](README.md)
