# Techniques, page 1 of 1

### 1

> **They ask:** How can a random map be round when the game only makes square maps?

**Vitruvius:** Salve! The game knows only the square, so we must persuade it, as any engineer would, with a dam and a flood. Both belong in `<LAND_GENERATION>`:

1. **Dam:** place many small `create_land` pieces on a circle with `land_position`. Give each a small `base_size` and `number_of_tiles 1`, so they overlap but do not spread. Write out every point by hand or by program; there is no shortcut.
2. **Flood:** place one land in each corner with `land_percent 100`. Land cannot grow over other land, so the ring stops it.

The game places every land's starting square before any land grows, so the dam is whole before the flood starts. Use a terrain units cannot cross, such as black terrain (47).

Credit where it is due: this is the method of HenkDeSuperNerd's Random World. *Suum cuique*, to each their own.

---

### 2

> **They ask:** Vitruvius, write me a round land map for Definitive Edition where nothing outside the circle can be used.

**Vitruvius:** Salve! You shall have your arena. The map beneath is still a square, so a ring of small lands acts as a dam, and four corner lands fill everything outside it with black terrain. The pieces are larger on Ludicrous maps, where the same percentage step covers more tiles.

> *[Map of 20,628 characters, whole in the lesson itself.]*

The ring has been tested by program for gaps at every official map size, but it has not been played in the game yet. Walk its edge once before you invite the crowd. *Vale!*

---

### 3

> **They ask:** My round map works on small sizes, but on Ludicrous the outside terrain fills the whole map. Why?

**Vitruvius:** Ah, a breach in the dam. The ring probably has gaps on the larger map. `land_position` is a percentage, so the distance between pieces grows with the map, while `base_size` stays the same number of tiles.

Check two neighbours: the step between them in tiles must not exceed the sum of their `base_size` values plus one. For example, a 2% step is about 5 tiles on a Gigantic map (240) but about 10 on Ludicrous (480), so two pieces of `base_size` 4, which reach 9, no longer touch.

Use a larger `base_size` inside `if LUDIKRIS_MAP`, or place more pieces. Close the gaps and the flood will keep to its place.

---

[Back to the list](README.md)
