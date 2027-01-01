# Ways through the woods

Section `<CONNECTION_GENERATION>`. Each kind of forest on your map wants a line of its own here.

## 1. From ZN@DesertOases

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_players_land {
  replace_terrain JUNGLE LEAVES
  terrain_cost JUNGLE 4294967296
  terrain_cost GRASS2 0
  terrain_size JUNGLE 3 0
}
```

## 2. From ZN@RiceTerraces

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_lands {
  replace_terrain DLC_MANGROVEFOREST RICE_FARM_66%
  terrain_cost DLC_MANGROVEFOREST 15
  terrain_size DLC_MANGROVEFOREST 5 0
}
```

## 3. From ZN@BR_ForestNothing

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_to_nonplayer_land {
  replace_terrain FOREST SNOW_FOREST
}
```

## 4. From FAKESAFETY

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_lands {
  replace_terrain FOREST GRASS
  terrain_cost FOREST 7
  terrain_size FOREST 4 1
}
```

## 5. From REVERSE_ARENA

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_teams_lands {
  replace_terrain BAMBOO GRASS3
  replace_terrain GRASS3 GRASS3
  terrain_cost BAMBOO 100
  terrain_cost GRASS3 1
  terrain_size GRASS3 3 0
}
```

## 6. From Sandbank

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_players_land {
  replace_terrain DLC_MANGROVEFOREST DLC_NEWSHALLOW
  replace_terrain DLC_MANGROVESHALLOW DLC_NEWSHALLOW
  terrain_cost DLC_MANGROVEFOREST 4
  terrain_cost DLC_MANGROVESHALLOW 6
  terrain_size DLC_MANGROVEFOREST 2 1
  terrain_size DLC_MANGROVESHALLOW 2 1
}
```

## 7. From ACER

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_lands {
  replace_terrain PINE_FOREST GRASS
  terrain_cost PINE_FOREST 7
  terrain_size PINE_FOREST 8 1
}
```

## 8. From SYNC_Black_Forest

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_players_land {
  replace_terrain FOREST GRASS
  terrain_cost FOREST 2
  terrain_size FOREST 4 1
}
```

## 9. From WiC_Yucatan_v2(MR)

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_players_land {
  replace_terrain GRASS GRASS
  replace_terrain GRASS2 GRASS2
  replace_terrain GRASS3 GRASS3
  replace_terrain FOREST GRASS3
  replace_terrain JUNGLE GRASS3
  terrain_cost FOREST 2
  terrain_cost JUNGLE 2
  terrain_cost GRASS 1
  terrain_cost GRASS2 1
  terrain_cost GRASS3 1
  terrain_size FOREST 2 1
  terrain_size JUNGLE 2 1
  terrain_size GRASS 1 0
  terrain_size GRASS2 1 0
  terrain_size GRASS3 1 0
}
```

## 10. From PACIFIC_BEACH

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_lands {
  replace_terrain JUNGLE GRASS2
  terrain_size JUNGLE 2 0
  terrain_cost JUNGLE 3
}
```

## 11. From Mangrove_Jungle

Wherever the way meets a wood, the trees give place to open ground.

```rms
create_connect_all_players_land {
  replace_terrain DLC_MANGROVEFOREST DLC_NEWSHALLOW
  replace_terrain DLC_MANGROVESHALLOW DLC_NEWSHALLOW
  replace_terrain DLC_JUNGLEGRASS DLC_NEWSHALLOW
  terrain_cost DLC_MANGROVEFOREST 4
  terrain_cost DLC_JUNGLEGRASS 4
  terrain_cost DLC_MANGROVESHALLOW 4
  terrain_size DLC_MANGROVEFOREST 3 0
  terrain_size DLC_MANGROVESHALLOW 3 0
  terrain_size DLC_JUNGLEGRASS 3 0
}
```
