# Fords: shallows where a way crosses water

Section `<CONNECTION_GENERATION>`. Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is.

## 1. From WiC_Golden_Hill

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

## 2. From ZN@Pag

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
create_connect_all_lands {
  replace_terrain DLC_WATER5 DLC_NEWSHALLOW
  replace_terrain WATER DLC_NEWSHALLOW
  replace_terrain MED_WATER WATER
  replace_terrain DEEP_WATER WATER
  replace_terrain DLC_WATER4 WATER
  terrain_cost DESERT 0
  terrain_cost DIRT 0
  terrain_cost SHALLOW 0
  terrain_size DLC_WATER5 6 0
}
```

## 3. From EGC_Migration_Plus

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  terrain_cost WATER 10
  terrain_cost MED_WATER 100
  terrain_size SHALLOW 4 0
}
```

## 4. From GOLDEN_ATOLL

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  terrain_size WATER 5 0
  terrain_cost WATER 3
  terrain_cost MED_WATER 10
  terrain_cost DESERT 15
}
```

## 5. From ARCHIPEL

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of each team.

```rms
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

## 6. From SYNC_Windmill

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost BAMBOO 7
  terrain_cost PALM_DESERT 7
  terrain_cost PINE_FOREST 7
  terrain_cost SHALLOW 3
  terrain_cost DESERT 1
  terrain_cost DIRT2 2
  terrain_cost DIRT3 3
  terrain_cost GRASS 2
  terrain_cost GRASS2 2
  terrain_cost GRASS3 2
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
}
```

## 7. From WiC_Yucatan_v2(MR)

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of each team.

```rms
create_connect_teams_lands {
  replace_terrain GRASS GRASS
  replace_terrain GRASS2 GRASS2
  replace_terrain GRASS3 GRASS3
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain FOREST GRASS
  replace_terrain JUNGLE GRASS3
  terrain_cost WATER 7
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 7
  terrain_cost FOREST 4
  terrain_cost JUNGLE 4
  terrain_cost GRASS 2
  terrain_cost BEACH 4
  terrain_size WATER 2 1
  terrain_size MED_WATER 2 1
  terrain_size DEEP_WATER 2 1
  terrain_size GRASS 1 0
  terrain_size GRASS2 1 0
  terrain_size GRASS3 1 0
  terrain_size FOREST 2 1
  terrain_size JUNGLE 2 1
}
```

## 8. From ZN@Frontier

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  terrain_cost WATER 7
  terrain_size WATER 3 1
  replace_terrain MED_WATER SHALLOW
  terrain_cost MED_WATER 11
  terrain_size MED_WATER 2 0
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost DEEP_WATER 15
  terrain_size DEEP_WATER 1 0
}
```

## 9. From ALIGATOR

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain PINE_FOREST SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size PINE_FOREST 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
}
```

## 10. From real_world_texas

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 1
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost PALM_DESERT 7
  terrain_cost SNOW_FOREST 7
  terrain_cost JUNGLE 7
  terrain_cost SHALLOW 3
  terrain_cost DESERT 2
  terrain_cost DIRT 2
  terrain_cost DIRT2 2
  terrain_cost DIRT3 2
  terrain_cost DIRT_SNOW 2
  terrain_cost GRASS 2
  terrain_cost GRASS2 2
  terrain_cost GRASS3 2
  terrain_cost GRASS_SNOW 2
  terrain_cost SNOW 2
  terrain_cost BEACH 7
  terrain_size WATER 2 1
  terrain_size MED_WATER 2 1
  terrain_size DEEP_WATER 2 1
  terrain_size GRASS 0 0
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size GRASS_SNOW 0 0
  terrain_size SNOW 0 0
  terrain_size DIRT 0 0
  terrain_size DIRT2 0 0
  terrain_size DIRT3 0 0
  terrain_size DIRT_SNOW 0 0
  terrain_size SNOW_FOREST 0 0
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
  terrain_size PALM_DESERT 0 0
  terrain_size JUNGLE 0 0
  terrain_size DESERT 0 0
}
```

## 11. From WSVG_Arena

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain FOREST GRASS
  replace_terrain PINE_FOREST GRASS
  replace_terrain BAMBOO GRASS
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost BAMBOO 7
  terrain_cost PALM_DESERT 7
  terrain_cost PINE_FOREST 7
  terrain_cost SHALLOW 3
  terrain_cost DESERT 1
  terrain_cost DIRT2 2
  terrain_cost DIRT3 3
  terrain_cost GRASS 2
  terrain_cost GRASS2 2
  terrain_cost GRASS3 2
  terrain_cost BEACH 7
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size GRASS 0 0
  terrain_size FOREST 6 1
  terrain_size BAMBOO 6 1
  terrain_size PINE_FOREST 6 1
  terrain_size PALM_DESERT 0 0
  terrain_size DESERT 0 0
  terrain_size DIRT2 0 0
  terrain_size DIRT3 0 0
}
```

## 12. From WiC_Golden_Hill

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost GRASS 2
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
}
```
