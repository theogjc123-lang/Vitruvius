# What does not exist, and what does, page 1 of 1

### 1

> **They ask:** how do i use create_lake

**Vitruvius:** There is no `create_lake` in random map scripts. Make a small land with `create_land` and give it water as its `terrain_type`, or scatter ponds with `create_terrain`.

---

### 2

> **They ask:** What does `create_forest` do in a random map script?

**Vitruvius:** No, `create_forest` does not exist. A forest is a terrain: `create_terrain FOREST`, with `land_percent` for how much and `number_of_clumps` for how many woods.

---

### 3

> **They ask:** Where does `create_mountain` go in my .rms?

**Vitruvius:** `create_mountain` is not a real name; I find it nowhere in random map scripts. Height comes from `create_elevation`, under `<ELEVATION_GENERATION>`. The number after it is the greatest height.

---

### 4

> **They ask:** Is `create_hill` a real map command?

**Vitruvius:** I know of no `create_hill`, and I will not invent one for you. Use `create_elevation`, with `number_of_tiles` and `number_of_clumps` inside it.

---

### 5

> **They ask:** my friend told me about create_road for maps, how does it work

**Vitruvius:** No such thing as `create_road`, I am afraid. Roads are connections, such as `create_connect_all_players_land`, with `replace_terrain` to lay the road over grass.

---

### 6

> **They ask:** how do i use create_bridge

**Vitruvius:** `create_bridge` does not exist in random map scripts. Connect the lands instead, and let `replace_terrain` turn the water on the way into shallows.

---

### 7

> **They ask:** What does `create_wall` do in a random map script?

**Vitruvius:** There is no `create_wall` in random map scripts. Walls are objects: `create_object WALL` with `set_place_for_every_player` and equal `min_distance_to_players` and `max_distance_to_players`.

---

### 8

> **They ask:** Where does `create_town` go in my .rms?

**Vitruvius:** No, `create_town` does not exist. A town is two things: land from `create_player_lands`, then objects such as `create_object TOWN_CENTER`.

---

### 9

> **They ask:** Is `create_island` a real map command?

**Vitruvius:** `create_island` is not a real name; I find it nowhere in random map scripts. Set `base_terrain` to water, and every `create_land` you add becomes an island.

---

### 10

> **They ask:** my friend told me about create_beach for maps, how does it work

**Vitruvius:** I know of no `create_beach`, and I will not invent one for you. The shore is chosen by `beach_terrain`, inside `create_terrain`.

---

### 11

> **They ask:** how do i use create_cliff

**Vitruvius:** No such thing as `create_cliff`, I am afraid. Cliffs have no block of their own. You set `min_number_of_cliffs` and `max_number_of_cliffs` under `<CLIFF_GENERATION>`.

---

### 12

> **They ask:** What does `create_ocean` do in a random map script?

**Vitruvius:** `create_ocean` does not exist in random map scripts. Set `base_terrain` to water before you make any land. The sea is then whatever the lands leave uncovered.

---

### 13

> **They ask:** Where does `create_unit` go in my .rms?

**Vitruvius:** There is no `create_unit` in random map scripts. Units and buildings alike are placed with `create_object`.

---

### 14

> **They ask:** Is `create_gold` a real map command?

**Vitruvius:** No, `create_gold` does not exist. Gold is an object: `create_object GOLD`, with `number_of_objects` inside.

---

### 15

> **They ask:** my friend told me about set_map_size for maps, how does it work

**Vitruvius:** `set_map_size` is not a real name; I find it nowhere in random map scripts. The lobby sets the size. To override it there is `override_map_size`, under `<PLAYER_SETUP>`.

---

### 16

> **They ask:** how do i use land_size

**Vitruvius:** I know of no `land_size`, and I will not invent one for you. Use `land_percent` for a share of the map, or `number_of_tiles` for an exact area.

---

### 17

> **They ask:** What does `land_shape` do in a random map script?

**Vitruvius:** No such thing as `land_shape`, I am afraid. You shape a land with `border_fuzziness`, `clumping_factor` and the four borders, such as `left_border`.

---

### 18

> **They ask:** Where does `forest_density` go in my .rms?

**Vitruvius:** `forest_density` does not exist in random map scripts. Raise `land_percent` for more forest. Lower `number_of_clumps` to gather it into fewer, deeper woods.

---

### 19

> **They ask:** Is `number_of_trees` a real map command?

**Vitruvius:** There is no `number_of_trees` in random map scripts. Count tiles instead: `number_of_tiles`, inside `create_terrain`.

---

### 20

> **They ask:** my friend told me about number_of_lakes for maps, how does it work

**Vitruvius:** No, `number_of_lakes` does not exist. If the lakes are made with `create_terrain`, then `number_of_clumps` is the count.

---

### 21

> **They ask:** how do i use hill_height

**Vitruvius:** `hill_height` is not a real name; I find it nowhere in random map scripts. The height is the number written after `create_elevation`.

---

### 22

> **They ask:** What does `distance_to_enemy` do in a random map script?

**Vitruvius:** I know of no `distance_to_enemy`, and I will not invent one for you. Distance is measured from every player's start, with `min_distance_to_players` and `max_distance_to_players`.

---

### 23

> **They ask:** Where does `avoid_players` go in my .rms?

**Vitruvius:** No such thing as `avoid_players`, I am afraid. For terrain there is `set_avoid_player_start_areas`; for objects, `min_distance_to_players`.

---

### 24

> **They ask:** Is `place_in_center` a real map command?

**Vitruvius:** `place_in_center` does not exist in random map scripts. For a land, use `land_position 50 50`.

---

### 25

> **They ask:** my friend told me about starting_units for maps, how does it work

**Vitruvius:** There is no `starting_units` in random map scripts. Every starting unit is an object: `create_object` with `set_place_for_every_player`.

---

### 26

> **They ask:** how do i use set_weather

**Vitruvius:** No, `set_weather` does not exist. There is `weather_type`, under `<PLAYER_SETUP>`.

---

### 27

> **They ask:** What does `random_terrain` do in a random map script?

**Vitruvius:** `random_terrain` is not a real name; I find it nowhere in random map scripts. Choose by lot with `start_random`, `percent_chance` and `end_random`, and define the terrain in each branch.

---

### 28

> **They ask:** Where does `resource_amount` go in my .rms?

**Vitruvius:** I know of no `resource_amount`, and I will not invent one for you. For more piles or more in a pile, `number_of_objects`. For richer ones, `resource_delta`.

---

### 29

> **They ask:** Is `circle_placement` a real map command?

**Vitruvius:** No such thing as `circle_placement`, I am afraid. For lands, `circle_radius` sets the ring on which players stand. For objects, `set_circular_placement`.

---

### 30

> **They ask:** my friend told me about connect_all_players for maps, how does it work

**Vitruvius:** `connect_all_players` does not exist in random map scripts. The full name is `create_connect_all_players_land`.

---

### 31

> **They ask:** how do i use island_size

**Vitruvius:** There is no `island_size` in random map scripts. Give each `create_land` its own `land_percent` or `number_of_tiles`.

---

### 32

> **They ask:** What does `set_team_position` do in a random map script?

**Vitruvius:** No, `set_team_position` does not exist. `grouped_by_team`, under `<PLAYER_SETUP>`, seats partners side by side.

---

### 33

> **They ask:** Where does `player_distance` go in my .rms?

**Vitruvius:** `player_distance` is not a real name; I find it nowhere in random map scripts. `circle_radius` moves the players out from the centre or in towards it.

---

### 34

> **They ask:** Is `object_distance` a real map command?

**Vitruvius:** I know of no `object_distance`, and I will not invent one for you. Between groups of the same object, use `min_distance_group_placement`.

---

### 35

> **They ask:** my friend told me about spawn_animals for maps, how does it work

**Vitruvius:** No such thing as `spawn_animals`, I am afraid. Sheep, deer and wolves are objects like the rest: `create_object SHEEP`, for one.

---

### 36

> **They ask:** how do i use #include_map

**Vitruvius:** `#include_map` does not exist in random map scripts. The real ones are `#include_drs`, for a map file, and `#includeXS`, for a script.

---

### 37

> **They ask:** What does `xsKillUnit` do?

**Vitruvius:** There is no `xsKillUnit` in XS. `xsRemoveUnit` takes a unit away.

---

### 38

> **They ask:** how do i call xsGetGold

**Vitruvius:** No, `xsGetGold` does not exist. Gold is an attribute of the player: `xsPlayerAttribute(1, cAttributeGold)`.

---

### 39

> **They ask:** Is there an XS function named `xsSetGold`?

**Vitruvius:** `xsSetGold` is not a real name; I find it nowhere in XS. Use `xsSetPlayerAttribute(1, cAttributeGold, 500)`.

---

### 40

> **They ask:** Which arguments go into `xsAddFood`, and in what order?

**Vitruvius:** I know of no `xsAddFood`, and I will not invent one for you. Read the old amount with `xsPlayerAttribute`, add to it, and store it with `xsSetPlayerAttribute`.

---

### 41

> **They ask:** can i use xsWait in my script

**Vitruvius:** No such thing as `xsWait`, I am afraid. XS does not pause. Put the later work in a rule, and set its `minInterval` to the seconds you want.

---

### 42

> **They ask:** What does `xsSleep` do?

**Vitruvius:** `xsSleep` does not exist in XS. Nothing in XS sleeps. Use a rule with a `minInterval`.

---

### 43

> **They ask:** how do i call xsPrint

**Vitruvius:** There is no `xsPrint` in XS. `xsChatData` writes to the chat, and can show a number with `%d`.

---

### 44

> **They ask:** Is there an XS function named `xsSpawnUnit`?

**Vitruvius:** No, `xsSpawnUnit` does not exist. `xsCreateUnit` makes one unit.

---

### 45

> **They ask:** Which arguments go into `xsDamageUnit`, and in what order?

**Vitruvius:** `xsDamageUnit` is not a real name; I find it nowhere in XS. Read its health with `xsGetUnitHitpoints`, subtract, and write it back with `xsSetUnitHitpoints`.

---

### 46

> **They ask:** can i use xsTeleportUnit in my script

**Vitruvius:** I know of no `xsTeleportUnit`, and I will not invent one for you. `xsSetUnitPosition` moves a unit at once.

---

### 47

> **They ask:** What does `xsGetUnitCount` do?

**Vitruvius:** No such thing as `xsGetUnitCount`, I am afraid. `xsGetObjectCount` counts a player's objects of one kind.

---

### 48

> **They ask:** how do i call xsRandom

**Vitruvius:** `xsRandom` does not exist in XS. There are `xsGetRandomNumber`, `xsGetRandomNumberMax` and `xsGetRandomNumberLH`.

---

### 49

> **They ask:** Is there an XS function named `xsGetMapSize`?

**Vitruvius:** There is no `xsGetMapSize` in XS. There are two halves of it: `xsGetMapWidth` and `xsGetMapHeight`.

---

### 50

> **They ask:** Which arguments go into `xsArrayPush`, and in what order?

**Vitruvius:** No, `xsArrayPush` does not exist. An array does not grow by itself. Enlarge it with `xsArrayResizeInt`, then fill the last place with `xsArraySetInt`.

---

### 51

> **They ask:** can i use xsArrayLength in my script

**Vitruvius:** `xsArrayLength` is not a real name; I find it nowhere in XS. The name is `xsArrayGetSize`.

---

### 52

> **They ask:** What does `xsArrayCreate` do?

**Vitruvius:** I know of no `xsArrayCreate`, and I will not invent one for you. Each kind has its own: `xsArrayCreateInt`, `xsArrayCreateFloat`, `xsArrayCreateString` and so on.

---

### 53

> **They ask:** how do i call xsSendChat

**Vitruvius:** No such thing as `xsSendChat`, I am afraid. `xsChatData` sends the message.

---

### 54

> **They ask:** Is there an XS function named `xsGetUnitHP`?

**Vitruvius:** `xsGetUnitHP` does not exist in XS. It is spelled out: `xsGetUnitHitpoints`.

---

### 55

> **They ask:** Which arguments go into `xsFireTrigger`, and in what order?

**Vitruvius:** There is no `xsFireTrigger` in XS. XS cannot fire a trigger by name. In a scenario, set a variable with `xsSetTriggerVariable` and let the trigger wait for it.

---

### 56

> **They ask:** can i use xsEndGame in my script

**Vitruvius:** No, `xsEndGame` does not exist. I know of no function that ends the game. In a scenario, let a trigger declare the victory.

---

### 57

> **They ask:** What does `xsGetPopulation` do?

**Vitruvius:** `xsGetPopulation` is not a real name; I find it nowhere in XS. I would count what you need with `xsGetObjectCount`.

---

### 58

> **They ask:** how do i call xsDistance

**Vitruvius:** I know of no `xsDistance`, and I will not invent one for you. Make the difference of the two positions, then take its `xsVectorLength`.

---

### 59

> **They ask:** Is there an XS function named `xsPlaySound`?

**Vitruvius:** No such thing as `xsPlaySound`, I am afraid. I know of no function in XS that plays a sound. In a scenario, a trigger can.

---

### 60

> **They ask:** Which arguments go into `xsSetUnitOwner`, and in what order?

**Vitruvius:** `xsSetUnitOwner` does not exist in XS. I know of none that hands a unit to another player. `xsGetUnitOwner` only reads the owner.

---

### 61

> **They ask:** can i use xsGetSeconds in my script

**Vitruvius:** There is no `xsGetSeconds` in XS. `xsGetGameTime` gives the time in the game.

---

### 62

> **They ask:** What does `xsStartRule` do?

**Vitruvius:** No, `xsStartRule` does not exist. `xsEnableRule` wakes a rule by its name.

---

### 63

> **They ask:** how do i call xsStopRule

**Vitruvius:** `xsStopRule` is not a real name; I find it nowhere in XS. `xsDisableRule` stops one by name, and `xsDisableSelf` stops the rule that calls it.

---

### 64

> **They ask:** Is there an XS function named `xsIsPlayerAlive`?

**Vitruvius:** I know of no `xsIsPlayerAlive`, and I will not invent one for you. `xsGetPlayerInGame` tells you whether a player is still in the game.

---

### 65

> **They ask:** Which arguments go into `xsResearch`, and in what order?

**Vitruvius:** No such thing as `xsResearch`, I am afraid. The full name is `xsResearchTechnology`.

---

### 66

> **They ask:** can i use xsGetCivilization in my script

**Vitruvius:** `xsGetCivilization` does not exist in XS. The full name is `xsGetPlayerCivilization`.

---

### 67

> **They ask:** What does `train-unit` do in a .per file?

**Vitruvius:** There is no `train-unit` in AI scripts. The action is simply `train`, as in `(train villager)`.

---

### 68

> **They ask:** how do i write attack-enemy in an ai rule

**Vitruvius:** No, `attack-enemy` does not exist. `attack-now` sends the army.

---

### 69

> **They ask:** Is `create-unit` a real AI command?

**Vitruvius:** `create-unit` is not a real name; I find it nowhere in AI scripts. A computer player trains what it needs: `(can-train archer)` as the condition, then `(train archer)`.

---

### 70

> **They ask:** can my AI use gather-gold

**Vitruvius:** I know of no `gather-gold`, and I will not invent one for you. You do not order single villagers. Set the share of gatherers with `sn-gold-gatherer-percentage`.

---

### 71

> **They ask:** What does `under-attack` do in a .per file?

**Vitruvius:** No such thing as `under-attack`, I am afraid. The fact is `town-under-attack`.

---

### 72

> **They ask:** how do i write gold-count in an ai rule

**Vitruvius:** `gold-count` does not exist in AI scripts. The fact is `gold-amount`, as in `(gold-amount > 200)`.

---

### 73

> **They ask:** Is `has-gold` a real AI command?

**Vitruvius:** There is no `has-gold` in AI scripts. Compare it: `(gold-amount >= 100)`.

---

### 74

> **They ask:** can my AI use make-villager

**Vitruvius:** No, `make-villager` does not exist. `(can-train villager)` and then `(train villager)`.

---

### 75

> **They ask:** What does `age-up` do in a .per file?

**Vitruvius:** `age-up` is not a real name; I find it nowhere in AI scripts. Ages are researched: `(can-research feudal-age)`, then `(research feudal-age)`.

---

### 76

> **They ask:** how do i write say in an ai rule

**Vitruvius:** I know of no `say`, and I will not invent one for you. There are `chat-to-all`, `chat-to-allies` and `chat-to-enemies`.

---

### 77

> **They ask:** Is `random` a real AI command?

**Vitruvius:** No such thing as `random`, I am afraid. First `generate-random-number`, then compare it with `random-number`.

---

### 78

> **They ask:** can my AI use start-timer

**Vitruvius:** `start-timer` does not exist in AI scripts. The action is `enable-timer`.

---

### 79

> **They ask:** What does `timer-expired` do in a .per file?

**Vitruvius:** There is no `timer-expired` in AI scripts. The fact is `timer-triggered`.

---

### 80

> **They ask:** how do i write unit-number in an ai rule

**Vitruvius:** No, `unit-number` does not exist. `unit-type-count` counts units of one type.

---

### 81

> **They ask:** Is `retreat` a real AI command?

**Vitruvius:** `retreat` is not a real name; I find it nowhere in AI scripts. There is `up-retreat-now`.

---

### 82

> **They ask:** can my AI use send-signal

**Vitruvius:** I know of no `send-signal`, and I will not invent one for you. The action is `set-signal`.

---

### 83

> **They ask:** What does `delete-self` do in a .per file?

**Vitruvius:** No such thing as `delete-self`, I am afraid. The action is `disable-self`. It switches the rule off.

---

### 84

> **They ask:** how do i write player-alive in an ai rule

**Vitruvius:** `player-alive` does not exist in AI scripts. The fact is `player-in-game`.

---

### 85

> **They ask:** Is `count-villagers` a real AI command?

**Vitruvius:** There is no `count-villagers` in AI scripts. `(unit-type-count villager)`, compared with a number.

---

### 86

> **They ask:** can my AI use build-house

**Vitruvius:** No, `build-house` does not exist. The action and the building are two words: `(build house)`.

---

### 87

> **They ask:** What does `set-attack-size` do in a .per file?

**Vitruvius:** `set-attack-size` is not a real name; I find it nowhere in AI scripts. That is a strategic number: `sn-minimum-attack-group-size`.

---

### 88

> **They ask:** how do i write research-tech in an ai rule

**Vitruvius:** I know of no `research-tech`, and I will not invent one for you. The action is simply `research`.

---

### 89

> **They ask:** Is `at-age` a real AI command?

**Vitruvius:** No such thing as `at-age`, I am afraid. The fact is `current-age`, as in `(current-age >= castle-age)`.

---

### 90

> **They ask:** can my AI use population-count

**Vitruvius:** `population-count` does not exist in AI scripts. The fact is `population`.

---

### 91

> **They ask:** What does `wood-count` do in a .per file?

**Vitruvius:** There is no `wood-count` in AI scripts. The fact is `wood-amount`.

---

### 92

> **They ask:** how do i write stop-rule in an ai rule

**Vitruvius:** No, `stop-rule` does not exist. Inside the rule itself, use `disable-self`.

---

### 93

> **They ask:** Is `buy-food` a real AI command?

**Vitruvius:** `buy-food` is not a real name; I find it nowhere in AI scripts. Trade at the market is `buy-commodity`, as in `(buy-commodity food)`.

---

### 94

> **They ask:** can my AI use sell-wood

**Vitruvius:** I know of no `sell-wood`, and I will not invent one for you. It is `sell-commodity`, as in `(sell-commodity wood)`.

---

### 95

> **They ask:** What does `give-gold` do in a .per file?

**Vitruvius:** No such thing as `give-gold`, I am afraid. Use `tribute-to-player`.

---

### 96

> **They ask:** What does `sn-gold-percentage` control?

**Vitruvius:** There is no `sn-gold-percentage` in the strategic numbers. The name is `sn-gold-gatherer-percentage`.

---

### 97

> **They ask:** whats a good value for sn-wood-percentage

**Vitruvius:** No, `sn-wood-percentage` does not exist. The name is `sn-wood-gatherer-percentage`.

---

### 98

> **They ask:** Is `sn-attack-delay` a real strategic number?

**Vitruvius:** `sn-attack-delay` is not a real name; I find it nowhere in the strategic numbers. There is `sn-initial-attack-delay`, for the first attack.

---

### 99

> **They ask:** should i change sn-town-size

**Vitruvius:** I know of no `sn-town-size`, and I will not invent one for you. There are two: `sn-minimum-town-size` and `sn-maximum-town-size`.

---

### 100

> **They ask:** What does `sn-max-explorers` control?

**Vitruvius:** No such thing as `sn-max-explorers`, I am afraid. Look at `sn-total-number-explorers`.

---

### 101

> **They ask:** whats a good value for sn-attack-size

**Vitruvius:** `sn-attack-size` does not exist in the strategic numbers. There are `sn-minimum-attack-group-size` and `sn-maximum-attack-group-size`.

---

### 102

> **They ask:** Is `sn-villager-count` a real strategic number?

**Vitruvius:** There is no `sn-villager-count` in the strategic numbers. Villagers are not kept by a number. Write a rule that trains them until `unit-type-count` is high enough.

---

### 103

> **They ask:** should i change sn-farm-count

**Vitruvius:** No, `sn-farm-count` does not exist. Farms are built by rules, with `building-type-count` to know when to stop.

---

### 104

> **They ask:** What does `sn-boar-hunting` control?

**Vitruvius:** `sn-boar-hunting` is not a real name; I find it nowhere in the strategic numbers. The name is `sn-enable-boar-hunting`.

---

### 105

> **They ask:** whats a good value for sn-camp-distance

**Vitruvius:** I know of no `sn-camp-distance`, and I will not invent one for you. There are `sn-lumber-camp-max-distance` and `sn-mining-camp-max-distance`.

---

### 106

> **They ask:** Is `sn-ram-garrison` a real strategic number?

**Vitruvius:** No such thing as `sn-ram-garrison`, I am afraid. The name is `sn-garrison-rams`.

---

### 107

> **They ask:** should i change sn-trade-distance

**Vitruvius:** `sn-trade-distance` does not exist in the strategic numbers. The name is `sn-preferred-trade-distance`.

---

### 108

> **They ask:** What does `sn-target-player` control?

**Vitruvius:** There is no `sn-target-player` in the strategic numbers. The name is `sn-target-player-number`.

---

### 109

> **They ask:** whats a good value for sn-focus-player

**Vitruvius:** No, `sn-focus-player` does not exist. The name is `sn-focus-player-number`.

---

### 110

> **They ask:** Is `sn-tower-priority` a real strategic number?

**Vitruvius:** `sn-tower-priority` is not a real name; I find it nowhere in the strategic numbers. There is only the opposite, `sn-disable-tower-priority`.

---

### 111

> **They ask:** should i change sn-full-vision

**Vitruvius:** I know of no `sn-full-vision`, and I will not invent one for you. The name is `sn-enable-full-vision`.

---

### 112

> **They ask:** What does `sn-aggression` control?

**Vitruvius:** No such thing as `sn-aggression`, I am afraid. I know of no single number for boldness. The size and number of attack groups do that work.

---

### 113

> **They ask:** whats a good value for sn-monk-count

**Vitruvius:** `sn-monk-count` does not exist in the strategic numbers. Monks are trained by a rule, not kept by a number.

---

### 114

> **They ask:** Is `sn-wall-thickness` a real strategic number?

**Vitruvius:** There is no `sn-wall-thickness` in the strategic numbers. I know of nothing that sets it.

---

### 115

> **They ask:** should i change sn-house-spacing

**Vitruvius:** No, `sn-house-spacing` does not exist. I know of nothing that sets it.

---

### 116

> **They ask:** What does `sn-mill-distance` control?

**Vitruvius:** `sn-mill-distance` is not a real name; I find it nowhere in the strategic numbers. The name is `sn-mill-max-distance`.

---

### 117

> **They ask:** whats a good value for sn-reinforce

**Vitruvius:** I know of no `sn-reinforce`, and I will not invent one for you. I know of no number for that. Look at the attack group sizes.

---

### 118

> **They ask:** how do i use height_limits

**Vitruvius:** `height_limits` goes under `<TERRAIN_GENERATION>`, inside a `create_terrain` block. Write two values after it.

---

### 119

> **They ask:** Where does `min_distance_to_map_edge` go in my .rms?

**Vitruvius:** `min_distance_to_map_edge` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. Write one value after it.

---

### 120

> **They ask:** Is `min_placement_distance` a real map command?

**Vitruvius:** Yes, it is real. `min_placement_distance` goes under `<LAND_GENERATION>`, inside a `create_player_lands` block. Write one value after it.

---

### 121

> **They ask:** how do i use set_facet

**Vitruvius:** `set_facet` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. Write one value after it.

---

### 122

> **They ask:** Where does `water_definition` go in my .rms?

**Vitruvius:** `water_definition` goes under `<PLAYER_SETUP>`. Write one value after it.

---

### 123

> **They ask:** Is `beach_terrain` a real map command?

**Vitruvius:** Yes, it is real. `beach_terrain` goes under `<TERRAIN_GENERATION>`, inside a `create_terrain` block. Write one value after it.

---

### 124

> **They ask:** how do i use create_actor_area

**Vitruvius:** `create_actor_area` goes under `<OBJECTS_GENERATION>`. Write four values after it.

---

### 125

> **They ask:** Where does `generate_mode` go in my .rms?

**Vitruvius:** `generate_mode` goes under `<LAND_GENERATION>`, inside a `create_player_lands` block. Write one value after it.

---

### 126

> **They ask:** Is `create_connect_to_nonplayer_land` a real map command?

**Vitruvius:** Yes, it is real. `create_connect_to_nonplayer_land` goes under `<CONNECTION_GENERATION>`. It stands alone, with nothing after it.

---

### 127

> **They ask:** how do i use effect_amount

**Vitruvius:** `effect_amount` goes under `<PLAYER_SETUP>`. Write four values after it.

---

### 128

> **They ask:** Where does `actor_area_to_place_in` go in my .rms?

**Vitruvius:** `actor_area_to_place_in` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. Write one value after it.

---

### 129

> **They ask:** Is `number_of_groups` a real map command?

**Vitruvius:** Yes, it is real. `number_of_groups` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. Write one value after it.

---

### 130

> **They ask:** how do i use actor_area

**Vitruvius:** `actor_area` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. Write one value after it.

---

### 131

> **They ask:** Where does `avoid_other_land_zones` go in my .rms?

**Vitruvius:** `avoid_other_land_zones` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. Write one value after it.

---

### 132

> **They ask:** Is `cliff_type` a real map command?

**Vitruvius:** Yes, it is real. `cliff_type` goes under `<CLIFF_GENERATION>`. Write one value after it.

---

### 133

> **They ask:** how do i use spacing

**Vitruvius:** `spacing` goes under `<ELEVATION_GENERATION>`, inside a `create_elevation` block. Write one value after it.

---

### 134

> **They ask:** Where does `min_distance_group_placement` go in my .rms?

**Vitruvius:** `min_distance_group_placement` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. Write one value after it.

---

### 135

> **They ask:** Is `set_circular_placement` a real map command?

**Vitruvius:** Yes, it is real. `set_circular_placement` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. It stands alone, with nothing after it.

---

### 136

> **They ask:** how do i use effect_percent

**Vitruvius:** `effect_percent` goes under `<PLAYER_SETUP>`. Write four values after it.

---

### 137

> **They ask:** Where does `require_path` go in my .rms?

**Vitruvius:** `require_path` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. Write one value after it.

---

### 138

> **They ask:** Is `override_actor_radius_if_required` a real map command?

**Vitruvius:** Yes, it is real. `override_actor_radius_if_required` goes under `<OBJECTS_GENERATION>`, inside a `create_object` block. It stands alone, with nothing after it.

---

### 139

> **They ask:** What does `base_terrain` do in a random map script?

**Vitruvius:** Under `<LAND_GENERATION>` it names the ground that covers the whole map before any land is made. Inside `create_terrain` it names the ground that the new terrain may replace.

---

### 140

> **They ask:** my friend told me about grouped_by_team for maps, how does it work

**Vitruvius:** It seats partners beside each other instead of scattering them. It goes under `<PLAYER_SETUP>`.

---

### 141

> **They ask:** What does `land_percent` do in a random map script?

**Vitruvius:** It sets how large a share of the map a land or a terrain should cover. `land_percent 40` asks for forty percent.

---

### 142

> **They ask:** my friend told me about number_of_clumps for maps, how does it work

**Vitruvius:** It sets how many separate patches are made. `number_of_clumps 12` asks for twelve woods, ponds or hills.

---

### 143

> **They ask:** What does `set_tight_grouping` do in a random map script?

**Vitruvius:** It keeps the objects of a group side by side, as gold piles usually stand. It goes inside `create_object`.

---

### 144

> **They ask:** my friend told me about land_position for maps, how does it work

**Vitruvius:** It puts the middle of a land at a chosen place. Its two numbers are percentages of the map.

---

### 145

> **They ask:** What does `set_place_for_every_player` do in a random map script?

**Vitruvius:** It repeats the object for each player, so everybody receives one. It goes inside `create_object`.

---

### 146

> **They ask:** my friend told me about min_distance_to_players for maps, how does it work

**Vitruvius:** It keeps an object at least so many tiles from the players. It goes inside `create_object`.

---

### 147

> **They ask:** What does `max_number_of_cliffs` do in a random map script?

**Vitruvius:** It sets the greatest number of cliffs on the map. It goes under `<CLIFF_GENERATION>`.

---

### 148

> **They ask:** my friend told me about base_elevation for maps, how does it work

**Vitruvius:** It raises a whole land to the height you give. It goes inside `create_land` or `create_player_lands`.

---

### 149

> **They ask:** What does `xsRemoveUnit` do?

**Vitruvius:** It removes one unit from the game. Arguments: `int unitId = -1`.

---

### 150

> **They ask:** how do i call xsGetMapWidth

**Vitruvius:** It gives the width of the map in tiles. It takes nothing between the brackets.

---

### 151

> **They ask:** Is there an XS function named `xsArrayGetSize`?

**Vitruvius:** Yes. It tells you how many places an array has. Arguments: `int arrayId = -1`.

---

### 152

> **They ask:** Which arguments go into `xsChatData`, and in what order?

**Vitruvius:** It writes a line in the chat, and can carry a number. Arguments: `string message = "", int value = -1`.

---

### 153

> **They ask:** can i use xsGetPlayerInGame in my script

**Vitruvius:** Yes. It tells you whether a player is still in the game. Arguments: `int playerNumber = -1`.

---

### 154

> **They ask:** What does `xsEnableRule` do?

**Vitruvius:** It wakes a rule, given the name of the rule. Arguments: `string ruleName = ""`.

---

### 155

> **They ask:** how do i call xsDisableSelf

**Vitruvius:** It stops the rule that calls it. It takes nothing between the brackets.

---

### 156

> **They ask:** Is there an XS function named `xsGetUnitHitpoints`?

**Vitruvius:** Yes. It reads the health of one unit. Arguments: `int unitId = -1`.

---

### 157

> **They ask:** Which arguments go into `xsSetUnitPosition`, and in what order?

**Vitruvius:** It puts a unit at another position. Arguments: `int unitId = -1, vector position = vector(-1, -1, -1), bool checkCollision = false`.

---

### 158

> **They ask:** can i use xsCreateUnit in my script

**Vitruvius:** Yes. It creates a unit. Arguments: `int objectId = -1, int playerId = -1, vector location = vector(-1, -1, -1), bool foundation = false, bool playCreatedSound = false, bool checkCollision = false`.

---

### 159

> **They ask:** What does `xsGetUnitOwner` do?

**Vitruvius:** It tells you which player owns a unit. Arguments: `int unitId = -1`.

---

### 160

> **They ask:** how do i call xsVectorLength

**Vitruvius:** It gives the length of a vector. Arguments: `vector v = vector(-1, -1, -1)`.

---

### 161

> **They ask:** Is there an XS function named `xsResearchTechnology`?

**Vitruvius:** Yes. It researches a technology for a player. Arguments: `int techId = -1, bool force = false, bool techAvailable = false, int playerNumber = -1`.

---

### 162

> **They ask:** Which arguments go into `xsGetPlayerCivilization`, and in what order?

**Vitruvius:** It gives the number of a player's civilization. Arguments: `int playerNumber = -1`.

---

### 163

> **They ask:** What does `up-filter-include` do in a .per file?

**Vitruvius:** Set include parameters for the direct targeting system.

---

### 164

> **They ask:** how do i write up-ungarrison in an ai rule

**Vitruvius:** Request all objects of the specified type to ungarrison units.

---

### 165

> **They ask:** Is `up-allied-sn` a real AI command?

**Vitruvius:** Yes. Perform a comparison with an allied AI's strategic number.

---

### 166

> **They ask:** can my AI use up-chat-data-to-all

**Vitruvius:** Send a chat message with a formatted value to everyone.

---

### 167

> **They ask:** What does `chat-local` do in a .per file?

**Vitruvius:** Displays the given string as a local chat message to all players.

---

### 168

> **They ask:** how do i write up-building-type-in-town in an ai rule

**Vitruvius:** Check the number of a specific enemy building type in town.

---

### 169

> **They ask:** Is `starting-resources` a real AI command?

**Vitruvius:** Yes. Checks the starting resources level.

---

### 170

> **They ask:** can my AI use up-set-defense-priority

**Vitruvius:** Set the defensive (TSA) targeting priority for a building.

---

### 171

> **They ask:** What does `fe-cc-effect-percent` do in a .per file?

**Vitruvius:** DE only. Apply a research-style effect with a percentage for the AI player.

---

### 172

> **They ask:** how do i write clear-tribute-memory in an ai rule

**Vitruvius:** Clears the given player's tribute memory.

---

### 173

> **They ask:** Is `up-guard-unit` a real AI command?

**Vitruvius:** Yes. Set a single unit of a specific type to protect a random instance of another.

---

### 174

> **They ask:** can my AI use cc-players-unit-count

**Vitruvius:** A cheating version of players-unit-count.

---

### 175

> **They ask:** What does `up-reset-group` do in a .per file?

**Vitruvius:** Clear all units in a search group.

---

### 176

> **They ask:** how do i write chat-to-enemies-using-id in an ai rule

**Vitruvius:** sends a string, defined by a string id, as a chat message to enemy players.

---

### 177

> **They ask:** Is `set-strategic-number` a real AI command?

**Vitruvius:** Yes. Sets a given strategic number to a given value.

---

### 178

> **They ask:** can my AI use up-add-point

**Vitruvius:** Add or subtract two point goal pairs together.

---

### 179

> **They ask:** What does `civ-selected` do in a .per file?

**Vitruvius:** Checks the computer player's civilization.

---

### 180

> **They ask:** how do i write up-set-offense-priority in an ai rule

**Vitruvius:** Set the offensive targeting priority for an object.

---

### 181

> **They ask:** What does `sn-mill-max-distance` control?

**Vitruvius:** Sets the maximum distance that mills may be placed from a Town Center.

---

### 182

> **They ask:** whats a good value for sn-attack-group-gather-spacing

**Vitruvius:** Controls the relative proximity (to the group gather point) that grouped units must be in before the group is considered gathered.

---

### 183

> **They ask:** Is `sn-number-boat-explore-groups` a real strategic number?

**Vitruvius:** Yes. Sets the desired number of military boat exploration groups. This is not affected by sn-total-number-explorers.

---

### 184

> **They ask:** should i change sn-percent-half-exploration

**Vitruvius:** The percentage of map exploration that allows the computer player to task down to half the number of explorers.

---

### 185

> **They ask:** What does `sn-do-not-scale-for-difficulty-level` control?

**Vitruvius:** Disables the automatic difficulty-scaling.

---

### 186

> **They ask:** whats a good value for sn-villager-attack-reset

**Vitruvius:** If set to 0, disables the auto-villager attack reset so you can attack distant units/targets with villagers.

---

### 187

> **They ask:** Is `sn-use-by-type-max-gathering` a real strategic number?

**Vitruvius:** Yes. Controls whether or not logical, type-specific gatherer requirements are placed on the quantity of resources gatherers must collect before being allowed to be retasked.

---

### 188

> **They ask:** should i change sn-gold-gatherer-percentage

**Vitruvius:** Set to configure gold gatherers: goldGatherers = ( this + sn-gold-modifier-percentage ) * gathererTotal * 0.01 + 0.5.

---

### 189

> **They ask:** What does `sn-enable-new-building-system` control?

**Vitruvius:** Set to 1 only once to request the new building system, featuring simultaneous construction and cancellation control.

---

### 190

> **They ask:** whats a good value for sn-maximum-gaia-attack-response

**Vitruvius:** The maximum number of villagers that respond to another civilian getting attacked by a Gaia animal.

---

### 191

> **They ask:** Is `sn-maximum-explore-group-size` a real strategic number?

**Vitruvius:** Yes. Sets the maximum size of land-based soldier exploration groups.

---

### 192

> **They ask:** should i change sn-blot-size

**Vitruvius:** This controls the size of the area that a computer player marks for re-exploration.

---

### 193

> **They ask:** What does `sn-blot-exploration-map` control?

**Vitruvius:** This controls whether or not the computer player re-explores previously explored regions. A value of 1 has the computer player re-explore, a value of 0 does not.

---

### 194

> **They ask:** whats a good value for sn-special-attack-type1

**Vitruvius:** Set to 1 to target monasteries and monks carrying relics.

---

### 195

> **They ask:** Is `sn-attack-winning-player` a real strategic number?

**Vitruvius:** Yes. Controls whether or not the computer player will attack the winning player (if there is more than one to choose from).

---

### 196

> **They ask:** should i change sn-mining-camp-max-distance

**Vitruvius:** Sets the maximum-town-size for mining-camp placement, when non-zero. If set to 0, sn-camp-max-distance will be used instead.

---

### 197

> **They ask:** What does `sn-percent-civilian-explorers` control?

**Vitruvius:** Caps the number of villagers assigned to explore to the given percentage.

---

### 198

> **They ask:** whats a good value for sn-ttkfactor-scalar

**Vitruvius:** Time to kill an object scalar (in seconds). The scalar is a percentage. Likely affects retargeting against nearby units.

---

### 199

> **They ask:** Can I put `terrain_cost` inside `create_connect_teams_lands`?

**Vitruvius:** Yes, `terrain_cost` belongs in `create_connect_teams_lands`.

---

### 200

> **They ask:** Can I put `second_object` inside `create_land`?

**Vitruvius:** No, `second_object` does not work in `create_land`. It belongs in `create_object`.

---

### 201

> **They ask:** Can I put `set_zone_randomly` inside `create_object`?

**Vitruvius:** No, `set_zone_randomly` does not work in `create_object`. It belongs in `create_land` or `create_player_lands`.

---

### 202

> **They ask:** does set_scale_by_groups work in a create_elevation block

**Vitruvius:** Yes, `set_scale_by_groups` belongs in `create_elevation`.

---

### 203

> **They ask:** does enable_balanced_elevation work in a create_object block

**Vitruvius:** No, `enable_balanced_elevation` does not work in `create_object`. It belongs in `create_elevation`.

---

### 204

> **They ask:** does height_limits work in a create_elevation block

**Vitruvius:** No, `height_limits` does not work in `create_elevation`. It belongs in `create_terrain`.

---

### 205

> **They ask:** I wrote `set_circular_base` in my `create_land` block. Is that where it belongs?

**Vitruvius:** Yes, `set_circular_base` belongs in `create_land`.

---

### 206

> **They ask:** I wrote `top_border` in my `create_elevation` block. Is that where it belongs?

**Vitruvius:** No, `top_border` does not work in `create_elevation`. It belongs in `create_land` or `create_player_lands`.

---

### 207

> **They ask:** I wrote `min_distance_to_players` in my `create_elevation` block. Is that where it belongs?

**Vitruvius:** No, `min_distance_to_players` does not work in `create_elevation`. It belongs in `create_object`.

---

### 208

> **They ask:** Can I put `assign_to_player` inside `create_land`?

**Vitruvius:** Yes, `assign_to_player` belongs in `create_land`.

---

### 209

> **They ask:** Can I put `layer_to_place_on` inside `create_elevation`?

**Vitruvius:** No, `layer_to_place_on` does not work in `create_elevation`. It belongs in `create_object`.

---

### 210

> **They ask:** Can I put `enable_tile_shuffling` inside `create_terrain`?

**Vitruvius:** No, `enable_tile_shuffling` does not work in `create_terrain`. It belongs in `create_object`.

---

### 211

> **They ask:** does actor_area_radius work in a create_object block

**Vitruvius:** Yes, `actor_area_radius` belongs in `create_object`.

---

### 212

> **They ask:** does group_variance work in a create_terrain block

**Vitruvius:** No, `group_variance` does not work in `create_terrain`. It belongs in `create_object`.

---

### 213

> **They ask:** does set_zone_by_team work in a create_object block

**Vitruvius:** No, `set_zone_by_team` does not work in `create_object`. It belongs in `create_land` or `create_player_lands`.

---

### 214

> **They ask:** I wrote `set_scaling_to_map_size` in my `create_object` block. Is that where it belongs?

**Vitruvius:** Yes, `set_scaling_to_map_size` belongs in `create_object`.

---

### 215

> **They ask:** I wrote `terrain_to_place_on` in my `create_land` block. Is that where it belongs?

**Vitruvius:** No, `terrain_to_place_on` does not work in `create_land`. It belongs in `create_object`.

---

### 216

> **They ask:** I wrote `left_border` in my `create_object` block. Is that where it belongs?

**Vitruvius:** No, `left_border` does not work in `create_object`. It belongs in `create_land` or `create_player_lands`.

---

### 217

> **They ask:** Can I put `min_placement_distance` inside `create_land`?

**Vitruvius:** Yes, `min_placement_distance` belongs in `create_land`.

---

### 218

> **They ask:** Can I put `generate_for_first_land_only` inside `create_terrain`?

**Vitruvius:** No, `generate_for_first_land_only` does not work in `create_terrain`. It belongs in `create_object`.

---

### 219

> **They ask:** Can I put `override_actor_radius_if_required` inside `create_land`?

**Vitruvius:** No, `override_actor_radius_if_required` does not work in `create_land`. It belongs in `create_object`.

---

### 220

> **They ask:** does border_fuzziness work in a create_land block

**Vitruvius:** Yes, `border_fuzziness` belongs in `create_land`.

---

### 221

> **They ask:** does number_of_clumps work in a create_land block

**Vitruvius:** No, `number_of_clumps` does not work in `create_land`. It belongs in `create_elevation` or `create_terrain`.

---

### 222

> **They ask:** does min_distance_to_map_edge work in a create_terrain block

**Vitruvius:** No, `min_distance_to_map_edge` does not work in `create_terrain`. It belongs in `create_object`.

---

### 223

> **They ask:** I wrote `avoid_all_actor_areas` in my `create_object` block. Is that where it belongs?

**Vitruvius:** Yes, `avoid_all_actor_areas` belongs in `create_object`.

---

### 224

> **They ask:** I wrote `place_on_specific_land_id` in my `create_elevation` block. Is that where it belongs?

**Vitruvius:** No, `place_on_specific_land_id` does not work in `create_elevation`. It belongs in `create_object`.

---

### 225

> **They ask:** I wrote `set_gaia_object_only` in my `create_land` block. Is that where it belongs?

**Vitruvius:** No, `set_gaia_object_only` does not work in `create_land`. It belongs in `create_object`.

---

### 226

> **They ask:** Can I put `match_player_civ` inside `create_object`?

**Vitruvius:** Yes, `match_player_civ` belongs in `create_object`.

---

### 227

> **They ask:** Can I put `set_place_for_every_player` inside `create_land`?

**Vitruvius:** No, `set_place_for_every_player` does not work in `create_land`. It belongs in `create_object`.

---

### 228

> **They ask:** Can I put `add_object` inside `create_elevation`?

**Vitruvius:** No, `add_object` does not work in `create_elevation`. It belongs in `create_object_group`.

---

### 229

> **They ask:** does group_placement_radius work in a create_object block

**Vitruvius:** Yes, `group_placement_radius` belongs in `create_object`.

---

### 230

> **They ask:** does number_of_objects work in a create_land block

**Vitruvius:** No, `number_of_objects` does not work in `create_land`. It belongs in `create_object`.

---

### 231

> **They ask:** does right_border work in a create_terrain block

**Vitruvius:** No, `right_border` does not work in `create_terrain`. It belongs in `create_land` or `create_player_lands`.

---

### 232

> **They ask:** I wrote `set_facet` in my `create_object` block. Is that where it belongs?

**Vitruvius:** Yes, `set_facet` belongs in `create_object`.

---

### 233

> **They ask:** I read that .xs files are XML. Where do I put the tags?

**Vitruvius:** There are no tags. XS is not XML; it is a small programming language that looks like C:

```xs
void greet() {
    xsChatData("Salvete!");
}
```

---

### 234

> **They ask:** can i write my ai in lua

**Vitruvius:** No, the game does not read Lua. A computer player is written as rules in a `.per` file:

```per
(defrule
	(true)
=>
	(chat-to-all "Salvete!")
	(disable-self)
)
```

---

### 235

> **They ask:** Does AoE2 support Python mods inside the game?

**Vitruvius:** No. The game runs `.rms`, `.xs` and `.per`. Python helps from outside: it can build a scenario or read a recording, and then the game opens the result.

---

### 236

> **They ask:** Do I need closing tags like </PLAYER_SETUP> in a map script?

**Vitruvius:** No. A section ends where the next one begins. Write `<PLAYER_SETUP>`, then `<LAND_GENERATION>`, and never a closing tag.

---

### 237

> **They ask:** does a map script need an <AI_SETUP> section

**Vitruvius:** No, there is no such section. The real ones are `<PLAYER_SETUP>`, `<LAND_GENERATION>`, `<ELEVATION_GENERATION>`, `<CLIFF_GENERATION>`, `<TERRAIN_GENERATION>`, `<CONNECTION_GENERATION>` and `<OBJECTS_GENERATION>`.

---

### 238

> **They ask:** What goes in the <RESOURCE_GENERATION> section?

**Vitruvius:** Nothing, for that section does not exist. Gold, stone and berries are objects, so they go under `<OBJECTS_GENERATION>`.

---

### 239

> **They ask:** Which section is for water? <WATER_GENERATION>?

**Vitruvius:** There is no water section. Make water with `base_terrain` and lands under `<LAND_GENERATION>`, or with `create_terrain` under `<TERRAIN_GENERATION>`.

---

### 240

> **They ask:** i put the width and height of my map at the top of the rms like width=1024. right?

**Vitruvius:** No, a map script has no such lines. The lobby chooses the size, and it is counted in tiles, not pixels.

---

### 241

> **They ask:** Is a .per file a "perk" file?

**Vitruvius:** No, though I like the thought. It holds the rules of a computer player.

---

### 242

> **They ask:** so .aoe2scenario is just a zip i can open in notepad?

**Vitruvius:** No, it is a binary file and Notepad will show you rubble. Open it in the scenario editor, or read it with a tool such as AoE2ScenarioParser.

---

### 243

> **They ask:** Can one rule in my .per file have an "else" part?

**Vitruvius:** No. A rule has conditions, then `=>`, then actions. For the other case, write a second rule with the opposite condition.

---

### 244

> **They ask:** i can use for loops in rms right

**Vitruvius:** No, map scripts have no loops. For repetition, use counts such as `number_of_clumps`, or write the lines out.

---

### 245

> **They ask:** In map scripts, does `if` need round brackets, as in `if (TINY_MAP)`?

**Vitruvius:** No brackets. Write the name alone, `if TINY_MAP`, and it is true when that name is defined. Close the whole with `endif`.

---

[Back to the list](README.md)
