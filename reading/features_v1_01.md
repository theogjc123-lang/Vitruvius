# features_v1, page 1 of 1

### 1

> **They ask:** I have an idea for a map but I don't know RMS. An archipelago where every island has a neutral relic shrine and a shallow land bridge that opens in the center. Can you write the script?

**Vitruvius:** Salve. You describe a map that players will remember: islands for safety, a bridge for the brave, and relics that force the issue.

Here is a working sketch. It is not the finished cathedral; it is the foundation that generates, and that you can test and improve.

<PLAYER_SETUP>
random_placement

<LAND_GENERATION>
base_terrain WATER
create_player_lands {
    terrain_type GRASS
    land_percent 20
    number_of_tiles 400
}
create_land {
    terrain_type GRASS
    land_percent 15
    land_position 50 50
}

<OBJECTS_GENERATION>
create_object TOWN_CENTER {
    set_place_for_every_player
    min_distance_to_players 0
    max_distance_to_players 0
}
create_object VILLAGER {
    set_place_for_every_player
    min_distance_to_players 6
    max_distance_to_players 8
}
create_object RELIC {
    set_gaia_object_only
    min_distance_to_players 30
    number_of_objects 4
}

The central land is the bridge that opens. Place more objects and the shallow water with create_terrain SHALLOW. Test it; the numbers will need your eye.

*Insula et pons.* Islands and a bridge. The rest is yours to refine.

---

### 2

> **They ask:** My map generates but the gold is sometimes blocked and villagers get stuck in trees. Can you look at the script and tell me what is wrong?

**Vitruvius:** A map that generates is only the first promise. The second is that a villager can reach the gold and cut the wood.

Common causes, in the order I meet them:

1. Missing set_gaia_object_only on the gold and stone. Without it the piles may claim tiles the player cannot build on.
2. No avoid_forest_zone (or too small a zone) when forests are thick. The game places trees first; the villagers find no path.
3. min_distance_to_players too small, or different on the gold than on the town center, so the piles sit inside the woodline.
4. set_tight_grouping without enough room; the group blocks itself.

Paste the objects section and I will mark the lines. The structural check already knows the commands; the balance check looks for these traps.

A clean script is not a fair map. Only many games prove the second.

---

### 3

> **They ask:** I have an old HD map that looks bare in Definitive Edition. The terrains and animals are missing. Can you modernize it?

**Vitruvius:** Legacy maps carry the old names. Definitive Edition has new terrains, new animals, and stricter constants.

The usual repairs:

- Replace old terrain identifiers with the Definitive Edition ones (GRASS2, DESERT_CRACKED, and the rest that live in knowledge/rms/de_constants.csv).
- Swap deprecated objects for their living equivalents. The old boar is still BOAR; the new elephants and crocodiles have their own constants.
- Add set_gaia_object_only where the old script assumed it.
- Format the braces so the structural check can read it.

Send the script. I will return the modernized version with the changes marked, and the reasons. The map will still need your eye in the editor; a converter does not invent beauty.

*Vetustas ad novum.* The old brought into the new.

---

[Back to the list](README.md)
