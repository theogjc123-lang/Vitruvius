# The Atlas Project (TAP)

Iulius's map, dreamed of more than a year ago, and the reason Vitruvius was conceived. This page gathers what the old prompts say, so that the design comes from them. Numbers in brackets are lines of the old `VitruviusAI.jsonl`. **Nothing here has been built.**

## What the prompts ask for
| Idea | Source |
|---|---|
| Ice in the north, jungle at the equator, desert in the south | 529, 397, 138 |
| Positions suggested: north 0-20, centre 40-60 (0-100 scale) | 529, 397 |
| Savannah as a transition between jungle and desert | 138 |
| Snow that thins into grass, not a hard edge | 428 |
| Animals that keep to their own biome | Iulius, in conversation |
| Polar units faster in the north (example: a map called Scythia, limit 18, speed x1.15) | 495 |
| Tropical south: shipwrecks become "Golden Galleon Wrecks" | 258, 434 |
| Rare Ibex for players with a "Hunting License" | 85 |
| Eight climate looks: tropical, desert, temperate, continental, boreal, polar, alpine, arid | 394 |
| Roman roads: Via Appia | 399, 543 |

## Why the old bands could not work
Lines 138, 428 and 529 put `top_border`, `bottom_border` or `land_position` inside `create_terrain`. In our command table those belong to land generation only, so `create_terrain` cannot be told where on the map to go. All three lines are marked for repair.

## A sound approach (to be tested)
1. **Draw the bands as lands.** Lands do accept positions. Write each point out, as Random World does for its ring.
2. **Give each band its own marker terrain.** Later steps find a band by its terrain, as Random World finds "outside".
3. **Terrain steps work inside one band**, by naming its marker as `base_terrain`: forests, patches and soft edges.
4. **Animals start in their band** with `terrain_to_place_on`.
5. **North is the top corner of the diamond**, position 99 0. A true climate band therefore runs along a diagonal, not along Y as the old prompts assumed.

## Open questions
- **Will animals stay?** A map script only decides where they start. Keeping them there may need natural barriers or XS. `xsGetUnitPosition` exists, so XS can read where a unit is.
- **Replacement rules** (258, 85, 366) use a file called `objreplacement.json`. We have not confirmed that the game reads such a file, or its fields.
- **Oceans and continents:** should bands cross separate continents, as on a globe?

## Scale
Random World v2 has 3,066 lines and v3 has 3,754. The longest map in the collection, `MountainRange.rms`, has 23,554. A map this long should be generated and tested section by section, not written in one breath.
