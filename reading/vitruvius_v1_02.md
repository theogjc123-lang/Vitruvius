# Facts: units, technologies, terrain, commands, page 2 of 7

### 215

> **They ask:** Explain the strategic number `sn-coop-share-attacking-interval`.

**Vitruvius:** Controls how often this computer player can ask another for help (in seconds). It is strategic number 197, and its default is 120.

---

### 216

> **They ask:** What does `sn-use-by-type-max-gathering` do in an AI script?

**Vitruvius:** Controls whether or not logical, type-specific gatherer requirements are placed on the quantity of resources gatherers must collect before being allowed to be retasked. It is strategic number 203, and its default is 0.

---

### 217

> **They ask:** Explain the strategic number `sn-minimum-boar-hunt-group-size`.

**Vitruvius:** The number of villagers a computer player must collect before allowing boars to be hunted for food. It is strategic number 204, and its default is 5.

---

### 218

> **They ask:** Explain the strategic number `sn-easiest-reaction-percentage`.

**Vitruvius:** Sets the effective reaction percentage (of normal LOS) a computer player unit will use in single-player Easiest level scenario or campaign games. It is strategic number 218, and its default is 100. Allowed range: 100 to 100.

---

### 219

> **They ask:** In a .per file, what is `sn-easier-reaction-percentage` for?

**Vitruvius:** Sets the effective reaction percentage (of normal LOS) a computer player unit will use in single-player easier scenario or campaign games. It is strategic number 219, and its default is 100. Allowed range: 100 to 100.

---

### 220

> **They ask:** Explain the strategic number `sn-allow-civilian-defense`.

**Vitruvius:** Set to 0 to disable civilian defense, 1 to defend against weak, non-ranged units, 2 for all weak units except warships and units faster than villagers, and 3 for all weak units except warships. It is strategic number 225, and its default is 1.

---

### 221

> **They ask:** In a .per file, what is `sn-number-forward-builders` for?

**Vitruvius:** The number of villagers a computer player uses to build outside of an enemy town. Forward builders refer specifically to those villagers that must board a Transport to cross over water that cannot otherwise be pathed, either because players are on islands, or because other forms of access have been walled-off. It is not necessary to specify forward builders, unless the villagers need to board a Transport. It is strategic number 226, and its default is 0.

---

### 222

> **They ask:** whats sn-percent-attack-soldiers do

**Vitruvius:** Sets the percentage of defense soldiers that will be sent into battle (modified for difficulty level) the next time attack-now is issued. All newly created soldiers are defense soldiers by default, and will remain defense soldiers until attack-now is issued. For example, if 10 soldiers were defending a town, and sn-percent-attack-soldiers was set to 50, then 5 soldiers will form an attack group and attack. This SN only needs to be set once, but it can be changed as needed. sn-percent-attack-soldiers works best when not using sn-number-defend-groups. It is strategic number 227, and its default is 75.

---

### 223

> **They ask:** found sn-percent-attack-boats in someones ai file, what is it?

**Vitruvius:** Sets the percentage of defense boats that will be sent into battle (modified for difficulty level) the next time attack-now is issued. All newly created boats are defense boats by default, and will remain defense boats until attack-now is issued. Both attack soldiers and attack boats will attack when attack-now is issued. This SN only needs to be set once, but it can be changed as needed. It is strategic number 228, and its default is 75.

---

### 224

> **They ask:** should i touch sn-do-not-scale-for-difficulty-level or leave it alone, what does it even do

**Vitruvius:** Disables the automatic difficulty-scaling. It is strategic number 229, and its default is 0.

---

### 225

> **They ask:** I keep seeing `sn-group-form-distance` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Sets the distance over which attack soldiers will group. Set this value high if buildings that train military units are far apart. It is strategic number 230, and its default is 20.

---

### 226

> **They ask:** What does `sn-ignore-attack-group-under-attack` do in an AI script?

**Vitruvius:** Set to 1 to specify that defensive units should ignore attack-now attack groups under attack. It is strategic number 231, and its default is 0.

---

### 227

> **They ask:** Explain the strategic number `sn-gather-defense-units`.

**Vitruvius:** Set to 1 to send units to gather untasked defense units more or less around the town center. It is strategic number 232, and its default is 0.

---

### 228

> **They ask:** In a .per file, what is `sn-maximum-wood-drop-distance` for?

**Vitruvius:** The parameters control how far from a dropsite a given resource type can be before the CP ignores it. It is strategic number 233, and its default is -1.

---

### 229

> **They ask:** whats sn-maximum-food-drop-distance do

**Vitruvius:** The parameters control how far from a dropsite a given resource type can be before the CP ignores it. It is strategic number 234, and its default is -1.

---

### 230

> **They ask:** found sn-maximum-hunt-drop-distance in someones ai file, what is it?

**Vitruvius:** The parameters control how far from a dropsite a given resource type can be before the CP ignores it. It is strategic number 235, and its default is -1.

---

### 231

> **They ask:** should i touch sn-maximum-fish-boat-drop-distance or leave it alone, what does it even do

**Vitruvius:** The parameters control how far from a dropsite a given resource type can be before the CP ignores it. It is strategic number 236, and its default is -1.

---

### 232

> **They ask:** I keep seeing `sn-maximum-gold-drop-distance` in AI scripts. Could you tell me what it controls?

**Vitruvius:** The parameters control how far from a dropsite a given resource type can be before the CP ignores it. It is strategic number 237, and its default is -1.

---

### 233

> **They ask:** What does `sn-maximum-stone-drop-distance` do in an AI script?

**Vitruvius:** The parameters control how far from a dropsite a given resource type can be before the CP ignores it. It is strategic number 238, and its default is -1.

---

### 234

> **They ask:** Explain the strategic number `sn-gather-idle-soldiers-at-center`.

**Vitruvius:** When set to 1, it will "move" the town defense gather point to the "center" (randomized +-6 tiles) of the map. No provision is made if the center is in an unreachable spot. When it's set, all idle and retreating units will try to go to the center. Useful for King of the Hill and similar variants to get the CP to group near the middle. It is strategic number 239, and its default is -1.

---

### 235

> **They ask:** In a .per file, what is `sn-garrison-rams` for?

**Vitruvius:** Set to 0 to turn off. When on, the CP AI tries (but doesn't always succeed) to put infantry units into rams before the attack group departs. It is strategic number 240, and its default is 1.

---

### 236

> **They ask:** whats sn-do-not-transport-from-same-zone do

**Vitruvius:** Set to 1 to influence transport ship behavior. It is strategic number 241, and its default is 0. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 237

> **They ask:** found sn-enable-new-building-system in someones ai file, what is it?

**Vitruvius:** Set to 1 only once to request the new building system, featuring simultaneous construction and cancellation control. It is strategic number 242, and its default is 0.

---

### 238

> **They ask:** should i touch sn-percent-building-cancellation or leave it alone, what does it even do

**Vitruvius:** Set to the maximum allowable completion percentage for building cancellation. It is strategic number 243, and its default is 100.

---

### 239

> **They ask:** I keep seeing `sn-enable-boar-hunting` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to 1 to target deer and boar; if it's set to 2, deer will be ignored. It is strategic number 244, and its default is 0.

---

### 240

> **They ask:** What does `sn-minimum-number-hunters` do in an AI script?

**Vitruvius:** Set to force hunting. For best results when hunting boar, set this in conjunction with sn-minimum-boar-hunt-group-size. It is strategic number 245, and its default is 0.

---

### 241

> **They ask:** Explain the strategic number `sn-object-repair-level`.

**Vitruvius:** Add bit flags together to generate a value: 0 = wonder; 1 = castle, monastery; 2 = town-center; 4 = barracks; 8 = archery-range; 16 = stable; 32 = siege-workshop; 64 = dock; 128 = market; 256 = university; 512 = blacksmith; 1024 = lumber-camp, mining-camp, mill; 2048 = house; 4096 = towers; 8192 = walls and gates; 16384 = siege weapons. For scenarios and campaigns, the default is 1 for compatibility. It is strategic number 246, and its default is 16387.

---

### 242

> **They ask:** In a .per file, what is `sn-enable-patrol-attack` for?

**Vitruvius:** Set to 1 to enable the patrol-style local targeting system. When attacking a distant target, this causes units to retarget against nearby sighted units immediately instead of waiting until they are in proximity to the original target. It is strategic number 247, and its default is 0.

---

### 243

> **They ask:** whats sn-dropsite-separation-distance do

**Vitruvius:** Set to suggest the minimum distance between dropsites. Higher values can be useful for an escape camp when gatherers are under attack. It is strategic number 248, and its default is 10.

---

### 244

> **They ask:** found sn-target-player-number in someones ai file, what is it?

**Vitruvius:** Set to the number of the player that should be targeted for attack. If this sn is set to -1, initiating an attack will instead provide assistance to allies. When set to 0, sn-attack-winning-player will determine the target. Setting this to a player that cannot be attacked (an ally or the AI itself) will result in undefined behavior. You can also use this value with the "target-player" identifier in facts and actions. It is strategic number 249, and its default is 0.

---

### 245

> **They ask:** should i touch sn-safe-town-size or leave it alone, what does it even do

**Vitruvius:** If an enemy building is inside both sn-maximum-town-size and the region specified by this sn, it will be targeted by defensive units. If the building is inside sn-maximum-town-size, but outside this region, it will be targeted only if it belongs to the player specified by sn-target-player-number. It is strategic number 250, and its default is 255.

---

### 246

> **They ask:** I keep seeing `sn-focus-player-number` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to any player number in order to use the "focus-player" identifier in facts and actions. It is strategic number 251, and its default is 0.

---

### 247

> **They ask:** What does `sn-minimum-boar-lure-group-size` do in an AI script?

**Vitruvius:** Set to the number of villagers that will be sent in the initial boar luring group. It is strategic number 252, and its default is 0.

---

### 248

> **They ask:** Explain the strategic number `sn-preferred-mill-placement`.

**Vitruvius:** Set to 0 for forage, 1 for deer, or 2 for shore fish. It is strategic number 253, and its default is 0.

---

### 249

> **They ask:** In a .per file, what is `sn-enable-offensive-priority` for?

**Vitruvius:** Set to 1 to enable attack-now and attack groups to target using the priorities set by up-set-offense-priority. It is strategic number 254, and its default is 0.

---

### 250

> **They ask:** whats sn-building-targeting-mode do

**Vitruvius:** Set to 0 to target all buildings, 1 to ignore walls and gates, or 2 to ignore walls, gates, and dropsites. Please avoid this strategic number, as you may experience targeting failures under certain circumstances. It is strategic number 255, and its default is 0.

---

### 251

> **They ask:** found sn-home-exploration-time in someones ai file, what is it?

**Vitruvius:** Set to the maximum amount of time, in seconds, that should be dedicated to exploring the home town center region. It is strategic number 256, and its default is 300.

---

### 252

> **They ask:** should i touch sn-number-civilian-militia or leave it alone, what does it even do

**Vitruvius:** Set to the maximum number of villagers who may be used to attack the enemy. It is strategic number 257, and its default is 10.

---

### 253

> **They ask:** I keep seeing `sn-allow-civilian-offense` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to 1 to allow villagers to participate as soldiers in town-size attacks. If set to 2, villagers will target enemy villagers and buildings even if defensive military units are available. If set to 0, villagers will only be sent to attack enemy forward towers, without murder holes. It is strategic number 258, and its default is 0.

---

### 254

> **They ask:** What does `sn-preferred-trade-distance` do in an AI script?

**Vitruvius:** Set to the preferred distance between local and remote trade buildings. It is strategic number 259, and its default is 100.

---

### 255

> **They ask:** Explain the strategic number `sn-lumber-camp-max-distance`.

**Vitruvius:** Sets the maximum-town-size for lumber-camp placement, when non-zero. If set to 0, sn-camp-max-distance will be used instead. It is strategic number 260, and its default is 0.

---

### 256

> **They ask:** In a .per file, what is `sn-mining-camp-max-distance` for?

**Vitruvius:** Sets the maximum-town-size for mining-camp placement, when non-zero. If set to 0, sn-camp-max-distance will be used instead. It is strategic number 261, and its default is 0.

---

### 257

> **They ask:** whats sn-wall-targeting-mode do

**Vitruvius:** Set to 1 to allow military units to automatically target nearby walls and gates. If set to 0, they will likely be ignored. It is strategic number 262, and its default is 0.

---

### 258

> **They ask:** found sn-livestock-to-town-center in someones ai file, what is it?

**Vitruvius:** Set to 1 to require livestock, such as sheep, to gather at the town center. If set to 0, they will gather at mills, as well. It is strategic number 263, and its default is 0.

---

### 259

> **They ask:** should i touch sn-enable-training-queue or leave it alone, what does it even do

**Vitruvius:** Set to values > 0 to allow an additional unit(s) to be queued at each building. If set to 0, buildings will train one unit at a time. It is strategic number 264, and its default is 0.

---

### 260

> **They ask:** I keep seeing `sn-ignore-tower-elevation` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to 1 to ignore elevation when placing towers. If set to 0, the AI will try to seek elevation advantage. It is strategic number 265, and its default is 0.

---

### 261

> **They ask:** What does `sn-town-center-placement` do in an AI script?

**Vitruvius:** Set to the building type to emulate for town center placement. If set to 0, the town center will be placed as usual. It is strategic number 266, and its default is 0.

---

### 262

> **They ask:** Explain the strategic number `sn-disable-tower-priority`.

**Vitruvius:** Set to 1 to prevent the local targeting system from giving special priority to towers and other fortifications, including town centers and castles. If set to 0, these buildings will receive the usual special priority. It is strategic number 267, and its default is 0.

---

### 263

> **They ask:** In a .per file, what is `sn-placement-zone-size` for?

**Vitruvius:** Set to the size of the tile zone used for forward and controlled building placement. All build commands store this value and the up-set-placement-data information with each successful call. For every pass that a building cannot be placed, its zone size will be increased from this starting point. It is strategic number 268, and its default is 20.

---

### 264

> **They ask:** whats sn-placement-fail-delta do

**Vitruvius:** Set to the value that will be added to the placement distance set by up-set-placement-data for every pass that a building cannot be placed. It is strategic number 269, and its default is 0.

---

### 265

> **They ask:** found sn-placement-to-center in someones ai file, what is it?

**Vitruvius:** Set to 1 to force place-control to use the map center as the second point of reference for placement. The first point of reference is set with up-set-placement-data. If set to 0, the active target player's nearest building will become the second point of reference instead, once discovered. If sn-target-player-number is 0, the target enemy will be determined by sn-attack-winning-player. It is strategic number 270, and its default is 0.

---

### 266

> **They ask:** should i touch sn-disable-attack-groups or leave it alone, what does it even do

**Vitruvius:** Set to 1 to disable automatic attack group targeting. Once groups are created, they can be used for defensive attack purposes using TSA. If set to 0, attack groups will perform offensive targeting as usual. It is strategic number 271, and its default is 0.

---

### 267

> **They ask:** I keep seeing `sn-allow-adjacent-dropsites` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to 1 to eliminate the standard requirement for a 1 tile buffer around mills, lumber camps, and mining camps. If set to 0, the 1 tile buffer is enforced as usual. It is strategic number 272, and its default is 0.

---

### 268

> **They ask:** What does `sn-defer-dropsite-update` do in an AI script?

**Vitruvius:** Set to 1 to defer the dropsite-min-distance update until construction is complete. If set to 0, the dropsite update occurs when the building is placed on the map. It is strategic number 273, and its default is 0.

---

### 269

> **They ask:** Explain the strategic number `sn-maximum-garrison-fill`.

**Vitruvius:** Set to the number of units to fill into each garrison target per command. If set to 0, this limit is removed. It is strategic number 274, and its default is 0.

---

### 270

> **They ask:** In a .per file, what is `sn-number-garrison-units` for?

**Vitruvius:** Set to the number of units that will garrison per command. If set to 0, it will default to the maximum of 40. It is strategic number 275, and its default is 0.

---

### 271

> **They ask:** whats sn-filter-under-attack do

**Vitruvius:** Set to 1 or 2 to filter retreat commands to only those units that are under attack. When this is 2, units near threatened units will also be retreated, which may be computationally expensive. If set to 0, the filter is disabled. It is strategic number 276, and its default is 0.

---

### 272

> **They ask:** found sn-disable-defend-groups in someones ai file, what is it?

**Vitruvius:** Append flags to disable various defense systems: 1 to disable the defensive (TSA) targeting system, 2 to disable assistance inside sn-safe-town-size, 4 to disable assistance between sn-safe-town-size and sn-maximum-town-size, 8 to disable assistance outside sn-maximum-town-size. When assistance is disabled, please be aware that your units will only respond to attackers within their individual line of sight. If set to 0, units will respond to threats in town as usual. It is strategic number 277, and its default is 0.

---

### 273

> **They ask:** should i touch sn-dock-placement-mode or leave it alone, what does it even do

**Vitruvius:** Set to 1 to prefer placement toward the front, -1 to prefer placement toward the back, or 0 for standard placement. It is strategic number 278, and its default is 0.

---

### 274

> **They ask:** I keep seeing `sn-dock-proximity-factor` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to the proximity factor for docks to be placed relative to one another. Positive values prefer more distance, while negative values prefer less distance. It is strategic number 279, and its default is 10000.

---

### 275

> **They ask:** What does `sn-dock-avoidance-factor` do in an AI script?

**Vitruvius:** Set to the avoidance factor for docks in the same zone (body of water). Positive values avoid placement in the same zone, while negative values prefer it. It is strategic number 280, and its default is 1000.

---

### 276

> **They ask:** Explain the strategic number `sn-dock-training-filter`.

**Vitruvius:** Set to 1 or 2 to enable the intelligent dock training filter. This will prevent docks from training ships that would likely be useless in their body of water. If set to 1, docks will continue to train in seas that no longer contain recently sighted targets, while 2 will block training. If set to 0, docks will train units without additional consideration. It is strategic number 281, and its default is 0.

---

### 277

> **They ask:** In a .per file, what is `sn-free-siege-targeting` for?

**Vitruvius:** Add bit flags together to generate a value: 1 = trebuchet; 2 = cannon-galleon. Set a flag for a unit to enable free offensive targeting with attack-now or attack groups. This may result in the targeting of units other than buildings. If set to 0, non-buildings will be ignored unless units must respond due to sn-enemy-sighted-response-distance. It is strategic number 282, and its default is 0.

---

### 278

> **They ask:** whats sn-warship-targeting-mode do

**Vitruvius:** Set to 1 to cause warships to target based on the unit with the shortest range in the group against fortifications. Set to 2 to eliminate the range check. If set to 0, warship groups will target based on the unit with the longest range. It is strategic number 283, and its default is 0.

---

### 279

> **They ask:** found sn-disable-sighted-response-cap in someones ai file, what is it?

**Vitruvius:** Set to 1 to eliminate the cap of 50 on sn-enemy-sighted-response-distance. If set to 0, the cap will remain in effect for changes to sn-enemy-sighted-response-distance. It is strategic number 284, and its default is 0.

---

### 280

> **They ask:** should i touch sn-disable-builder-assistance or leave it alone, what does it even do

**Vitruvius:** Set to 1 to prevent builders from assisting on nearby foundations after their work is complete. If set to 0, they will assist as usual. It is strategic number 285, and its default is 0.

---

### 281

> **They ask:** I keep seeing `sn-local-targeting-mode` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to 1 to prioritize attack bonuses and overall damage per hit. If set to 2, units will prioritize targets with high base pierce armor, such as rams; otherwise, they will target as usual. The offensive priority value of a target (-1 to 11) is added to the weight for modes 1 and 2, as well. If set to 0, units will target as usual. It is strategic number 286, and its default is 0.

---

### 282

> **They ask:** Explain the strategic number `sn-number-tasked-units`.

**Vitruvius:** Set to the number of units to require per group tasked by up-target-objects or up-target-point. The last group sent by a command may not reach the minimum required number. It's possible that no units will be sent to some of the last remote targets. If set to 0, units will be spread in order to ensure balanced group sizes to all remote targets. It is strategic number 288, and its default is 0.

---

### 283

> **They ask:** In a .per file, what is `sn-disable-villager-garrison` for?

**Vitruvius:** Set to 3 to prevent villagers from auto-garrisoning for any reason. If set to 2, gaia is ignored and villagers will only garrison for enemy attacks if they can enter a town center. If set to 1, gaia is ignored and villagers will garrison for any enemy attacks. If set to 0, villagers will garrison as usual. It is strategic number 291, and its default is 0.

---

### 284

> **They ask:** whats sn-target-point-adjustment do

**Vitruvius:** Set to adjust the tile positioning of up-target-point toward 1:left, 2:top, 3:right, 4:bottom, 5:middle, 6:precise. If set to 0, actions will be directed to the absolute left-most point of a tile. If set to precise, you must directly pass a valid precise point goal pair (point x100 for precision) to up-target-point. It is strategic number 292, and its default is 0.

---

### 285

> **They ask:** found sn-unexplored-construction in someones ai file, what is it?

**Vitruvius:** Set to 1 to allow the AI to construct buildings on unexplored tiles. If set to 0, the AI will have to directly explore tiles in order to build there as usual. Please do not enable this without #load-if-not-defined REVEAL-NORMAL. It is strategic number 293, and its default is 0.

---

### 286

> **They ask:** should i touch sn-disable-trade-evasion or leave it alone, what does it even do

**Vitruvius:** Set to 1 to prevent trade carts from abandoning their gold and trade route in order to evade attackers. If set to 0, trade carts will attempt to evade attackers as usual. It is strategic number 294, and its default is 0.

---

### 287

> **They ask:** I keep seeing `sn-boar-lure-destination` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Set to a value from this image to adjust the boar lure destination at the town center. Add 12 to the normal value (0 to 11) to shift the point down to the grid corner. If set to 0, lurers will attempt to reach the center tile of the town center. It is strategic number 295, and its default is 0.

---

### 288

> **They ask:** What does `sn-wild-animal-exploration` do in an AI script?

**Vitruvius:** Allows wild horses, wild camel and bactrian camels to explore. It is strategic number 300, and its default is 0.

---

### 289

> **They ask:** Explain the strategic number `sn-ttkfactor-scalar`.

**Vitruvius:** Time to kill an object scalar (in seconds). The scalar is a percentage. Likely affects retargeting against nearby units. It is strategic number 301, and its default is 100.

---

### 290

> **They ask:** In a .per file, what is `sn-maximum-patrol-distance` for?

**Vitruvius:** How far a unit likes to travel from the patrol path, if the unit goes outside this distance on the patrol path, it'll return to patrolling. -1 means no maximum distance. It is strategic number 302, and its default is 0.

---

### 291

> **They ask:** whats sn-villager-attack-reset do

**Vitruvius:** If set to 0, disables the auto-villager attack reset so you can attack distant units/targets with villagers. It is strategic number 303, and its default is 1.

---

### 292

> **They ask:** found sn-gate-type-for-wall in someones ai file, what is it?

**Vitruvius:** 0 for stone gates, 1 for palisade gates when using the build-gate/can-build-gate command. It is strategic number 304, and its default is 0.

---

### 293

> **They ask:** should i touch sn-profiling-threshold or leave it alone, what does it even do

**Vitruvius:** Sets a performance threshold that if exceeded will cause the game will be stopped and the debug screen will appear. Ignored if set to -1 (the default). It's unknown which performance metric this SN is using. For this SN to work, you must also add the Steam launch parameters AIDEBUGGING and AISCRIPTPROFILING. To set launch parameters, open Steam => Right click the game in the Library view => click Properties => and type the launch parameters, separated by spaces (not commas). According to offwo, the DE devs give a rough guideline that this shouldn't trigger at 1000 and under 600 was ideal, but offwo suggests that setting this SN to 1500-2000 is fine for a custom AI. Setting this SN to a higher value like 10000 can help find jump freezes too without having to wait a long time. Further guidance from Aleph: One benefit is that the AISCRIPTPROFILING debug screen in conjunction with saving the player number in a goal makes it very easy to identify the offending player in the case of a freeze. This is a great improvement over the old AoC tournaments. In contrast, unlike freezes, identifying the cause of a crash is still virtually impossible except by the devs. The downside to sn-profiling-threshold is that we're not clear on how the engine determines when the threshold is met, or what exactly the number is supposed to represent. As far as I can tell, it is decided within the script pass itself and triggers on a specific rule (which is displayed), but beyond that I have no idea. According to a guideline given by the devs, the AI should never trigger the profiling threshold on a setting of 1000. However, I've sometimes seen it trigger on settings as high as 3000 without the AI exceeding optimal performance (333ms between ticks), including a case of DEfault repeatedly triggering it in dark age, and Illuminati triggering it just by sending 12 debug chat messages. It is possible that the system is simply flawed, and runs a risk of intering with the smooth running of tournament games if left enabled. It is strategic number 305, and its default is -1.

---

### 294

> **They ask:** I keep seeing `sn-enable-research-queue` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Controls whether AI players can (or cannot) queue technologies along with units when sn-enable-training-queue is enabled. Set to 1 to enable queued technologies. It is strategic number 306, and its default is 0.

---

### 295

> **They ask:** What does `sn-allow-serjeant-building` do in an AI script?

**Vitruvius:** Set to 1 to automatically assign Serjeants to a Donjon foundation instead of villagers if available. If there are no available Serjeants a Villager is chosen instead. It is strategic number 307, and its default is 0.

---

### 296

> **They ask:** Explain the strategic number `sn-allow-gathering-sea-fish-with-villagers`.

**Vitruvius:** Set to 1 to allow villagers to gather deep sea fish in addition to shore fish. It is strategic number 308, and its default is 0.

---

### 297

> **They ask:** In a .per file, what is `sn-allow-capturing-gaia-units` for?

**Vitruvius:** Set > 0 to allow AI player to convert units owned by Gaia. It is strategic number 309, and its default is 0.

---

### 298

> **They ask:** whats sn-mule-cart-dropsite-placement do

**Vitruvius:** Controls the placement of newly constructed mule carts. It is strategic number 310, and its default is 0.

---

### 299

> **They ask:** found sn-preferred-storage-pit-placement in someones ai file, what is it?

**Vitruvius:** Controls the preferred resource the AI will place its storage pits nearby. Return of Rome DLC only. It is strategic number 311, and its default is -1.

---

### 300

> **They ask:** should i touch sn-keystates or leave it alone, what does it even do

**Vitruvius:** This allows the AI to input ctrl and shift inputs when issuing commands. Setting to 1 corresponds to shift, setting to 2 corresponds to ctrl and setting to 3 corresponds to both. It is strategic number 312, and its default is 0.

---

### 301

> **They ask:** I keep seeing `sn-remove-units-from-control-groups` in AI scripts. Could you tell me what it controls?

**Vitruvius:** Unknown. This SN is undocumented. It is strategic number 313, and its default is -1. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 302

> **They ask:** What does `sn-preferred-settlement-placement` do in an AI script?

**Vitruvius:** Controls the resource that settlements are placed nearby. It is strategic number 314, and its default is -1.

---

### 303

> **They ask:** Explain the strategic number `sn-enable-full-vision`.

**Vitruvius:** Unknown. This SN is undocumented. It is strategic number 315, and its default is -1. The reference marks it as having no effect, so setting it in Definitive Edition should change nothing.

---

### 304

> **They ask:** In a .per file, what is `sn-fishing-boat-whaling-percentage` for?

**Vitruvius:** The percentage of fishing ships which will gather from whales. It is strategic number 316, and its default is -1.

---

### 305

> **They ask:** whats sn-whaling-max-distance do

**Vitruvius:** Controls how far from a dropsite a whale can be before the CP ignores it. It is strategic number 317, and its default is -1.

---

### 306

> **They ask:** found sn-gather-idle-soldiers-at-spawn-point in someones ai file, what is it?

**Vitruvius:** Controls whether idle military units will walk back to the building they were trained out of. It is strategic number 318, and its default is -1.

---

### 307

> **They ask:** What does `#else` do in a .per file?

**Vitruvius:** Loads the code following the #else command if the previous #load-if-defined or #load-if-not-defined isn't true. It takes no parameters. Type: Other. Introduced in: AoC.

---

### 308

> **They ask:** How is the AI command `#end-if` used?

**Vitruvius:** Ends a conditionally loaded section of code. It takes no parameters. Type: Other. Introduced in: AoC.

---

### 309

> **They ask:** what does #load-if-defined do

**Vitruvius:** Loads the code following the #load-if-defined if the given load-if symbol is defined for the current game. Parameters, in order: `LoadIfSymbol`. Type: Other. Introduced in: AoC.

---

### 310

> **They ask:** how do i use #load-if-not-defined in my ai

**Vitruvius:** Loads the code following the #load-if-not-defined if the given load-if symbol is NOT defined for the current game. Parameters, in order: `LoadIfSymbol`. Type: Other. Introduced in: AoC.

---

### 311

> **They ask:** acknowledge-event?

**Vitruvius:** Acknowledges a received event by resetting the associated flag. Parameters, in order: `EventType`, `EventId`. Type: Action. Introduced in: AoC.

---

### 312

> **They ask:** Can you explain `acknowledge-taunt` to me? Writing my first AI.

**Vitruvius:** Acknowledges the taunt (resets the flag). Parameters, in order: `PlayerNumber`, `TauntId`. Type: Action. Introduced in: AoC.

---

### 313

> **They ask:** whats the order of the things after and

**Vitruvius:** Returns true if both of the facts following this command are true. It takes no parameters. Type: Other. Introduced in: AoC.

---

### 314

> **They ask:** What does `attack-now` do in a .per file?

**Vitruvius:** Forces attack with currently available attack units. It takes no parameters. Type: Action. Introduced in: AoC.

---

### 315

> **They ask:** How is the AI command `attack-soldier-count` used?

**Vitruvius:** Checks the computer player's attack soldier count. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 316

> **They ask:** what does attack-warboat-count do

**Vitruvius:** Checks the computer player's attack warboat count. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 317

> **They ask:** how do i use build in my ai

**Vitruvius:** Builds the given building. Parameters, in order: `BuildingId`. Type: Action. Introduced in: AoC.

---

### 318

> **They ask:** build-forward?

**Vitruvius:** Builds the given building close to an enemy. Parameters, in order: `BuildingId`. Type: Action. Introduced in: AoC.

---

### 319

> **They ask:** Can you explain `build-gate` to me? Writing my first AI.

**Vitruvius:** Builds a gate as part of the given perimeter wall. Parameters, in order: `Perimeter`. Type: Action. Introduced in: AoC.

---

### 320

> **They ask:** whats the order of the things after build-wall

**Vitruvius:** Builds a wall line of the given wall type at the given perimeter. Parameters, in order: `Perimeter`, `WallId`. Type: Action. Introduced in: AoC.

---

### 321

> **They ask:** What does `building-available` do in a .per file?

**Vitruvius:** Checks that the building is available to the computer player's civ and that the tech tree prerequisites are met. Parameters, in order: `BuildingId`. Type: Fact. Introduced in: AoC.

---

### 322

> **They ask:** How is the AI command `building-count` used?

**Vitruvius:** Checks the computer player's building count. Only existing buildings are included. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 323

> **They ask:** what does building-count-total do

**Vitruvius:** Checks the computer player's total building count, either existing buildings or buildings under construction. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 324

> **They ask:** how do i use building-type-count in my ai

**Vitruvius:** Checks the computer player's building count. Only existing buildings of the given type or class are included. Parameters, in order: `BuildingId`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 325

> **They ask:** building-type-count-total?

**Vitruvius:** Checks the computer player's total building count of the given type or class, either existing or being constructed. Parameters, in order: `BuildingId`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 326

> **They ask:** Can you explain `buy-commodity` to me? Writing my first AI.

**Vitruvius:** Buys one lot of the given commodity. Parameters, in order: `Commodity`. Type: Action. Introduced in: AoC.

---

### 327

> **They ask:** whats the order of the things after can-afford-building

**Vitruvius:** Checks whether the computer player has enough resources to build the given building. Parameters, in order: `BuildingId`. Type: Fact. Introduced in: AoC.

---

### 328

> **They ask:** What does `can-afford-complete-wall` do in a .per file?

**Vitruvius:** Checks whether the computer player has enough resources to finish the wall at the given perimeter. Parameters, in order: `Perimeter`, `WallId`. Type: Fact. Introduced in: AoC.

---

### 329

> **They ask:** How is the AI command `can-afford-research` used?

**Vitruvius:** Checks whether the computer player has enough resources to perform the given research. Parameters, in order: `TechId`. Type: Fact. Introduced in: AoC.

---

### 330

> **They ask:** what does can-afford-unit do

**Vitruvius:** Checks whether the computer player has enough resources to train the given unit. Parameters, in order: `UnitId`. Type: Fact. Introduced in: AoC.

---

### 331

> **They ask:** how do i use can-build in my ai

**Vitruvius:** This fact checks whether the computer player can build the given building, not counting escrow stockpiles. Parameters, in order: `BuildingId`. Type: Fact. Introduced in: AoC.

---

### 332

> **They ask:** can-build-with-escrow?

**Vitruvius:** This fact checks whether the computer player can build the given building if escrowed resources are included. Parameters, in order: `BuildingId`. Type: Fact. Introduced in: AoC.

---

### 333

> **They ask:** Can you explain `can-build-gate` to me? Writing my first AI.

**Vitruvius:** Checks whether construction of a gate as part of the given perimeter wall can start. Parameters, in order: `Perimeter`. Type: Fact. Introduced in: AoC.

---

### 334

> **They ask:** whats the order of the things after can-build-gate-with-escrow

**Vitruvius:** Checks whether construction of a gate as part of the given perimeter wall can start, if escrow is used. Parameters, in order: `Perimeter`. Type: Fact. Introduced in: AoC.

---

### 335

> **They ask:** What does `can-build-wall` do in a .per file?

**Vitruvius:** Checks whether a given wall type can be built at the given perimeter. Parameters, in order: `Perimeter`, `WallId`. Type: Fact. Introduced in: AoC.

---

### 336

> **They ask:** How is the AI command `can-build-wall-with-escrow` used?

**Vitruvius:** Checks whether a given wall type can be built at the given perimeter, if escrow is used. Parameters, in order: `Perimeter`, `WallId`. Type: Fact. Introduced in: AoC.

---

### 337

> **They ask:** what does can-buy-commodity do

**Vitruvius:** Checks whether the computer player can buy one lot of the given commodity. Parameters, in order: `Commodity`. Type: Fact. Introduced in: AoC.

---

### 338

> **They ask:** how do i use can-research in my ai

**Vitruvius:** Checks if the given research can start. Parameters, in order: `TechId`. Type: Fact. Introduced in: AoC.

---

### 339

> **They ask:** can-research-with-escrow?

**Vitruvius:** Checks if the given research can start, if escrow is used. Parameters, in order: `TechId`. Type: Fact. Introduced in: AoC.

---

### 340

> **They ask:** Can you explain `can-sell-commodity` to me? Writing my first AI.

**Vitruvius:** Checks whether the computer player can sell one lot of the given commodity. Parameters, in order: `Commodity`. Type: Fact. Introduced in: AoC.

---

### 341

> **They ask:** whats the order of the things after can-spy

**Vitruvius:** Checks if the AI can research Treason without escrowed resources. Only works in Regicide games. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 342

> **They ask:** What does `can-spy-with-escrow` do in a .per file?

**Vitruvius:** Checks if the AI can research Treason, including escrowed resources. Only works in Regicide games. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 343

> **They ask:** How is the AI command `can-train` used?

**Vitruvius:** Checks that the training of a given unit can start. Parameters, in order: `UnitId`. Type: Fact. Introduced in: AoC.

---

### 344

> **They ask:** what does can-train-with-escrow do

**Vitruvius:** Checks that the training of a given unit can start, if escrow is used. Parameters, in order: `UnitId`. Type: Fact. Introduced in: AoC.

---

### 345

> **They ask:** how do i use cc-add-resource in my ai

**Vitruvius:** A cheating action that adds the given resource amount to the computer player. Parameters, in order: `Resource`, `Value`. Type: Action. Introduced in: AoC.

---

### 346

> **They ask:** cc-players-building-count?

**Vitruvius:** A cheating version of players-building-count. Parameters, in order: `PlayerNumber`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 347

> **They ask:** Can you explain `cc-players-building-type-count` to me? Writing my first AI.

**Vitruvius:** A cheating version of players-building-type-count. Parameters, in order: `PlayerNumber`, `BuildingId`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 348

> **They ask:** whats the order of the things after cc-players-unit-count

**Vitruvius:** A cheating version of players-unit-count. Parameters, in order: `PlayerNumber`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 349

> **They ask:** What does `cc-players-unit-type-count` do in a .per file?

**Vitruvius:** A cheating version of players-unit-type-count. Parameters, in order: `PlayerNumber`, `UnitId`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 350

> **They ask:** How is the AI command `chat-local` used?

**Vitruvius:** Displays the given string as a local chat message to all players. Parameters, in order: `String`. Type: Action. Introduced in: AoC.

---

### 351

> **They ask:** what does chat-local-to-self do

**Vitruvius:** Displays a given string as local chat message to self. Parameters, in order: `String`. Type: Action. Introduced in: AoC.

---

### 352

> **They ask:** how do i use chat-local-using-id in my ai

**Vitruvius:** Displays a string, defined by a string id, as a local chat message to all players. Parameters, in order: `LanguageId`. Type: Action. Introduced in: AoC.

---

### 353

> **They ask:** chat-local-using-range?

**Vitruvius:** Displays a random string from a given range as a local chat message to all players. Parameters, in order: `LanguageId`, `Value`. Type: Action. Introduced in: AoC.

---

### 354

> **They ask:** Can you explain `chat-to-all` to me? Writing my first AI.

**Vitruvius:** Sends a given string as a chat message to all players. Parameters, in order: `String`. Type: Action. Introduced in: AoC.

---

### 355

> **They ask:** whats the order of the things after chat-to-all-using-id

**Vitruvius:** Sends a string, defined by a string id, as a chat message to all players. Parameters, in order: `LanguageId`. Type: Action. Introduced in: AoC.

---

### 356

> **They ask:** What does `chat-to-all-using-range` do in a .per file?

**Vitruvius:** Sends a random string from a given range as a chat message to all players. Parameters, in order: `LanguageId`, `Value`. Type: Action. Introduced in: AoC.

---

### 357

> **They ask:** How is the AI command `chat-to-allies` used?

**Vitruvius:** Sends a given string as a chat message to allies. Parameters, in order: `String`. Type: Action. Introduced in: AoC.

---

### 358

> **They ask:** what does chat-to-allies-using-id do

**Vitruvius:** Sends a string, defined by a string id, as a chat message to allied players. Parameters, in order: `LanguageId`. Type: Action. Introduced in: AoC.

---

### 359

> **They ask:** how do i use chat-to-allies-using-range in my ai

**Vitruvius:** Sends a random string from a given range as a chat message to allies. Parameters, in order: `LanguageId`, `Value`. Type: Action. Introduced in: AoC.

---

### 360

> **They ask:** chat-to-enemies?

**Vitruvius:** Sends a given string as a chat message to enemies. Parameters, in order: `String`. Type: Action. Introduced in: AoC.

---

### 361

> **They ask:** Can you explain `chat-to-enemies-using-id` to me? Writing my first AI.

**Vitruvius:** sends a string, defined by a string id, as a chat message to enemy players. Parameters, in order: `LanguageId`. Type: Action. Introduced in: AoC.

---

### 362

> **They ask:** whats the order of the things after chat-to-enemies-using-range

**Vitruvius:** Sends a random string from a given range as a chat message to enemies. Parameters, in order: `LanguageId`, `Value`. Type: Action. Introduced in: AoC.

---

### 363

> **They ask:** What does `chat-to-player` do in a .per file?

**Vitruvius:** Sends a given string as a chat message to a given player. Parameters, in order: `PlayerNumber`, `String`. Type: Action. Introduced in: AoC.

---

### 364

> **They ask:** How is the AI command `chat-to-player-using-id` used?

**Vitruvius:** sends a string, defined by a string id, as a chat message to a given player. Parameters, in order: `PlayerNumber`, `LanguageId`. Type: Action. Introduced in: AoC.

---

### 365

> **They ask:** what does chat-to-player-using-range do

**Vitruvius:** Sends a random string from a given range as a chat message to a given player. Parameters, in order: `PlayerNumber`, `LanguageId`, `Value`. Type: Action. Introduced in: AoC.

---

### 366

> **They ask:** how do i use chat-trace in my ai

**Vitruvius:** Displays the given value to all players as a chat message. Used purely for testing to check when a rule gets executed. Parameters, in order: `Value`. Type: Action. Introduced in: AoC.

---

### 367

> **They ask:** cheats-enabled?

**Vitruvius:** Checks whether the cheats have been enabled. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 368

> **They ask:** Can you explain `civilian-population` to me? Writing my first AI.

**Vitruvius:** Checks the computer player's civilian population. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 369

> **They ask:** whats the order of the things after civ-selected

**Vitruvius:** Checks the computer player's civilization. Parameters, in order: `Civ`. Type: Fact. Introduced in: AoC.

---

### 370

> **They ask:** What does `clear-tribute-memory` do in a .per file?

**Vitruvius:** Clears the given player's tribute memory. Parameters, in order: `PlayerNumber`, `Resource`. Type: Action. Introduced in: AoC.

---

### 371

> **They ask:** How is the AI command `commodity-buying-price` used?

**Vitruvius:** Checks the current buying price for the given commodity. Parameters, in order: `Commodity`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 372

> **They ask:** what does commodity-selling-price do

**Vitruvius:** Checks the current selling price for the given commodity. Parameters, in order: `Commodity`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 373

> **They ask:** how do i use current-age in my ai

**Vitruvius:** Checks computer player's current age. Parameters, in order: `compareOp`, `Age`. Type: Fact. Introduced in: AoC.

---

### 374

> **They ask:** current-age-time?

**Vitruvius:** Checks the computer player's current age time (time spent in the current age). Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 375

> **They ask:** Can you explain `current-score` to me? Writing my first AI.

**Vitruvius:** Checks the computer player's current score. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 376

> **They ask:** whats the order of the things after death-match-game

**Vitruvius:** Checks if the game is a Death Match game. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 377

> **They ask:** What does `defconst` do in a .per file?

**Vitruvius:** Creates a user-defined constant. Parameters, in order: `Defconst`, `Value`. Type: Other. Introduced in: AoC.

---

### 378

> **They ask:** How is the AI command `defend-soldier-count` used?

**Vitruvius:** Checks the computer player's defend soldier count. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 379

> **They ask:** what does defend-warboat-count do

**Vitruvius:** Checks the computer player's defend warboat count. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 380

> **They ask:** how do i use defrule in my ai

**Vitruvius:** Defines the start of a new rule. It takes no parameters. Type: Other. Introduced in: AoC.

---

### 381

> **They ask:** delete-building?

**Vitruvius:** Deletes exactly one building of a given type. Parameters, in order: `BuildingId`. Type: Action. Introduced in: AoC.

---

### 382

> **They ask:** Can you explain `delete-unit` to me? Writing my first AI.

**Vitruvius:** Deletes exactly one unit of a given type. Parameters, in order: `UnitId`. Type: Action. Introduced in: AoC.

---

### 383

> **They ask:** whats the order of the things after difficulty

**Vitruvius:** Checks the difficulty setting. Parameters, in order: `compareOp`, `Difficulty`. Type: Fact. Introduced in: AoC.

---

### 384

> **They ask:** What does `disable-rule` do in a .per file?

**Vitruvius:** Disables the given rule id. (Not Fully Implemented! Do Not Use!) Parameters, in order: `Value`. Type: Action. Introduced in: AoC.

---

### 385

> **They ask:** How is the AI command `disable-self` used?

**Vitruvius:** Disables the rule that it is part of so that the rule is never run again. It takes no parameters. Type: Action. Introduced in: AoC.

---

### 386

> **They ask:** what does disable-timer do

**Vitruvius:** Disables the given timer. Parameters, in order: `TimerId`. Type: Action. Introduced in: AoC.

---

### 387

> **They ask:** how do i use doctrine in my ai

**Vitruvius:** Checks what the current doctrine is, similar to checking the value of a goal. Parameters, in order: `Value`. Type: Fact. Introduced in: AoC.

---

### 388

> **They ask:** do-nothing?

**Vitruvius:** Does nothing. Used as a placeholder action if you don't want a rule to have any actions. It takes no parameters. Type: Action. Introduced in: AoC.

---

### 389

> **They ask:** Can you explain `dropsite-min-distance` to me? Writing my first AI.

**Vitruvius:** Checks computer player's minimum dropsite walking distance for a given resource type. Parameters, in order: `Resource`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 390

> **They ask:** whats the order of the things after enable-rule

**Vitruvius:** Enables the given rule id. (Not Fully Implemented! Do Not Use!) Parameters, in order: `Value`. Type: Action. Introduced in: AoC.

---

### 391

> **They ask:** What does `enable-timer` do in a .per file?

**Vitruvius:** Enables the given timer and sets it to the given time interval. Parameters, in order: `TimerId`, `Value`. Type: Action. Introduced in: AoC.

---

### 392

> **They ask:** How is the AI command `enable-wall-placement` used?

**Vitruvius:** Enables wall placement for the given perimeter. Parameters, in order: `Perimeter`. Type: Action. Introduced in: AoC.

---

### 393

> **They ask:** what does enemy-buildings-in-town do

**Vitruvius:** Returns true if there are sighted enemy buildings less than sn-maximum-town-size tiles of the computer player's home TC. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 394

> **They ask:** how do i use enemy-captured-relics in my ai

**Vitruvius:** Checks if the enemy has captured all relics. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 395

> **They ask:** escrow-amount?

**Vitruvius:** Checks a computer player's escrow stockpile amount for a given resource type. Parameters, in order: `Resource`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 396

> **They ask:** Can you explain `event-detected` to me? Writing my first AI.

**Vitruvius:** Checks if the given event has been detected. Parameters, in order: `EventType`, `EventId`. Type: Fact. Introduced in: AoC.

---

### 397

> **They ask:** whats the order of the things after false

**Vitruvius:** A Fact that is always false. A rule with this fact will never execute its actions. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 398

> **They ask:** What does `food-amount` do in a .per file?

**Vitruvius:** Checks a computer player's food amount. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 399

> **They ask:** How is the AI command `game-time` used?

**Vitruvius:** Checks the game time. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 400

> **They ask:** what does game-type do

**Vitruvius:** Checks the game type. Parameters, in order: `compareOp`, `GameType`. Type: Fact. Introduced in: AoC.

---

### 401

> **They ask:** how do i use gate-count in my ai

**Vitruvius:** Checks for the number of gates that are either being built or are completed at the given perimeter. Parameters, in order: `Perimeter`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 402

> **They ask:** generate-random-number?

**Vitruvius:** Generates a player-specific integer random number within given range. Parameters, in order: `Value`. Type: Action. Introduced in: AoC.

---

### 403

> **They ask:** Can you explain `goal` to me? Writing my first AI.

**Vitruvius:** Checks the current value of the given goal. Parameters, in order: `GoalId`, `Value`. Type: Fact. Introduced in: AoC.

---

### 404

> **They ask:** whats the order of the things after gold-amount

**Vitruvius:** Checks a computer player's gold amount. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 405

> **They ask:** What does `hold-koh-ruin` do in a .per file?

**Vitruvius:** Undocumented command that checks whether or not it (or its team) currently holds the monument in King of the Hill games. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 406

> **They ask:** How is the AI command `hold-relics` used?

**Vitruvius:** Undocumented command that checks whether or not it (or its team) has all of the relics. It takes no parameters. Type: Fact. Introduced in: AoC.

---

### 407

> **They ask:** what does housing-headroom do

**Vitruvius:** Checks computer player's housing headroom, the difference between current housing capacity and the current population. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 408

> **They ask:** how do i use idle-farm-count in my ai

**Vitruvius:** Checks a computer player's idle farm count - the number of farms with no farmers assigned to gather from it. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 409

> **They ask:** load?

**Vitruvius:** Loads the code from a separate .per AI file with the given filename. Parameters, in order: `String`. Type: Other. Introduced in: AoC.

---

### 410

> **They ask:** Can you explain `load-random` to me? Writing my first AI.

**Vitruvius:** Randomly loads the code from one AI file out of a list of files. Parameters, in order: `Value`, `String`. Type: Other. Introduced in: AoC.

---

### 411

> **They ask:** whats the order of the things after log

**Vitruvius:** Writes the given string to a log file. Only works in DE. Parameters, in order: `String`. Type: Action. Introduced in: AoC.

---

### 412

> **They ask:** What does `log-trace` do in a .per file?

**Vitruvius:** Writes the given value to a log file. Doesn't work. Parameters, in order: `Value`. Type: Action. Introduced in: AoC.

---

### 413

> **They ask:** How is the AI command `map-size` used?

**Vitruvius:** Checks the map size. Parameters, in order: `MapSize`. Type: Fact. Introduced in: AoC.

---

### 414

> **They ask:** what does map-type do

**Vitruvius:** Checks the map type. Parameters, in order: `MapType`. Type: Fact. Introduced in: AoC.

---

### 415

> **They ask:** how do i use military-population in my ai

**Vitruvius:** Check's the player's military population. Parameters, in order: `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

### 416

> **They ask:** nand?

**Vitruvius:** Returns true if at least one of the facts following this command is false. It takes no parameters. Type: Other. Introduced in: AoC.

---

### 417

> **They ask:** Can you explain `nor` to me? Writing my first AI.

**Vitruvius:** Returns true if both of the facts following this command are false. It takes no parameters. Type: Other. Introduced in: AoC.

---

### 418

> **They ask:** whats the order of the things after not

**Vitruvius:** Returns true if the fact following this command is false. It takes no parameters. Type: Other. Introduced in: AoC.

---

### 419

> **They ask:** What does `or` do in a .per file?

**Vitruvius:** Returns true if at least one of the facts following this command is true. It takes no parameters. Type: Other. Introduced in: AoC.

---

### 420

> **They ask:** How is the AI command `player-computer` used?

**Vitruvius:** Checks if the given player is a computer player. Parameters, in order: `PlayerNumber`. Type: Fact. Introduced in: AoC.

---

### 421

> **They ask:** what does player-human do

**Vitruvius:** Checks if the given player is a human player. Parameters, in order: `PlayerNumber`. Type: Fact. Introduced in: AoC.

---

### 422

> **They ask:** how do i use player-in-game in my ai

**Vitruvius:** Checks if the given player is a valid player and still playing. Parameters, in order: `PlayerNumber`. Type: Fact. Introduced in: AoC.

---

### 423

> **They ask:** player-number?

**Vitruvius:** Checks computer player's player number. Parameters, in order: `PlayerNumber`. Type: Fact. Introduced in: AoC.

---

### 424

> **They ask:** Can you explain `player-resigned` to me? Writing my first AI.

**Vitruvius:** Checks if the given player has lost by resigning. Parameters, in order: `PlayerNumber`. Type: Fact. Introduced in: AoC.

---

### 425

> **They ask:** whats the order of the things after player-valid

**Vitruvius:** Checks if the given player is a valid player. Parameters, in order: `PlayerNumber`. Type: Fact. Introduced in: AoC.

---

### 426

> **They ask:** What does `players-building-count` do in a .per file?

**Vitruvius:** Checks the given player's building count. Both existing buildings and buildings under construction are included. Parameters, in order: `PlayerNumber`, `compareOp`, `Value`. Type: Fact. Introduced in: AoC.

---

[Next page](vitruvius_v1_03.md)
