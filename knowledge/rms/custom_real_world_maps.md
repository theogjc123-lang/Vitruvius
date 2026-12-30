# Making a custom real-world map

Applies to **The Conquerors with UserPatch 1.4 or later**. Summarised from `ZipRmsFiles.txt` in the
[UserPatch 1.5 download](https://userpatch.aiscripters.net/) and its release notes.
**Not yet confirmed for Definitive Edition**, and not yet tested in the game by this project.

A real-world map is a pair: a **scenario (`.scx`) that holds the land**, and a **script (`.rms`) that decorates it**.
That is why `real_world_italy.rms` has no `<LAND_GENERATION>` section.

## The package

- Name it `ZR@YourMapName.rms`. The `ZR@` prefix is required.
- It is a zip file made with **no compression** ("store") and **no folders** inside.
- It holds exactly one `.rms`, optionally one `.scx`, and optionally terrain graphics `15000.slp` to `15049.slp`.
- It goes in the game's `Random` folder and appears in the Custom map list.

## Method 1: starting positions in the scenario

- The script has no `<LAND_GENERATION>` section.
- The scenario holds one Town Center per player, and no other player objects.
- Trees, gold and other neutral objects may be placed in the scenario.
- With fewer than 8 starting positions, the Team Together option must be on.

## Method 2: starting positions in the script

- The scenario holds no Town Centers.
- The script defines `#const REAL_TERRAIN -1`, uses `direct_placement` in `<PLAYER_SETUP>`,
  and `base_terrain REAL_TERRAIN` in `<LAND_GENERATION>`.
- Each player gets a `create_land` with `assign_to_player` and `land_position` (percentages across the map).
- `if 2_PLAYER_GAME`, `if 8_PLAYER_GAME` and so on allow a layout per player count.

## Limits

- The scenario editor can generate only the script half of a `ZR@` map, so the full map must be tested in a game.
- The 32 `ZR@` packages in `Reference/` contain no `.scx`, so none is a worked example of a real-world map.

## Definitive Edition

Zetnus's guide lists zipped `ZR@` maps as UserPatch only. In DE, use `direct_placement` and many `create_land` pieces with `land_position`; `Stranded.rms` and `ZN@Sheepfold.rms` draw shapes this way. Not tested in the game by this project.
