# Pictures painted on the ground, page 1 of 1

### 1

> **They ask:** How did somebody get the Facebook logo into an Acropolis map?

**Vitruvius:** With very many small lands. In *Acropolif* by hszemi the picture consists of 787: 612 of water for the blue disc and 175 of snow for the white f. Each looks like this:

```
create_land
{
  terrain_type  SNOW
  land_position 33 64
  base_size 1
  number_of_tiles 0
}
```

Nobody typed that. The head of the file says that it was made with a tool, image-to-rms.aoe2.se, which turns a picture into such lands. The guide by Zetnus mentions a tool of this kind too.

If you want to do the same:
- Use few colours and broad strokes. One percent of the map is the finest point.
- Each colour becomes a terrain. Water and snow give a strong contrast; snow is also walkable.
- Keep the picture away from the players.
- Be careful with trademarks if you publish it. Your own badge is safer, and more beautiful.

---

### 2

> **They ask:** Give me only the lands for an arch of forest, open to the bottom of the screen, like a bridge.

**Vitruvius:** > *[File of 3,869 characters, whole in the lesson itself.]*

Put them into `<LAND_GENERATION>`, after the players.

It is half an ellipse, 18.2 percent to each side and 14 deep, with a land every 4 degrees, turned by 225 degrees. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. With this turn the arc is open to the bottom. Add 90 to the turn and it opens on the next side.

---

### 3

> **They ask:** I painted a letter with lands and in the game it lies askew. Why?

**Vitruvius:** Because you drew on a square with level edges, and the game shows that square standing on its corner. Everything is turned by 45 degrees.

Turn the picture beforehand. Count from the middle of your drawing: `u` steps to the right, `v` steps down. Then

```
land_position (50 + u - 2v) (50 + u + 2v)
```

Reckon the two numbers and write only the results into the script. One step right adds 1 to both; one step down takes 2 from the first and adds 2 to the second. The 2 is there because the map is shown half as high as it is wide; with 1 your letter would be upright but squashed.

---

### 4

> **They ask:** In the map Fossil I found the comment `Rib Three v5: I: 2.5 R: 18 XO: 0 YO: 0 OA: 135 XS: 2.25 YS: 1`. What do these numbers mean, and can you give me the lands?

**Vitruvius:** They are what the author, BPDrej, fed to a shape tool. I tested this reading on the map itself, and it gives every place of all six ribs exactly:

- **I**: one land every 2.5 degrees, 72 for half a circle
- **R**: the radius, 18 percent of the map
- **XS, YS**: stretch; 2.25 times as wide as deep
- **XO, YO**: moved before the turn; 0 here
- **OA**: the whole turned by 135 degrees about the middle

The steps for each angle a = 0, 2.5, 5 ...:
1. x = 18 · 2.25 · cos a, y = 18 · sin a + 0
2. turn: X = x · cos 135° - y · sin 135°, Y = x · sin 135° + y · cos 135°
3. add 50 to both and round

Rounding makes some places equal. I leave the doubles out, so 68 lands remain of 72:

> *[File of 5,847 characters, whole in the lesson itself.]*

`GRAVEL` needs `#const GRAVEL 70` above, as in that map. What A, F and SF stand for I do not know; they are 0 everywhere in it.

---

### 5

> **They ask:** Give me only the lands for a bowl of water, open to the top of the screen.

**Vitruvius:** > *[File of 4,004 characters, whole in the lesson itself.]*

Put them into `<LAND_GENERATION>`, after the players.

It is half an ellipse, 18.2 percent to each side and 14 deep, with a land every 4 degrees, turned by 45 degrees. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. With this turn the arc is open to the top. Add 90 to the turn and it opens on the next side.

---

### 6

> **They ask:** Paint an anchor in water in the middle of a random map. It should stand upright when I look at the map.

**Vitruvius:** I drew it first with signs:

```
......###......
.....#####.....
......###......
......###......
...#########...
...#########...
......###......
......###......
......###......
......###......
##....###....##
###...###...###
####..###..####
.#############.
..###########..
....#######....
......###......
```

Each `#` becomes one little land. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. Therefore a step to the right adds 1 to both numbers, and a step down takes 2 from the first and adds 2 to the second. Two, because the screen shows the map only half as high as it is wide. So the picture stands upright, not askew and not squashed.

> *[Map of 17,520 characters, whole in the lesson itself.]*

The lands overlap, and `DOT` makes them larger on larger maps, so the strokes have no gaps on any size from Tiny to Ludicrous (on some sizes a few tiles of ground remain enclosed in a narrow corner). The players stand in a circle well outside, and ships have little use here: the water is a picture and an obstacle. I calculated all this; I have not played it.

---

### 7

> **They ask:** Something is off in this piece of a nomad map, but I do not see it.
>
> ```
> create_object VILLAGER
> {
>     set_place_for_every_player
> if LUDIKRIS_MAP
>     temp_min_distance_group_placement  45
> else
>     temp_min_distance_group_placement  15
> endif
>     avoid_forest_zone 2
>     min_distance_group_placement 2
> }
> endif
> ```

**Vitruvius:** One `endif` too many. There is one `if` (`LUDIKRIS_MAP`) and its `endif` stands inside the brackets. The second, after the closing bracket, closes nothing.

```
create_object VILLAGER
{
    set_place_for_every_player
if LUDIKRIS_MAP
    temp_min_distance_group_placement  45
else
    temp_min_distance_group_placement  15
endif
    avoid_forest_zone 2
    min_distance_group_placement 2
}
```

Perhaps the villagers once stood inside a condition themselves. If that was the wish, put the `if` back in front and keep the `endif`.

Count them whenever you remove a condition: as many `endif` as `if`. An `elseif` or `else` needs none.

---

### 8

> **They ask:** In the map Fossil I found the comment `Rib One v5: I: 2.5 R: 10 XO: 0 YO: 40 OA: 135 XS: 2 YS: 1`. What do these numbers mean, and can you give me the lands?

**Vitruvius:** They are what the author, BPDrej, fed to a shape tool. I tested this reading on the map itself, and it gives every place of all six ribs exactly:

- **I**: one land every 2.5 degrees, 72 for half a circle
- **R**: the radius, 10 percent of the map
- **XS, YS**: stretch; 2 times as wide as deep
- **XO, YO**: moved before the turn; 40 here
- **OA**: the whole turned by 135 degrees about the middle

The steps for each angle a = 0, 2.5, 5 ...:
1. x = 10 · 2 · cos a, y = 10 · sin a + 40
2. turn: X = x · cos 135° - y · sin 135°, Y = x · sin 135° + y · cos 135°
3. add 50 to both and round

Rounding makes some places equal. I leave the doubles out, so 54 lands remain of 72:

> *[File of 4,606 characters, whole in the lesson itself.]*

`GRAVEL` needs `#const GRAVEL 70` above, as in that map. What A, F and SF stand for I do not know; they are 0 everywhere in it.

---

### 9

> **They ask:** If I paint with one land per percent of the map, how large must base_size be?

**Vitruvius:** The squares must be at least as wide as the steps. One percent is a hundredth of the side; a land is 2 · `base_size` + 1 tiles wide.

| map | side | 1 percent | smallest base_size for a full grid |
|---|---|---|---|
| Tiny | 120 | 1.2 tiles | 1 (3 tiles) |
| Medium | 168 | 1.7 | 1 |
| Large | 220 | 2.2 | 1 |
| Giant | 240 | 2.4 | 1 |
| Ludicrous | 480 | 4.8 | 2 (5 tiles) |

With `base_size 1` a picture would therefore break into a grid of dots on Ludicrous.

This is for a grid in which every percent is filled. If the picture is turned so as to stand upright on the screen, its points lie like the black fields of a chessboard and the gaps are wider. Then take 2, and 5 on Ludicrous. If you also draw the height with double steps, so that the picture is not squashed, take 2 up to Medium, 3 on the next two sizes, 4 on Giant and 7 on Ludicrous.

Also write `number_of_tiles 0`. Otherwise each land grows beyond its square, and the edges blur.

---

### 10

> **They ask:** Write me a little Python tool that turns a drawing made of # signs into lands for a random map.

**Vitruvius:** ```python
def paint(picture, terrain, base='DOT'):
    rows = picture.strip().split('\n')
    h, w = len(rows), max(map(len, rows))
    out = []
    for r, row in enumerate(rows):
        for c, sign in enumerate(row):
            if sign == '#':
                u, v = c - w // 2, r - h // 2
                out.append(f'create_land {{ terrain_type {terrain} number_of_tiles 0 base_size {base} land_position {50 + u - 2 * v} {50 + u + 2 * v} other_zone_avoidance_distance 0 zone 50 }}')
    return '\n'.join(out)


print(paint("""
#####
#....
###..
#....
#....
""", 'FOREST'))
```

Each `#` becomes a land. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. The tool takes that into account, and also that the screen shows everything half as high, so the picture stands upright in its true form.

- `DOT` is the size of the little squares. One step of the picture is 1 percent to the side and 2 down, which is more tiles on a larger map, so the squares must grow with it. Write this above the lands:

```
/* The little squares grow with the map, so that the strokes have no gaps */
if LUDIKRIS_MAP
  #const DOT 7
elseif GIGANTIC_MAP
  #const DOT 4
elseif HUGE_MAP
  #const DOT 3
elseif LARGE_MAP
  #const DOT 3
else
  #const DOT 2
endif
```

- Make the strokes two or three signs thick, or thin gaps close up on a small map.
- Keep the drawing within about 17 signs each way, if the players stand in a circle of radius 40.
- Lands that come later lie on top. Paint the background first.

Put the output into `<LAND_GENERATION>` after the players.

---

### 11

> **They ask:** Is Comet V2 by BPDrej a complete map for playing?

**Vitruvius:** As I read the file: no, rather a painting with players in it. It paints a comet with a green tail and a ring of dirt, and sets each player down at a fixed place. But its only object is `TOWN_CENTER`. I find no villagers, no scout, no gold, no stone, no wood, no sheep. `<ELEVATION_GENERATION>` and `<TERRAIN_GENERATION>` are empty.

To play on it one would have to add at least the villagers, a scout, food, gold, stone and forests. The comet can stay as it is. Tell me if I shall write that part; the name of the author remains in the file.

---

### 12

> **They ask:** How can the ribs in BPDrej's Fossil map be hills, exactly in the shape of the ribs?

**Vitruvius:** In two steps. First the bones are laid as lands of gravel. Then the hills are allowed only there:

```
<ELEVATION_GENERATION>
create_elevation 5
{
  base_terrain GRAVEL
  number_of_tiles 10000
  number_of_clumps 9320
  set_scale_by_size
  set_scale_by_groups
  enable_balanced_elevation
}
```

There are far more tiles and clumps than the gravel has room for, so nearly all of it is lifted. Around it lies dry grass, which is not `GRAVEL`, and stays flat.

The gravel must come from `<LAND_GENERATION>`. Hills are made before `<TERRAIN_GENERATION>`, so they do not see a terrain that is painted there.

Afterwards the map paints the high parts in another colour with `height_limits 5 7`. That makes the ridges easy to see.

---

### 13

> **They ask:** This map file is 849 KB long. It has four parts, `if P2`, `elseif P4`, `elseif P6`, `elseif P8`, and each paints the same picture with 3,700 lands. Only the player lands differ. Can it be made smaller?

**Vitruvius:** Yes. Paint once, and let only the players depend on the condition:

```
/* the picture, once */
L { ... }

if P2
  /* player lands for two */
elseif P4
  /* player lands for four */
endif
```

This script does it, and looks for itself which lands are common to all parts:

```python
import re, sys

text = open(sys.argv[1], encoding='utf-8', errors='replace').read()
parts = re.split(r'^(?:if|elseif) (P\d)\n', text, flags=re.M)
head, names, bodies = parts[0], parts[1::2], parts[2::2]
bodies[-1], tail = bodies[-1].split('\nendif\n', 1)

def split(body):
    lines = [l for l in body.strip().split('\n') if l.strip()]
    return [l for l in lines if 'assign_to' not in l], [l for l in lines if 'assign_to' in l]

pictures, players = zip(*(split(b) for b in bodies))
common = set(pictures[0]).intersection(*pictures[1:])
out = head + '/* The picture, the same for every number of players */\n'
out += '\n'.join(l for l in dict.fromkeys(pictures[0]) if l in common) + '\n/* What differs */\n'
for i, name in enumerate(names):
    extra = [l for l in dict.fromkeys(pictures[i]) if l not in common]
    out += ('if ' if i == 0 else 'elseif ') + name + '\n' + '\n'.join(extra + players[i]) + '\n'
open(sys.argv[2], 'w', encoding='utf-8').write(out + 'endif\n' + tail)
```

`python3 shrink.py Comet_V2.rms Comet_small.rms`

I ran it on *Comet V2* by BPDrej: 849,658 signs became 217,312, and for each number of players exactly the same lands remain. One part had a land more than the others, and that is kept as well. Their **order** changes, which matters only where lands of different terrain lie on top of each other, so look at the map once afterwards. Keep the author's name in it.

---

### 14

> **They ask:** My berries have `avoid_actor_area 66`, but they stand right beside the other things. I have no other line with 66.

**Vitruvius:** Then there is nothing to avoid. The number is only a name, and somebody must first bear it:

```
create_object GOLD
{
  set_place_for_every_player
  set_gaia_object_only
  number_of_objects 7
  set_tight_grouping
  min_distance_to_players 11
  max_distance_to_players 14
  actor_area 66
  actor_area_radius 8
}
create_object FORAGE
{
  set_gaia_object_only
  number_of_objects 6
  set_tight_grouping
  avoid_actor_area 66
}
```

`actor_area 66` draws the circle around the gold, `avoid_actor_area 66` keeps the berries out of it. The gold must be created **first**. Such a lonely `avoid_actor_area` is often left behind when one copies an object from another map.

---

### 15

> **They ask:** Give me only the lands for a crescent of forest, open to the right of the screen, in the middle of the map.

**Vitruvius:** > *[File of 3,869 characters, whole in the lesson itself.]*

Put them into `<LAND_GENERATION>`, after the players.

It is half an ellipse, 18.2 percent to each side and 14 deep, with a land every 4 degrees, turned by 135 degrees. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. With this turn the arc is open to the right. Add 90 to the turn and it opens on the next side.

---

### 16

> **They ask:** What does `L` mean in this map?
>
> ```
> #const L 32
> ...
> L { land_percent 0 land_position 29 40 base_size 1 }
> L { terrain_type DIRT land_percent 0 land_position 82 38 base_elevation 1 base_size 1 }
> ```

**Vitruvius:** It stands for `create_land`. The author, BPDrej, gives the name `L` the number 32 and then writes `L { ... }` for every land; the word `create_land` occurs nowhere in the file. With thousands of lands this saves much space.

I must be honest: I know this from that one map. The guide by Zetnus does not describe it, and none of the other maps I have read does it. So it seems that the game takes the number of a command in place of its word, but I would not build upon it. In my own maps I write `create_land`. A checker would also call every such line unknown.

---

### 17

> **They ask:** Paint the letter V in forest in the middle of a random map. It should stand upright when I look at the map.

**Vitruvius:** I drew it first with signs:

```
###...........###
###...........###
.###.........###.
.###.........###.
..###.......###..
..###.......###..
...###.....###...
...###.....###...
....###...###....
....####.####....
....#########....
.....#######.....
......#####......
......#####......
.......###.......
.......###.......
........#........
```

Each `#` becomes one little land. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. Therefore a step to the right adds 1 to both numbers, and a step down takes 2 from the first and adds 2 to the second. Two, because the screen shows the map only half as high as it is wide. So the picture stands upright, not askew and not squashed.

> *[Map of 15,922 characters, whole in the lesson itself.]*

The lands overlap, and `DOT` makes them larger on larger maps, so the strokes have no gaps on any size from Tiny to Ludicrous (on some sizes a few tiles of ground remain enclosed in a narrow corner). The players stand in a circle well outside, and the wood can be cut, so a shape of forest opens in the late game. I calculated all this; I have not played it.

---

### 18

> **They ask:** Check this please.
>
> ```
> create_object ROCK2
> {
> 	number_of_objects
> 	number_of_groups 20
> 	set_loose_grouping
> 	set_scaling_to_map_size
> 	min_distance_group_placement 5
> 	temp_min_distance_group_placement 30
> 	terrain_to_place_on DLC_DRYGRASS
> }
> ```

**Vitruvius:** `number_of_objects` has no number. The game expects one there, and the next thing it finds is the word `number_of_groups`. I cannot promise what it makes of that, so do not leave it to chance:

```
create_object ROCK2
{
	number_of_objects 3
	number_of_groups 20
	set_loose_grouping
	set_scaling_to_map_size
	min_distance_group_placement 5
	temp_min_distance_group_placement 30
	terrain_to_place_on DLC_DRYGRASS
}
```

I took 3 because the other rocks of that map, those with `set_loose_grouping`, also come in threes. For single rocks write 1.

---

### 19

> **They ask:** Paint a sword in forest in the middle of a random map. It should stand upright when I look at the map.

**Vitruvius:** I drew it first with signs:

```
......#......
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.....###.....
.###########.
.###########.
.....###.....
.....###.....
....#####....
.....###.....
```

Each `#` becomes one little land. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. Therefore a step to the right adds 1 to both numbers, and a step down takes 2 from the first and adds 2 to the second. Two, because the screen shows the map only half as high as it is wide. So the picture stands upright, not askew and not squashed.

> *[Map of 12,721 characters, whole in the lesson itself.]*

The lands overlap, and `DOT` makes them larger on larger maps, so the strokes have no gaps on any size from Tiny to Ludicrous. The players stand in a circle well outside, and the wood can be cut, so a shape of forest opens in the late game. I calculated all this; I have not played it.

---

### 20

> **They ask:** I saw a map with a giant skeleton in the ground, a spine with ribs that are ridges. Make me a smaller one in the middle of the map, for a normal start with a Town Center.

**Vitruvius:** You speak of *Fossil* by BPDrej, I believe. This one is my own, built with that idea:

> *[Map of 16,419 characters, whole in the lesson itself.]*

How the bones are made:
- The spine is a row of little lands with equal numbers, `33 33` to `67 67`. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. So it lies level from left to right.
- Each rib is half an ellipse, calculated and turned by 135 degrees, so that it is open to the right.
- All bones are `DIRT` and the rest is grass. `create_elevation` with `base_terrain DIRT` therefore lifts only the bones. That works because the dirt was laid in `<LAND_GENERATION>`; the hills do not see terrains made later.

Units walk over the bones. They are high ground, not walls: whoever holds a rib fights from above. I have calculated the places, not played the map.

---

### 21

> **They ask:** I need a Python script that gives me curved ridges or rivers as lands for my map.

**Vitruvius:** ```python
import math

def arc(radius, offset=0, turn=135, stretch=1, step=2.5, sweep=180):
    """Places on an arc, in percent of the map. offset moves it along its own axis, turn rotates it about the middle."""
    c, s = math.cos(math.radians(turn)), math.sin(math.radians(turn))
    places = []
    for k in range(int(sweep / step)):
        a = math.radians(k * step)
        x, y = radius * stretch * math.cos(a), radius * math.sin(a) + offset
        place = (math.floor(50 + x * c - y * s + .5), math.floor(50 + x * s + y * c + .5))
        if place not in places:
            places.append(place)
    return places

def lands(places, terrain, base=4):
    return '\n'.join(f'create_land {{ base_size {base} land_position {x} {y} terrain_type {terrain} number_of_tiles 0 }}' for x, y in places)


print(lands(arc(radius=18, stretch=2.25), 'DIRT'))
```

The arguments:
- `radius`: how deep the arc is, in percent of the map
- `stretch`: how many times wider it is
- `offset`: pushes it along its axis, so that several stand one behind the other
- `turn`: 135 opens it to the right of the screen, 225 to the bottom, 315 to the left, 45 to the top
- `step`: degrees between two lands. Large arcs need small steps.

I tested it against a real map, *Fossil* by BPDrej. With the numbers in the comments there it gives every one of its six ribs, place for place.

---

### 22

> **They ask:** Where on the screen is land_position 20 80? I never know which corner is which.

**Vitruvius:** The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom.

So `20 80` lies near the bottom, a little above the lowest tip.

A simple way to reckon it:
- **right or left:** add the two numbers. Above 100 is right of the middle, below is left.
- **up or down:** first minus second. Positive is above the middle, negative below.

For `20 80`: the sum is 100, so neither left nor right; 20 - 80 = -60, so well down.

---

### 23

> **They ask:** Paint the trident of Neptune in water in the middle of a random map. It should stand upright when I look at the map.

**Vitruvius:** I drew it first with signs:

```
##......##......##
##......##......##
##......##......##
##......##......##
##......##......##
##......##......##
##################
##################
........##........
........##........
........##........
........##........
........##........
........##........
........##........
........##........
```

Each `#` becomes one little land. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. Therefore a step to the right adds 1 to both numbers, and a step down takes 2 from the first and adds 2 to the second. Two, because the screen shows the map only half as high as it is wide. So the picture stands upright, not askew and not squashed.

> *[Map of 15,305 characters, whole in the lesson itself.]*

The lands overlap, and `DOT` makes them larger on larger maps, so the strokes have no gaps on any size from Tiny to Ludicrous. The players stand in a circle well outside, and ships have little use here: the water is a picture and an obstacle. I calculated all this; I have not played it.

---

### 24

> **They ask:** Give me only the lands for a crescent of water, open to the left of the screen, in the middle of the map.

**Vitruvius:** > *[File of 4,004 characters, whole in the lesson itself.]*

Put them into `<LAND_GENERATION>`, after the players.

It is half an ellipse, 18.2 percent to each side and 14 deep, with a land every 4 degrees, turned by 315 degrees. The map stands on its corner on the screen: `0 0` is the left tip, `100 0` the top, `100 100` the right tip, `0 100` the bottom. With this turn the arc is open to the left. Add 90 to the turn and it opens on the next side.

---

### 25

> **They ask:** In the map Fossil I found the comment `Rib Six v5: I: 2.5 R: 10 XO: 0 YO: -45 OA: 135 XS: 2 YS: 1`. What do these numbers mean, and can you give me the lands?

**Vitruvius:** They are what the author, BPDrej, fed to a shape tool. I tested this reading on the map itself, and it gives every place of all six ribs exactly:

- **I**: one land every 2.5 degrees, 72 for half a circle
- **R**: the radius, 10 percent of the map
- **XS, YS**: stretch; 2 times as wide as deep
- **XO, YO**: moved before the turn; -45 here
- **OA**: the whole turned by 135 degrees about the middle

The steps for each angle a = 0, 2.5, 5 ...:
1. x = 10 · 2 · cos a, y = 10 · sin a - 45
2. turn: X = x · cos 135° - y · sin 135°, Y = x · sin 135° + y · cos 135°
3. add 50 to both and round

Rounding makes some places equal. I leave the doubles out, so 54 lands remain of 72:

> *[File of 4,643 characters, whole in the lesson itself.]*

`GRAVEL` needs `#const GRAVEL 70` above, as in that map. What A, F and SF stand for I do not know; they are 0 everywhere in it.

---

[Back to the list](README.md)
