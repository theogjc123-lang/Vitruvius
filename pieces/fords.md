# Fords: shallows where a way crosses water

Section `<CONNECTION_GENERATION>`. Write a `replace_terrain` for every kind of water the way may meet: a kind that is not named stays as it is.

## 1. From GigaRandom(Standard)

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
create_connect_all_players_land {
  replace_terrain GRASS GRASS
  replace_terrain GRASS2 GRASS2
  replace_terrain GRASS3 GRASS3
  replace_terrain LEAVES LEAVES
  replace_terrain SNOW SNOW
  replace_terrain GRASS_SNOW GRASS_SNOW
  replace_terrain WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain JUNGLE GRASS
  replace_terrain SNOW_FOREST SNOW
  replace_terrain FOREST GRASS
  terrain_cost WATER 5
  terrain_cost MED_WATER 7
  terrain_cost ICE 5
  terrain_cost JUNGLE 2
  terrain_cost FOREST 2
  terrain_cost SNOW_FOREST 2
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_cost LEAVES 2
  terrain_cost SNOW 1
  terrain_cost GRASS_SNOW 1
  terrain_cost BEACH 4
  terrain_size WATER 2 1
  terrain_size ICE 2 1
  terrain_size MED_WATER 2 1
  terrain_size GRASS 0 0
  terrain_size LEAVES 0 0
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size SNOW 0 0
  terrain_size GRASS_SNOW 0 0
  terrain_size JUNGLE 3 1
  terrain_size FOREST 3 1
  terrain_size SNOW_FOREST 3 1
  terrain_size DESERT 0 0
  terrain_size ROAD2 0 0
}
```

## 2. From GigaRandom(Standard)

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of all players.

```rms
create_connect_all_players_land {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_size SHALLOW 3 1
}
```

## 3. From CM_Atoll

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
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size GRASS2 0 0
  terrain_size GRASS3 0 0
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size BAMBOO 0 0
  terrain_size PINE_FOREST 0 0
  terrain_size PALM_DESERT 0 0
  terrain_size DESERT 0 0
  terrain_size DIRT2 0 0
  terrain_size DIRT3 0 0
}
```

## 4. From AP_Agricultural(MR)

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of each team.

```rms
create_connect_teams_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  replace_terrain BEACH SHALLOW
  terrain_cost WATER 4
  terrain_cost MED_WATER 7
  terrain_cost DEEP_WATER 12
  terrain_cost FOREST 7
  terrain_cost BEACH 4
  terrain_size WATER 6 1
  terrain_size MED_WATER 6 1
  terrain_size DEEP_WATER 6 1
  terrain_size BEACH 3 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
}
```

## 5. From GigaRandom(Standard)

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
create_connect_all_lands {
  replace_terrain WATER SHALLOW
  replace_terrain MED_WATER SHALLOW
  replace_terrain DEEP_WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost MED_WATER 9
  terrain_cost DEEP_WATER 15
  terrain_cost FOREST 7
  terrain_cost PINE_FOREST 7
  terrain_cost BEACH 7
  terrain_size WATER 4 1
  terrain_size MED_WATER 4 1
  terrain_size DEEP_WATER 4 1
  terrain_size FOREST 0 0
  terrain_size PINE_FOREST 0 0
}
```

## 6. From GigaRandom(Standard)

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands that the command names.

```rms
create_connect_all_lands {
  replace_terrain JUNGLE GRASS
  replace_terrain WATER SHALLOW
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_cost JUNGLE 4
  terrain_cost BEACH 3
  terrain_cost SHALLOW 3
  terrain_cost WATER 4
  terrain_size JUNGLE 8 4
  terrain_size WATER 8 4
}
```

## 7. From real_world_texas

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

## 8. From GigaRandom(Standard)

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

## 9. From CM_Atoll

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
  terrain_cost SHALLOW 3
  terrain_cost DESERT 1
  terrain_cost DIRT 1
  terrain_cost DIRT 2
  terrain_cost DIRT 3
  terrain_cost GRASS 2
  terrain_cost BEACH 7
  terrain_size WATER 3 1
  terrain_size MED_WATER 3 1
  terrain_size DEEP_WATER 3 1
  terrain_size GRASS 0 0
  terrain_size FOREST 0 0
  terrain_size BAMBOO 0 0
  terrain_size PALM_DESERT 0 0
  terrain_size DESERT 0 0
}
```

## 10. From ZN@Frontier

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

## 11. From SYNC_Black_Forest

Where the way crosses water, the water turns to shallows, and units walk through. It joins the lands of each team.

```rms
create_connect_teams_lands {
  replace_terrain GRASS ROAD2
  replace_terrain FOREST ROAD2
  replace_terrain WATER SHALLOW
  terrain_cost WATER 7
  terrain_cost FOREST 7
  terrain_cost GRASS 3
  terrain_size WATER 1 0
  terrain_size GRASS 1 0
  terrain_size FOREST 1 0
}
```

## 12. From GigaRandom(Standard)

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
