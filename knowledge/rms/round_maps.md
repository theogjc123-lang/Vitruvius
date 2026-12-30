# Making a map functionally round

Learned from HenkDeSuperNerd's **Random World** (`rms/misc/Random World*.rms`: v1 04-2024, v2 05-2024, v3 and frozen 06-2024). Line numbers refer to `Random World_v3.2 (frozen).rms`. The game has no "round map" command. A map is always square, so the script makes everything outside a circle unusable.

**Field experience from Iulius:** this is the only method that has truly worked in the game. Other models tried techniques of their own and failed; each point has to be mapped out specifically. Do not invent a shortcut.

## The trick: a dam and a flood
1. **Dam** (lines 203 on): over 200 tiny `create_land` pieces sit on a circle, given by `land_position`. Each has `base_size` 4 or 5 and `number_of_tiles 1`, so it barely grows. Neighbours overlap and form a closed ring.
2. **Flood** (lines 441 to 468): four lands start in the corners with `land_percent 100`. Each tries to cover the map, but land cannot grow over other land, so the ring stops them.
3. **Why it works:** the guide says every land's starting square is placed first, and only then do all lands grow together. The dam is therefore complete before the flood moves.
4. **Why continents stay inside:** lands without a position never start in the corners, unless `generate_mode 1` is used.

## Making it work in play
- **A marker terrain.** The ring and corners are `MED_WATER`; the rest is `WATER`. Later steps can therefore find "outside" by terrain alone.
- **Unusable outside.** Terrain steps turn the outside into `DLC_BLACK`, keeping a gap from the playable sea. The frozen version uses ice, then rock, then black.
- **A rock outline.** Terrain blockers (object 1613) on the black mark it as actor area 50002. In the ordinary version, `ROCK` then goes on `BEACH` only within areas 50002 and 50003.
- **Players on a circle.** `circle_radius 46 0` or `47 0` puts starts near the rim.
- **Larger square.** A circle fills about 79% of its square, so the author enlarges the map by about 20% with `override_map_size`.

## A likely flaw to avoid
`land_position` is a percentage, so gaps between pieces widen on bigger maps while `base_size` stays in tiles. In version 3 one piece seems to be missing between `73 5` and `76 5`. Our model finds no leak up to size 370, but one at 400, the size used for Ludicrous. This is a prediction from a model, not something seen in the game.

**Rule:** the step between neighbours, in tiles, must not exceed the sum of their `base_size` values plus one. Test the largest size, and use larger pieces there.

## Our example
`scripts/make_round_map.py` writes `maps/orbis/Orbis.rms`, an original round land map, after testing the ring at every official size. Not yet played in the game.
