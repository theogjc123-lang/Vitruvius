# Shapes drawn with stamps, page 1 of 1

### 1

> **They ask:** can you make a map with a wall of forest in the shape of a spiral that winds into the middle? whole rms please

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + (3 + 2.3 t) cos t, y = 50 + (3 + 2.3 t) sin t. That gives 40 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six gaps in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 13,270 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open gaps cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

> **They ask:** Can the wall be made of rock-hard palms instead? Desert style.

**Vitruvius:** Two words at the top make the wall and the gaps, and three places make the ground:

```
#const LINE PALM_DESERT
#const DOOR DESERT
```

Then replace `GRASS` by `DESERT` everywhere: in `base_terrain`, in `terrain_type` of the players, in the hills and in the two lines of `<TERRAIN_GENERATION>`. Change the `FOREST` there into `PALM_DESERT` as well, and take out the line with `LEAVES`, which do not lie in a desert.

All stamps follow by themselves, because they say only `LINE`.

---

### 2

> **They ask:** I generated my map many times and there are always more hills in the south. Am I imagining it?

**Vitruvius:** No. The game prefers the south when it places hills. `enable_balanced_elevation` makes it better, and it belongs into every `create_elevation`. A little of it remains even so.

TechChariot tried to split one great block of hills into two and then into four equal ones, each with fewer tiles and fewer clumps. He keeps these maps in his folder of **bad** examples, so that did not cure it.

If fairness matters, as on a tournament map, do not leave important hills to chance: let small lands carry them (`base_elevation`), at places you choose.

---

### 3

> **They ask:** In my rms I wrote `#const N (10 + 6 / 2)`, ten and half of six. I expected 13 but the map behaves as if it were something else.

**Vitruvius:** The game calculates strictly **from left to right**. Multiplication does not come first. So `(10 + 6 / 2)` is 8.

Write the product or the division at the front:

```
#const N (6 / 2 + 10)
```

That gives 13. Brackets within brackets are not allowed, so for longer sums make a `#const` for each step.

---

### 4

> **They ask:** In my rms I wrote `#const N (2 + 3 * 4)`, two and three times four. I expected 14 but the map behaves as if it were something else.

**Vitruvius:** The game calculates strictly **from left to right**. Multiplication does not come first. So `(2 + 3 * 4)` is 20.

Write the product or the division at the front:

```
#const N (3 * 4 + 2)
```

That gives 14. Brackets within brackets are not allowed, so for longer sums make a `#const` for each step.

---

### 5

> **They ask:** I want a river in the shape of a ring around the middle in the middle of my map

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + 19 cos t, y = 50 + 19 sin t. That gives 52 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six fords in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 16,143 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open fords cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

> **They ask:** All crossings should be open in every game.

**Vitruvius:** Then the dice go. Remove everything from `start_random` to the last `endif` above `<PLAYER_SETUP>` and write instead:

```
#const FIRST_GATE DOOR
#const SECOND_GATE DOOR
#const THIRD_GATE DOOR
```

The stamps themselves stay as they are, for they only name the gate. That is why I gave the gates names and did not write the terrain into each stamp.

---

### 6

> **They ask:** How can a circle grow step by step around each player, without lands?

**Vitruvius:** With placeholders, as TechChariot does in *Outbound Crawl*. One plays with terrains that nobody will see:

1. Around each start lies terrain A, everywhere else B.
2. `create_terrain C { base_terrain A land_percent 100 number_of_clumps 1 }` takes **one** of the circles of A.
3. Turn B into D, except near C: `spacing_to_specific_terrain C 1`.
4. The B that is left is a thin rim around C. Turn it into C. The circle has grown by one tile.
5. Turn D back into B, and begin again.

The rim must also keep away from the other circles, so that they do not run into each other. In the end all placeholders become real ground.

The price is length: his script has over 300,000 characters. I would only do it if circles of lands are not enough.

---

### 7

> **They ask:** Map idea: a river in the shape of a snake across the middle splits the map. Full script.

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + 12 sin 2t, y = 50 + 7 t. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen. That gives 48 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six fords in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 15,237 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open fords cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

> **They ask:** All crossings should be open in every game.

**Vitruvius:** Then the dice go. Remove everything from `start_random` to the last `endif` above `<PLAYER_SETUP>` and write instead:

```
#const FIRST_GATE DOOR
#const SECOND_GATE DOOR
#const THIRD_GATE DOOR
```

The stamps themselves stay as they are, for they only name the gate. That is why I gave the gates names and did not write the terrain into each stamp.

---

### 8

> **They ask:** Draw a wall of forest in the shape of a figure of eight on a random map

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + 21 sin t, y = 50 + 13 sin 2t. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen. That gives 65 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six gaps in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 18,926 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open gaps cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

> **They ask:** Can the wall be made of rock-hard palms instead? Desert style.

**Vitruvius:** Two words at the top make the wall and the gaps, and three places make the ground:

```
#const LINE PALM_DESERT
#const DOOR DESERT
```

Then replace `GRASS` by `DESERT` everywhere: in `base_terrain`, in `terrain_type` of the players, in the hills and in the two lines of `<TERRAIN_GENERATION>`. Change the `FOREST` there into `PALM_DESERT` as well, and take out the line with `LEAVES`, which do not lie in a desert.

All stamps follow by themselves, because they say only `LINE`.

---

### 9

> **They ask:** In my rms I wrote `#const N (100 - 20 / 2)`, a hundred less half of twenty. I expected 90 but the map behaves as if it were something else.

**Vitruvius:** The game calculates strictly **from left to right**. Multiplication does not come first. So `(100 - 20 / 2)` is 40.

Write the product or the division at the front:

```
#const N (20 / 2 * -1 + 100)
```

That gives 90. To subtract the result, multiply it by -1 and then add the other number. Brackets within brackets are not allowed, so for longer sums make a `#const` for each step.

---

### 10

> **They ask:** In my rms I wrote `#const N (30 - 10 - 4 * 2)`, thirty less ten less twice four. I expected 12 but the map behaves as if it were something else.

**Vitruvius:** The game calculates strictly **from left to right**. Multiplication does not come first. So `(30 - 10 - 4 * 2)` is 32.

Write the product or the division at the front:

```
#const N (4 * 2 * -1 + 30 - 10)
```

That gives 12. To subtract the result, multiply it by -1 and then add the other number. Brackets within brackets are not allowed, so for longer sums make a `#const` for each step.

---

### 11

> **They ask:** Why do some modern maps write the same create_terrain line eight times in a row?

**Vitruvius:** To convert a terrain completely. One `create_terrain` with `land_percent 100` and 9320 clumps should turn all of it, but single tiles are left over. The same line once more takes the rest, and so on.

```
create_terrain DESERT { base_terrain DIRT3 land_percent 100 number_of_clumps 9320 set_scale_by_groups }
create_terrain DESERT { base_terrain DIRT3 land_percent 100 number_of_clumps 9320 set_scale_by_groups }
```

TechChariot repeats it eight times, and Henri Hallik notes the same about his *Charybdis*: the repetition is intended. It is needed most where the terrain was only a placeholder and nobody may see it in the end.

---

### 12

> **They ask:** In my rms I wrote `#const N (50 - 5 * 3)`, fifty less three times five. I expected 35 but the map behaves as if it were something else.

**Vitruvius:** The game calculates strictly **from left to right**. Multiplication does not come first. So `(50 - 5 * 3)` is 135.

Write the product or the division at the front:

```
#const N (5 * 3 * -1 + 50)
```

That gives 35. To subtract the result, multiply it by -1 and then add the other number. Brackets within brackets are not allowed, so for longer sums make a `#const` for each step.

---

### 13

> **They ask:** I want something pretty. Maybe a river in the shape of a flower with five petals?

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + (16 + 5 cos 5t) cos t, y = 50 + (16 + 5 cos 5t) sin t. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen. That gives 63 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six fords in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 18,643 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open fords cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

---

### 14

> **They ask:** What is wrong here?
>
> ```
> create_object GOLD {
>   set_gaia_object_only
>   number_of_groups 5
>   min_distance_map_edge 3
> }
> ```

**Vitruvius:** The word is `min_distance_to_map_edge`. Two letters are missing, and an unknown word does not do what you wished:

```
create_object GOLD {
  set_gaia_object_only
  number_of_groups 5
  min_distance_to_map_edge 3
}
```

Do not be ashamed: the same slip stands in the template of a very experienced map maker. One does not notice it, for the gold appears all the same, only sometimes at the very edge.

---

### 15

> **They ask:** What do the borders in a small create_land do? left_border 45 right_border 49 top_border 77 bottom_border 17

**Vitruvius:** They build a fence around the land. The place is 48 80 and the land is small, so each border ends three percent beside it:

- left: 48 - 3 = 45
- right: 100 - 48 - 3 = 49
- top: 80 - 3 = 77
- bottom: 100 - 80 - 3 = 17

The right and the bottom border are counted from their own edge of the map, which is why one subtracts from 100.

With `number_of_tiles 0` the land stays as large as its `base_size` and does not grow. So it lies exactly where you want it. A hundred of these in a row, and you can draw whatever you like.

---

### 16

> **They ask:** Draw a river in the shape of a figure of eight on a random map

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + 21 sin t, y = 50 + 13 sin 2t. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen. That gives 65 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six fords in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 19,088 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open fords cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

---

### 17

> **They ask:** In my rms I wrote `#const N (8 + 4 * 10 / 5)`, eight and four fifths of ten. I expected 16 but the map behaves as if it were something else.

**Vitruvius:** The game calculates strictly **from left to right**. Multiplication does not come first. So `(8 + 4 * 10 / 5)` is 24.

Write the product or the division at the front:

```
#const N (4 * 10 / 5 + 8)
```

That gives 16. Brackets within brackets are not allowed, so for longer sums make a `#const` for each step.

---

### 18

> **They ask:** For Valentine: a map with a river in the shape of a heart

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: the well known heart curve, x = 16 sin³ t and y = 13 cos t - 5 cos 2t - 2 cos 3t - cos 4t, made larger. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen. That gives 59 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six fords in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 17,716 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open fords cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

> **They ask:** All crossings should be open in every game.

**Vitruvius:** Then the dice go. Remove everything from `start_random` to the last `endif` above `<PLAYER_SETUP>` and write instead:

```
#const FIRST_GATE DOOR
#const SECOND_GATE DOOR
#const THIRD_GATE DOOR
```

The stamps themselves stay as they are, for they only name the gate. That is why I gave the gates names and did not write the terrain into each stamp.

---

### 19

> **They ask:** For Valentine: a map with a wall of forest in the shape of a heart

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: the well known heart curve, x = 16 sin³ t and y = 13 cos t - 5 cos 2t - 2 cos 3t - cos 4t, made larger. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen. That gives 59 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six gaps in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 17,554 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open gaps cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

---

### 20

> **They ask:** How do I see where the hills of my map are while I test it?

**Vitruvius:** Dye them. TechChariot does this in an example:

```
create_terrain DIRT
{
  base_terrain GRASS3
  land_percent 100
  number_of_clumps 9320
  set_scale_by_groups
  height_limits 4 7
}
```

`height_limits 4 7` colours only the high tiles, from height 4 to 7. Put it at the end of `<TERRAIN_GENERATION>`, with the ground of your map as `base_terrain`. One look at the small map and you know all.

Take it out again before you publish the map.

---

### 21

> **They ask:** Map idea: a wall of forest in the shape of a snake across the middle splits the map. Full script.

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + 12 sin 2t, y = 50 + 7 t. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen. That gives 48 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six gaps in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 15,075 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open gaps cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

---

### 22

> **They ask:** I want something pretty. Maybe a wall of forest in the shape of a flower with five petals?

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + (16 + 5 cos 5t) cos t, y = 50 + (16 + 5 cos 5t) sin t. Then everything is turned by 45 degrees about the middle, because the game shows the map standing on its corner; otherwise the figure would lie crooked on the screen. That gives 63 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six gaps in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 18,481 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open gaps cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

---

### 23

> **They ask:** How does a map make something different every game, but still fair?

**Vitruvius:** Roll the dice about **pairs**. In *Charybdis* by Henri Hallik there are three pairs of short cuts, and the two of a pair lie opposite each other. The dice shut one whole pair:

```
start_random
    percent_chance 33 #define OUTER_LOCKED
    percent_chance 34 #define MIDDLE_LOCKED
    percent_chance 33 #define INNER_LOCKED
end_random
```

Each player therefore has the same shut door on his side. A second throw decides who starts on which side, so that no colour always has the same place.

Fairness means: whatever the dice give to one, they give to the other too.

---

### 24

> **They ask:** can you make a map with a river in the shape of a spiral that winds into the middle? whole rms please

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + (3 + 2.3 t) cos t, y = 50 + (3 + 2.3 t) sin t. That gives 40 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six fords in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 13,432 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open fords cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

---

### 25

> **They ask:** I want a wall of forest in the shape of a ring around the middle in the middle of my map

**Vitruvius:** A shape like this cannot be left to chance. One draws it with many small lands, each of which has its own calculated place, like the stones of a mosaic.

- The line, in percent of the map: x = 50 + 19 cos t, y = 50 + 19 sin t. That gives 52 stamps.
- A stamp is seven tiles wide, and the next one comes before it ends. So the line stays whole on every size of map.
- The borders around each stamp are so narrow that it cannot wander.
- There are six gaps in three pairs. In every game one pair is shut, and nobody knows which until he has scouted.

> *[File of 15,981 characters, whole in the lesson itself.]*

I have laid out the stamps for map sizes from Tiny to Gigantic: the line is whole, the open gaps cut it, and the towns stand clear of it. I have not played it in the game. The technique is that of Henri Hallik's *Charybdis*, a map with two spirals; the lines here are our own.

> **They ask:** Can the wall be made of rock-hard palms instead? Desert style.

**Vitruvius:** Two words at the top make the wall and the gaps, and three places make the ground:

```
#const LINE PALM_DESERT
#const DOOR DESERT
```

Then replace `GRASS` by `DESERT` everywhere: in `base_terrain`, in `terrain_type` of the players, in the hills and in the two lines of `<TERRAIN_GENERATION>`. Change the `FOREST` there into `PALM_DESERT` as well, and take out the line with `LEAVES`, which do not lie in a desert.

All stamps follow by themselves, because they say only `LINE`.

---

### 26

> **They ask:** How do I draw a curved road or river on a random map?

**Vitruvius:** As a mosaic. Take the curve, for example a ring: x = 50 + 20 cos t, y = 50 + 20 sin t. Go along it in small steps, and put a little land at each step:

```
create_land { terrain_type SHALLOW number_of_tiles 0 base_size 3 land_position 70 50 left_border 67 right_border 27 top_border 47 bottom_border 47 other_zone_avoidance_distance 0 zone 50 }
```

Three rules:
- The steps must be smaller than the stamp, or the line has holes. With `base_size 3` a stamp is seven tiles wide, and two percent of a Gigantic map are almost five tiles. So do not go further than two percent at a time.
- All stamps get the **same zone**, or they push each other away.
- Place the players first, and the line far enough from them.

Tell me the shape and I will write the whole map.

---

### 27

> **They ask:** A shut short cut made of trees, how is that done?

**Vitruvius:** A land with a terrain of forest, just as wide as the passage. In *Charybdis* it is mangrove, 55: ships cannot pass and soldiers cannot pass, until somebody cuts a way through.

```
create_land
{
  terrain_type 55
  number_of_tiles 0
  base_size 3
  land_position 48 80
  left_border 45
  right_border 49
  top_border 77
  bottom_border 17
  other_zone_avoidance_distance 0
  zone 40
}
```

The other short cuts get shallows (4) instead. So the map changes while one plays, without a single line of XS. Whoever cuts first, owns the new road.

---

[Back to the list](README.md)
