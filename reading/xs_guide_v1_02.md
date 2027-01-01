# The language XS: its functions, its laws, and the false friends from C, page 2 of 7

### 138

> **They ask:** How do I turn the sign of a variable around?

**Vitruvius:** XS knows the minus only in front of a plain number, as in `-5`, not in front of a variable. Write `0 - a`, or `a * -1`.

---

### 139

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> rule goldenFleece
>     active
>     minInterval 5
> {
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (xsPlayerAttribute(p, cAttributeGold) >= 2000.0) {
>             xsChatData(xsGetPlayerName(p) + ' is as rich as Crassus.');
>             xsDisableSelf();
>             break;
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the quotes. Texts stand in double quotes only. All the rest is as you wrote it.

```xs
rule goldenFleece
    active
    minInterval 5
{
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsPlayerAttribute(p, cAttributeGold) >= 2000.0) {
            xsChatData(xsGetPlayerName(p) + " is as rich as Crassus.");
            xsDisableSelf();
            break;
        }
    }
}
```

---

### 140

> **They ask:** xsGetRandomNumberLH arguments?

**Vitruvius:** `int xsGetRandomNumberLH(int low, int high)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int roll = xsGetRandomNumberLH(1, 7);
    xsChatData("Alea iacta est: " + roll);
}
```

---

### 141

> **They ask:** How much gold does player 1 have right now?

**Vitruvius:** With `xsPlayerAttribute`. It gives the stock of any resource as a float.

```xs
void main() {
    float gold = xsPlayerAttribute(1, cAttributeGold);
    xsChatData("Gold: " + gold);
}
```

---

### 142

> **They ask:** How do I show a countdown on the screen?

**Vitruvius:** With `xsDisplayTimer`. A number of your own for the timer, a text with `<TIMER>` where the time shall stand, and how long.

```xs
void main() {
    xsDisplayTimer(1, "The siege begins in <TIMER>", 300);
}
```

---

### 143

> **They ask:** xsWriteInt arguments?

**Vitruvius:** `bool xsWriteInt(int data)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteInt(1453);
        xsCloseFile();
    }
}
```

---

### 144

> **They ask:** My Script Call box has a // comment in it and gives an error.

**Vitruvius:** Comments are not understood inside the box of a Script Call. Keep them in the `.xs` file.

---

### 145

> **They ask:** How do I find the size of the map in XS?

**Vitruvius:** With `xsGetMapHeight`. It gives the number of tiles on that side.

```xs
void main() {
    int height = xsGetMapHeight();
}
```

---

### 146

> **They ask:** What does `xsChatData("It is " + (20 - 0.5));` show in XS?

**Vitruvius:** 19. The first number, 20, is an int, so each step is cut to a whole number. The true value is 19.5; for that, begin with a float: `20.0 - 0.5` gives 19.500000.

---

### 147

> **They ask:** What does `strTrimEnd` take and give back?

**Vitruvius:** `string strTrimEnd(string str)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string clean = strTrimEnd("Roma  ");
}
```

---

### 148

> **They ask:** Where in the network buffer am I reading?

**Vitruvius:** With `xsGetReadNetDataPosition`. It gives the place of the next reading.

```xs
void main() {
    int at = xsGetReadNetDataPosition();
}
```

---

### 149

> **They ask:** Why is int a = 1, b = 2; an error in XS?

**Vitruvius:** XS takes one variable for each declaration. Write `int a = 1;` and then `int b = 2;`.

---

### 150

> **They ask:** How does XS read a variable of my triggers?

**Vitruvius:** With `xsTriggerVariable`. It takes the variable's number. It works only in a custom scenario, not in a random map.

```xs
void main() {
    int score = xsTriggerVariable(0);
}
```

---

### 151

> **They ask:** Which arguments does xsPlayerAttribute have in XS, and in what order?

**Vitruvius:** `float xsPlayerAttribute(int playerId, int resourceId)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float gold = xsPlayerAttribute(1, cAttributeGold);
    xsChatData("Gold: " + gold);
}
```

---

### 152

> **They ask:** How do I compare two names without minding capitals?

**Vitruvius:** With `strToLower`. Make both small first.

```xs
void main() {
    if (strToLower(xsGetPlayerName(1)) == "iulius") {
        xsChatData("Ave, Iuli!");
    }
}
```

---

### 153

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> void showShares() {
>     float total = 0.0;
>     for (p = 1; <= xsGetNumPlayers()) {
>         total += xsPlayerAttribute(p, cAttributeKills);
>     }
>     if (total == 0.0) {
>         xsChatData("No blood has been shed yet.");
>         return;
>     }
>     for (p = 1; <= xsGetNumPlayers()) {
>         float share = 100.0 * xsPlayerAttribute(p, cAttributeKills) / total;
>         xsChatData(xsGetPlayerName(p) + " has " + round(share, 1) + " percent of the kills.");
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

```xs
void showShares() {
    float total = 0.0;
    for (p = 1; <= xsGetNumPlayers()) {
        total = total + xsPlayerAttribute(p, cAttributeKills);
    }
    if (total == 0.0) {
        xsChatData("No blood has been shed yet.");
        return;
    }
    for (p = 1; <= xsGetNumPlayers()) {
        float share = 100.0 * xsPlayerAttribute(p, cAttributeKills) / total;
        xsChatData(xsGetPlayerName(p) + " has " + round(share, 1) + " percent of the kills.");
    }
}
```

---

### 154

> **They ask:** Signature of `xsVectorSetY`, please.

**Vitruvius:** `vector xsVectorSetY(vector v, float y)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    vector spot = vector(10.0, 40.0, 0.0);
    spot = xsVectorSetY(spot, xsVectorGetY(spot) + 5.0);
}
```

---

### 155

> **They ask:** Signature of `fstr`, please.

**Vitruvius:** `string fstr(string str)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string who = "Iulius";
    int gold = 250;
    xsChatData(fstr("{who} has {gold} gold."));
}
```

---

### 156

> **They ask:** xsGetObjectType arguments?

**Vitruvius:** `int xsGetObjectType(int playerId, int objectId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int type = xsGetObjectType(1, 82);
}
```

---

### 157

> **They ask:** How do I show the name of a unit on the map?

**Vitruvius:** With `xsGetUnitName`. It gives the present name of that one unit.

```xs
void main() {
    xsChatData("Here comes " + xsGetUnitName(101));
}
```

---

### 158

> **They ask:** xsDumpArrays arguments?

**Vitruvius:** `void xsDumpArrays()`. It gives nothing back. It takes nothing. For example:

```xs
void main() {
    int list = xsArrayCreateInt(3, 5);
    for (i = 0; < 3) {
        xsChatData("Value " + xsArrayGetInt(list, i));
    }
}
```

---

### 159

> **They ask:** Signature of `xsVectorGetZ`, please.

**Vitruvius:** `float xsVectorGetZ(vector v)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    vector spot = vector(12.5, 40.0, 2.0);
    float z = xsVectorGetZ(spot);
    xsChatData("z is " + z);
}
```

---

### 160

> **They ask:** How do I read the handicap of a player?

**Vitruvius:** With `xsGetHandicapMultiplier`. It gives a float between 1 and 2.

```xs
void main() {
    float handicap = xsGetHandicapMultiplier(1);
}
```

---

### 161

> **They ask:** How do I read one entry of an XS array of texts? list[2] is an error.

**Vitruvius:** With `xsArrayGetString`. XS has no square brackets; this function reads the place, counted from 0. Beyond the end it does not crash but gives a stand-in: `""`.

```xs
void main() {
    int list = xsArrayCreateString(8, "");
    string third = xsArrayGetString(list, 2);
}
```

---

### 162

> **They ask:** xsGetGameTime arguments?

**Vitruvius:** `int xsGetGameTime()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int minutes = xsGetGameTime() / 60;
    xsChatData("Minutes played: " + minutes);
}
```

---

### 163

> **They ask:** string title = "Roma"; at the top of my file prints garbage later.

**Vitruvius:** A text given to a global variable at its declaration is lost. Declare it as `string title = "";` and set it inside `main()`. Or write a small function that returns the text.

---

### 164

> **They ask:** why does this xs not load
>
> ```xs
> void sortUp(int list = -1) {
>     int last = xsArrayGetSize(list) - 1;
>     for (round1 = 0; < last) {
>         for (i = 0; < last) {
>             int a = list[i];
>             int b = list[i + 1];
>             if (a > b) {
>                 xsArraySetInt(list, i, b);
>                 xsArraySetInt(list, i + 1, a);
>             }
>         }
>     }
> }
>
> void main() {
>     int list = xsArrayCreateInt(5, 0);
>     for (i = 0; < 5) {
>         xsArraySetInt(list, i, xsGetRandomNumberLH(1, 100));
>     }
>     sortUp(list);
>     for (i = 0; < 5) {
>         xsChatData("Place " + i + ": " + xsArrayGetInt(list, i));
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the arrays. There are no square brackets. `xsArrayGetInt(list, i)` reads from an array. All the rest is as you wrote it.

```xs
void sortUp(int list = -1) {
    int last = xsArrayGetSize(list) - 1;
    for (round1 = 0; < last) {
        for (i = 0; < last) {
            int a = xsArrayGetInt(list, i);
            int b = xsArrayGetInt(list, i + 1);
            if (a > b) {
                xsArraySetInt(list, i, b);
                xsArraySetInt(list, i + 1, a);
            }
        }
    }
}

void main() {
    int list = xsArrayCreateInt(5, 0);
    for (i = 0; < 5) {
        xsArraySetInt(list, i, xsGetRandomNumberLH(1, 100));
    }
    sortUp(list);
    for (i = 0; < 5) {
        xsChatData("Place " + i + ": " + xsArrayGetInt(list, i));
    }
}
```

---

### 165

> **They ask:** How do I take 3 pierce armor away from a unit?

**Vitruvius:** Build the number for 3 first, class times 256 plus 3, then multiply the whole by -1 and use `cAddAttribute`: `(cDamageClassPierce * 256 + 3) * -1`.

---

### 166

> **They ask:** How do I save a float?

**Vitruvius:** With `xsWriteFloat`. It writes the number in 4 bytes. Read it back with `xsReadFloat`, not with `xsReadInt`.

```xs
void main() {
    if (xsCreateFile(false)) {
        xsWriteFloat(2.75);
        xsCloseFile();
    }
}
```

---

### 167

> **They ask:** Is there a type for a kind of object, and not only for a unit on the map?

**Vitruvius:** With `xsGetObjectType`. Yes. Player first, then the object.

```xs
void main() {
    int type = xsGetObjectType(1, 82);
}
```

---

### 168

> **They ask:** Colour the players' names in a welcome message that lists everybody and his civilization. XS.

**Vitruvius:** The tag before the name gives the colour of the player.

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        string line = xsGetPlayerColorTag(p) + xsGetPlayerName(p);
        line = line + " leads the " + xsGetPlayerCivName(p);
        xsChatData(line);
    }
}
```

---

### 169

> **They ask:** Write a small XS library file with min, max and clamp for ints, and show how another file uses it.

**Vitruvius:** XS has none of the three, so here they are, with a `main` that tries them. To share them, put the first three into `tools.xs` and write `include "tools.xs";` at the top of the other file.

```xs
int least(int a = 0, int b = 0) {
    if (a < b) {
        return (a);
    }
    return (b);
}

int most(int a = 0, int b = 0) {
    if (a > b) {
        return (a);
    }
    return (b);
}

int clamp(int value = 0, int low = 0, int high = 0) {
    return (least(most(value, low), high));
}

void main() {
    xsChatData("Clamped: " + clamp(140, 0, 100));
}
```

---

### 170

> **They ask:** How do I get the y out of a position?

**Vitruvius:** With `xsVectorGetY`. It takes out the second number of a vector.

```xs
void main() {
    vector spot = vector(12.5, 40.0, 0.0);
    float y = xsVectorGetY(spot);
    xsChatData("y is " + y);
}
```

---

### 171

> **They ask:** Signature of `strStartsWith`, please.

**Vitruvius:** `bool strStartsWith(string str, string prefix)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    bool roman = strStartsWith("Roma aeterna", "Roma");
}
```

---

### 172

> **They ask:** Signature of `xsUnsyncGetZoom`, please.

**Vitruvius:** `float xsUnsyncGetZoom(int playerId)`. It gives back a `float`. `playerId` may be left out. For example:

```xs
void main() {
    float zoom = xsUnsyncGetZoom();
}
```

---

### 173

> **They ask:** In XS, what is the result of `100.0 * 1 / 3`?

**Vitruvius:** 33.333332. The first number, 100.0, is a float, and so is the result.

---

### 174

> **They ask:** Write an XS function that returns the largest number in an int array.

**Vitruvius:** It takes the array's number, begins with the first value and keeps whatever is greater.

```xs
int largest(int list = -1) {
    int best = xsArrayGetInt(list, 0);
    for (i = 1; < xsArrayGetSize(list)) {
        int value = xsArrayGetInt(list, i);
        if (value > best) {
            best = value;
        }
    }
    return (best);
}

void main() {
    int list = xsArrayCreateInt(4, 0);
    xsArraySetInt(list, 0, 12);
    xsArraySetInt(list, 1, 40);
    xsArraySetInt(list, 2, 7);
    xsChatData("The largest is " + largest(list));
}
```

---

### 175

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> int record = 0;
>
> string book() {
>     return "my_scenario";
> }
>
> void loadRecord() {
>     if (xsOpenFile(book())) {
>         record = xsReadInt();
>         xsCloseFile();
>     }
> }
>
> void saveRecord(int score) {
>     if (score <= record) {
>         return;
>     }
>     record = score;
>     if (xsCreateFile(false)) {
>         xsWriteInt(record);
>         xsCloseFile();
>     }
> }
>
> void main() {
>     loadRecord();
>     xsChatData("The record stands at " + record);
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.

The whole script, mended:

```xs
int record = 0;

string book() {
    return ("my_scenario");
}

void loadRecord() {
    if (xsOpenFile(book())) {
        record = xsReadInt();
        xsCloseFile();
    }
}

void saveRecord(int score = 0) {
    if (score <= record) {
        return;
    }
    record = score;
    if (xsCreateFile(false)) {
        xsWriteInt(record);
        xsCloseFile();
    }
}

void main() {
    loadRecord();
    xsChatData("The record stands at " + record);
}
```

---

### 176

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> void main() {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         double gold = xsPlayerAttribute(p, cAttributeGold);
>         gold += 200.0;
>         xsSetPlayerAttribute(p, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- There is no `double`; the kind is called `float`.

The whole script, mended:

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        float gold = xsPlayerAttribute(p, cAttributeGold);
        gold = gold + 200.0;
        xsSetPlayerAttribute(p, cAttributeGold, gold);
    }
}
```

---

### 177

> **They ask:** How do I split a text at the commas?

**Vitruvius:** With `strSplit`. It gives the number of an array of texts. The third argument, the most cuts, must be given.

```xs
void main() {
    int parts = strSplit("gold,wood,stone", ",", 10);
    for (i = 0; < xsArrayGetSize(parts)) {
        xsChatData("Part: " + xsArrayGetString(parts, i));
    }
}
```

---

### 178

> **They ask:** How many parameters may an XS function have?

**Vitruvius:** Twelve at most. If you need more, pass an array or keep the values in global variables.

---

### 179

> **They ask:** Which arguments does xsCeilToInt have in XS, and in what order?

**Vitruvius:** `int xsCeilToInt(float value)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    float villagers = 23.0;
    int groups = xsCeilToInt(villagers / 5);
    xsChatData("Groups: " + groups);
}
```

---

### 180

> **They ask:** Signature of `xsArrayResizeInt`, please.

**Vitruvius:** `bool xsArrayResizeInt(int arrayId, int newSize)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateInt(8, 0);
    xsArrayResizeInt(list, 16);
}
```

---

### 181

> **They ask:** Which value has 1 / 3.0 * 90 in XS?

**Vitruvius:** 0. The first number, 1, is an int, so each step is cut to a whole number. The true value is 30; for that, begin with a float: `1.0 / 3.0 * 90` gives 30.000000.

---

### 182

> **They ask:** persistent high score with xsdat

**Vitruvius:** The file bears the name of the scenario. Put your scenario's name into `cBook`, or it will look for another. It is for one player alone, for online every machine would have to hold the same file.

```xs
int record = 0;

string book() {
    return ("my_scenario");
}

void loadRecord() {
    if (xsOpenFile(book())) {
        record = xsReadInt();
        xsCloseFile();
    }
}

void saveRecord(int score = 0) {
    if (score <= record) {
        return;
    }
    record = score;
    if (xsCreateFile(false)) {
        xsWriteInt(record);
        xsCloseFile();
    }
}

void main() {
    loadRecord();
    xsChatData("The record stands at " + record);
}
```

---

### 183

> **They ask:** What does `xsGetUnitCopyId` take and give back?

**Vitruvius:** `int xsGetUnitCopyId(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int copy = xsGetUnitCopyId(101);
}
```

---

### 184

> **They ask:** xsGetContextPlayer arguments?

**Vitruvius:** `int xsGetContextPlayer()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int now = xsGetContextPlayer();
}
```

---

### 185

> **They ask:** xsEffectAmount arguments?

**Vitruvius:** `void xsEffectAmount(int effectId, int objectOrTechnologyId, int attributeOrOperation, float value, int playerId, int trainLocationIndex)`. It gives nothing back. `playerId` and `trainLocationIndex` may be left out. For example:

```xs
void main() {
    const int cKnight = 38;
    xsEffectAmount(cAddAttribute, cKnight, cHitpoints, 20, 2);
}
```

---

### 186

> **They ask:** Signature of `xsGetMapHeight`, please.

**Vitruvius:** `int xsGetMapHeight()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int height = xsGetMapHeight();
}
```

---

### 187

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> void main() {
>     for (p = 1; <= xsGetNumPlayers()) {
>         double gold = xsPlayerAttribute(p, cAttributeGold);
>         gold = gold + 200.0;
>         xsSetPlayerAttribute(p, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the types. There is no `double`; the kind is called `float`. All the rest is as you wrote it.

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        float gold = xsPlayerAttribute(p, cAttributeGold);
        gold = gold + 200.0;
        xsSetPlayerAttribute(p, cAttributeGold, gold);
    }
}
```

---

### 188

> **They ask:** xsGetTurn arguments?

**Vitruvius:** `int xsGetTurn()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    int tick = xsGetTurn();
}
```

---

### 189

> **They ask:** What does `xsTriggerVariable` take and give back?

**Vitruvius:** `int xsTriggerVariable(int variableId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int score = xsTriggerVariable(0);
}
```

---

### 190

> **They ask:** How do I read the player name shown for a unit?

**Vitruvius:** With `xsGetUnitPlayerName`. It gives it as text.

```xs
void main() {
    string lord = xsGetUnitPlayerName(101);
}
```

---

### 191

> **They ask:** xsGetDamageClassName arguments?

**Vitruvius:** `string xsGetDamageClassName(int damageClassId, bool localized)`. It gives back a `string`. `localized` may be left out. For example:

```xs
void main() {
    string name = xsGetDamageClassName(cDamageClassPierce);
}
```

---

### 192

> **They ask:** Signature of `xsGetUnitAttributeTypesHeld`, please.

**Vitruvius:** `int xsGetUnitAttributeTypesHeld(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int kinds = xsGetUnitAttributeTypesHeld(101);
    if (xsArrayGetSize(kinds) > 0) {
        xsChatData("Resource number " + xsArrayGetInt(kinds, 0));
    }
}
```

---

### 193

> **They ask:** What does `chr` take and give back?

**Vitruvius:** `string chr(int code)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    string letter = chr(65);
}
```

---

### 194

> **They ask:** "int class = 912;" is an error in XS. Why?

**Vitruvius:** Some quite common words belong to the language itself: `class`, `group`, `label`, `rule`, `active`, `inactive`, `priority`, `default`, `static`, `export`. Choose another name, such as `family` or `formation`.

---

### 195

> **They ask:** How can a function remember a number from the last time it was called?

**Vitruvius:** Declare it inside the function as `static int count = 0;`. It gets its value only once and keeps what you give it from call to call.

---

### 196

> **They ask:** Which values does i take in `for (i = 3; < 4)` in XS, and how often does the loop run?

**Vitruvius:** 3: 1 time. The 4 itself is not reached. The step is always 1.

---

### 197

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> rule breadForAll
>     active
>     minInterval 60
> {
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (xsGetPlayerInGame(p) == false) {
>             continue;
>         }
>         float food = (float)(xsPlayerAttribute(p, cAttributeFood));
>         food = food + 50.0;
>         xsSetPlayerAttribute(p, cAttributeFood, food);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the casts. Casts such as `(int)` do not work. An assignment turns one kind into the other by itself. All the rest is as you wrote it.

```xs
rule breadForAll
    active
    minInterval 60
{
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsGetPlayerInGame(p) == false) {
            continue;
        }
        float food = xsPlayerAttribute(p, cAttributeFood);
        food = food + 50.0;
        xsSetPlayerAttribute(p, cAttributeFood, food);
    }
}
```

---

### 198

> **They ask:** How do I remove a timer?

**Vitruvius:** With `xsClearTimer`. Give the number with which you made it.

```xs
void main() {
    xsClearTimer(1);
}
```

---

### 199

> **They ask:** What does `xsClearTimer` take and give back?

**Vitruvius:** `bool xsClearTimer(int timerId, int playerId)`. It gives back a `bool`. `playerId` may be left out. For example:

```xs
void main() {
    xsClearTimer(1);
}
```

---

### 200

> **They ask:** Can I change the tasks of a single unit only?

**Vitruvius:** With `xsModifyUnitTasks`. Yes, with the unit's number on the map. The numbers of the tasks work as in `xsModifyObjectTasks`.

```xs
void main() {
    xsModifyUnitTasks(101, -1);
}
```

---

### 201

> **They ask:** What does `xsChatData("It is " + (100.0 / 3));` show in XS?

**Vitruvius:** 33.333332. The first number, 100.0, is a float, and so is the result.

---

### 202

> **They ask:** How do I skip one value while reading?

**Vitruvius:** With `xsOffsetFilePosition`. Say what kind of value to step over: `cOffsetInteger`, `cOffsetFloat`, `cOffsetString` or `cOffsetVector`. With false it steps back.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        xsOffsetFilePosition(cOffsetInteger);
        int second = xsReadInt();
        xsCloseFile();
    }
}
```

---

### 203

> **They ask:** How does a for loop look in XS? for (int i = 0; i < 5; i++) is refused.

**Vitruvius:** XS has a form of its own: `for (i = 0; < 5)`. No type, no name in the second part, and no third part at all. To count down write `for (i = 5; > 0)`, and it finds the direction by itself.

---

### 204

> **They ask:** Signature of `xsGetFunctionID`, please.

**Vitruvius:** `int xsGetFunctionID(string functionName)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int id = xsGetFunctionID("main");
}
```

---

### 205

> **They ask:** Can I use 'text' instead of "text"?

**Vitruvius:** Look for single quotes. XS takes texts only in double quotes: `"text"`.

---

### 206

> **They ask:** Which value has 7 / 2 in XS?

**Vitruvius:** 3. The first number, 7, is an int, so each step is cut to a whole number. The true value is 3.5; for that, begin with a float: `7.0 / 2` gives 3.500000.

---

### 207

> **They ask:** How do I read a saved float?

**Vitruvius:** With `xsReadFloat`. It reads the next 4 bytes as a float and moves on.

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        float speed = xsReadFloat();
        xsCloseFile();
    }
}
```

---

### 208

> **They ask:** How many bytes does a value take?

**Vitruvius:** With `xsGetDataTypeSize`. It gives the size of a kind of value, so you need not count yourself.

```xs
void main() {
    int size = xsGetDataTypeSize(cOffsetVector);
}
```

---

### 209

> **They ask:** How do I read the civilization name shown for a unit?

**Vitruvius:** With `xsGetUnitCivName`. It gives it as text.

```xs
void main() {
    string people = xsGetUnitCivName(101);
}
```

---

### 210

> **They ask:** Which values does i take in `for (i = 0; < 5)` in XS, and how often does the loop run?

**Vitruvius:** 0, 1, 2, 3, 4: 5 times. The 5 itself is not reached. The step is always 1.

---

### 211

> **They ask:** What does this XS show in the chat?
>
> ```xs
> void main() {
>     int list = xsArrayCreateInt(3, 7);
>     xsChatData("Value " + xsArrayGetInt(list, 3));
> }
> ```

**Vitruvius:** Value -1. The array has the places 0, 1 and 2. Beyond the end XS gives -1 for ints and does not crash.

---

### 212

> **They ask:** What does `xsGetFileSize` take and give back?

**Vitruvius:** `int xsGetFileSize()`. It gives back an `int`. It takes nothing. For example:

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        while (xsGetFilePosition() < xsGetFileSize()) {
            xsChatData("Value: " + xsReadInt());
        }
        xsCloseFile();
    }
}
```

---

### 213

> **They ask:** why does this xs not load
>
> ```xs
> int found = -1;
>
> int near(int player, int family, vector spot, float reach) {
>     int count = 0;
>     xsGetPlayerUnitIds(player, family, found);
>     for (i = 0; < xsArrayGetSize(found)) {
>         vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
>         if (dist(here, spot) <= reach) {
>             count = count + 1;
>         }
>     }
>     return (count);
> }
>
> rule holdTheHill
>     active
>     minInterval 5
> {
>     if (found == -1) {
>         found = xsArrayCreateInt(1, -1);
>     }
>     float middle = 0.5 * xsGetMapWidth();
>     vector hill = xsVectorSet(middle, middle, 0.0);
>     int best = 0;
>     int most = 0;
>     for (p = 1; <= xsGetNumPlayers()) {
>         int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
>         if (men > most) {
>             most = men;
>             best = p;
>         } else if (men == most) {
>             best = 0;
>         }
>     }
>     if (best > 0) {
>         float gold = xsPlayerAttribute(best, cAttributeGold);
>         gold = gold + 10.0;
>         xsSetPlayerAttribute(best, cAttributeGold, gold);
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the parameters. Every parameter needs a value to start with, as in `int list = -1`. All the rest is as you wrote it.

```xs
int found = -1;

int near(int player = 1, int family = 906, vector spot = cInvalidVector, float reach = 8.0) {
    int count = 0;
    xsGetPlayerUnitIds(player, family, found);
    for (i = 0; < xsArrayGetSize(found)) {
        vector here = xsGetUnitPosition(xsArrayGetInt(found, i));
        if (dist(here, spot) <= reach) {
            count = count + 1;
        }
    }
    return (count);
}

rule holdTheHill
    active
    minInterval 5
{
    if (found == -1) {
        found = xsArrayCreateInt(1, -1);
    }
    float middle = 0.5 * xsGetMapWidth();
    vector hill = xsVectorSet(middle, middle, 0.0);
    int best = 0;
    int most = 0;
    for (p = 1; <= xsGetNumPlayers()) {
        int men = near(p, cInfantryClass, hill, 8.0) + near(p, cCavalryClass, hill, 8.0);
        if (men > most) {
            most = men;
            best = p;
        } else if (men == most) {
            best = 0;
        }
    }
    if (best > 0) {
        float gold = xsPlayerAttribute(best, cAttributeGold);
        gold = gold + 10.0;
        xsSetPlayerAttribute(best, cAttributeGold, gold);
    }
}
```

---

### 214

> **They ask:** xsGetUnitTaskCount arguments?

**Vitruvius:** `int xsGetUnitTaskCount(int unitId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int tasks = xsGetUnitTaskCount(101);
}
```

---

### 215

> **They ask:** My function takes a float, I pass 5 and it calculates as if it were whole numbers.

**Vitruvius:** Yes. XS does not turn your 5 into 5.0 on the way in, so the function goes on reckoning in ints. Pass `5.0`, and for an int variable `1.0 * count`. The same is true of `return`.

---

### 216

> **They ask:** Does XS have dictionaries or lists that grow?

**Vitruvius:** Not by itself. The library `aoe2de_xslibs` by Kramb has lists and maps. For small things an array and `xsArrayResizeInt` will do.

---

### 217

> **They ask:** How do I teleport a unit?

**Vitruvius:** With `xsSetUnitPosition`. It sets the unit down at another place at once.

```xs
void main() {
    xsSetUnitPosition(101, vector(60.0, 60.0, 0.0));
}
```

---

### 218

> **They ask:** My editor shows an error for this XS script. Correct it, please.
>
> ```xs
> int shuffled() {
>     int list = xsArrayCreateInt(8, 0);
>     for (int i = 0; i < 8; i++) {
>         xsArraySetInt(list, i, i + 1);
>     }
>     for (int i = 7; i > 0; i--) {
>         int j = xsGetRandomNumberLH(0, i + 1);
>         int kept = xsArrayGetInt(list, i);
>         xsArraySetInt(list, i, xsArrayGetInt(list, j));
>         xsArraySetInt(list, j, kept);
>     }
>     return (list);
> }
>
> void main() {
>     int order = shuffled();
>     for (int i = 0; i < 8; i++) {
>         xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the loops. The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part. All the rest is as you wrote it.

```xs
int shuffled() {
    int list = xsArrayCreateInt(8, 0);
    for (i = 0; < 8) {
        xsArraySetInt(list, i, i + 1);
    }
    for (i = 7; > 0) {
        int j = xsGetRandomNumberLH(0, i + 1);
        int kept = xsArrayGetInt(list, i);
        xsArraySetInt(list, i, xsArrayGetInt(list, j));
        xsArraySetInt(list, j, kept);
    }
    return (list);
}

void main() {
    int order = shuffled();
    for (i = 0; < 8) {
        xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
    }
}
```

---

### 219

> **They ask:** What is cInvalidVector?

**Vitruvius:** The vector (-1, -1, -1). It serves as a start value for a place not yet known, for no tile of the map lies there.

---

### 220

> **They ask:** I want to lower the melee armor of a unit by 2 in XS. Which value?

**Vitruvius:** -1026, with `cAddAttribute` and `cArmor`. Build the number for 2 first and turn the sign of the whole: `(cDamageClassMelee * 256 + 2) * -1`. A minus before the 2 alone would be wrong.

---

### 221

> **They ask:** What will I see when this script runs?
>
> ```xs
> mutable int foo(int a = 0) {
>     return (a + 1);
> }
>
> void main() {
>     xsChatData("Foo gives " + foo(1));
> }
>
> int foo(int a = 0) {
>     return (a + 3);
> }
> ```

**Vitruvius:** Foo gives 4. The function is `mutable`, and its last body wins even for a call that stands above it.

---

### 222

> **They ask:** The player with the most villagers after 15 minutes gets 1000 gold. Write this in XS.

**Vitruvius:** The rule waits for the fifteenth minute, looks for the best, pays and sleeps. If two are equal the lower number wins; say so if you want it otherwise.

```xs
rule harvestFeast
    active
    minInterval 5
{
    if (xsGetGameTime() < 900) {
        return;
    }
    int best = 1;
    int most = -1;
    for (p = 1; <= xsGetNumPlayers()) {
        int count = xsGetObjectCount(p, cVillagerClass);
        if (count > most) {
            most = count;
            best = p;
        }
    }
    float gold = xsPlayerAttribute(best, cAttributeGold);
    gold = gold + 1000.0;
    xsSetPlayerAttribute(best, cAttributeGold, gold);
    xsChatData(xsGetPlayerName(best) + " has the most villagers and is paid in gold.");
    xsDisableSelf();
}
```

---

### 223

> **They ask:** strJoin arguments?

**Vitruvius:** `string strJoin(int arrayId, string delimiter)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    int parts = xsArrayCreateString(3, "ave");
    string line = strJoin(parts, ", ");
}
```

---

### 224

> **They ask:** How do I get the units a player has selected?

**Vitruvius:** With `xsUnsyncGetPlayerSelectedUnitIds`. It gives an array of their numbers on this machine. With others in the game you must share it first through `xsSendNetData`.

```xs
void main() {
    int chosen = xsUnsyncGetPlayerSelectedUnitIds();
}
```

---

### 225

> **They ask:** xsGetDiplomacy arguments?

**Vitruvius:** `int xsGetDiplomacy(int sourcePlayerId, int targetPlayerId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    if (xsGetDiplomacy(1, 2) == cDiplomacyAlly && xsGetDiplomacy(2, 1) == cDiplomacyAlly) {
        xsChatData("They are friends, for now.");
    }
}
```

---

### 226

> **They ask:** What does `sin` take and give back?

**Vitruvius:** `float sin(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float angle = 1.5708;
    float y = 60.0 + 20.0 * sin(angle);
}
```

---

### 227

> **They ask:** why does this xs not load
>
> ```xs
> int shuffled() {
>     int list = xsArrayCreateInt(8, 0);
>     for (i = 0; < 8) {
>         xsArraySetInt(list, i, i + 1);
>     }
>     for (i = 7; > 0) {
>         int j = xsGetRandomNumberLH(0, i + 1);
>         int kept = xsArrayGetInt(list, i);
>         xsArraySetInt(list, i, xsArrayGetInt(list, j));
>         xsArraySetInt(list, j, kept);
>     }
>     return list;
> }
>
> void main() {
>     int order = shuffled();
>     for (i = 0; < 8) {
>         xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the returns. What `return` gives back must stand in round brackets. All the rest is as you wrote it.

```xs
int shuffled() {
    int list = xsArrayCreateInt(8, 0);
    for (i = 0; < 8) {
        xsArraySetInt(list, i, i + 1);
    }
    for (i = 7; > 0) {
        int j = xsGetRandomNumberLH(0, i + 1);
        int kept = xsArrayGetInt(list, i);
        xsArraySetInt(list, i, xsArrayGetInt(list, j));
        xsArraySetInt(list, j, kept);
    }
    return (list);
}

void main() {
    int order = shuffled();
    for (i = 0; < 8) {
        xsChatData("Place " + (i + 1) + " goes to player " + xsArrayGetInt(order, i));
    }
}
```

---

### 228

> **They ask:** What does `xsGetPlayerNumberOfObjects` take and give back?

**Vitruvius:** `int xsGetPlayerNumberOfObjects(int playerId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int last = xsGetPlayerNumberOfObjects(1);
}
```

---

### 229

> **They ask:** What does `xsSetUnitCivName` take and give back?

**Vitruvius:** `bool xsSetUnitCivName(int unitId, string name)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsSetUnitCivName(101, "Helvetii");
}
```

---

### 230

> **They ask:** where do names like cHitpoints come from

**Vitruvius:** No include is needed. The game knows all the constants of `Constants.xs` in every XS script.

---

### 231

> **They ask:** What names may a variable have in XS?

**Vitruvius:** Letters, digits and underscores, but no digit in front, and no word that XS uses itself. Small and capital letters count as different.

---

### 232

> **They ask:** Signature of `xsArrayGetBool`, please.

**Vitruvius:** `bool xsArrayGetBool(int arrayId, int index)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateBool(8, false);
    xsArrayGetBool(list, 2);
}
```

---

### 233

> **They ask:** Signature of `xsGetUnitMoveTarget`, please.

**Vitruvius:** `vector xsGetUnitMoveTarget(int unitId)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    vector goal = xsGetUnitMoveTarget(101);
}
```

---

### 234

> **They ask:** My Script Call does nothing and after it all my XS is dead. The call was test(1, 2);

**Vitruvius:** A Script Call can only call functions without parameters. One with arguments stops all XS in silence, without an error. Write a small function with no parameters that calls yours with the numbers you want.

---

### 235

> **They ask:** Up to what number do I loop if I want to go through all objects?

**Vitruvius:** With `xsGetPlayerNumberOfObjects`. It gives how many objects the data hold for that player.

```xs
void main() {
    int last = xsGetPlayerNumberOfObjects(1);
}
```

---

### 236

> **They ask:** xsGetPlayerColorTag arguments?

**Vitruvius:** `string xsGetPlayerColorTag(int playerId)`. It gives back a `string`. Every argument must be given. For example:

```xs
void main() {
    xsChatData(xsGetPlayerColorTag(1) + xsGetPlayerName(1) + " has taken the hill.");
}
```

---

### 237

> **They ask:** What does `xsTaskUnits` take and give back?

**Vitruvius:** `bool xsTaskUnits(int unitIds, int actionType, vector location, int locationUnitId, bool isShiftQueue, bool isFormationCommand, bool shouldPlayUnloadSound, int patrolPoints)`. It gives back a `bool`. `location` and `locationUnitId` and `isShiftQueue` and `isFormationCommand` and `shouldPlayUnloadSound` and `patrolPoints` may be left out. For example:

```xs
void main() {
    int riders = xsGetPlayerUnitIds(2, cCavalryClass);
    xsTaskUnits(riders, cActionTypeAttackMove, vector(60.0, 60.0, 0.0));
}
```

---

### 238

> **They ask:** How do I calculate the x of a point on a circle?

**Vitruvius:** Middle plus radius times the cosine. The angle is in radians.

```xs
void main() {
    float angle = 1.5708;
    float x = 60.0 + 20.0 * cos(angle);
}
```

---

### 239

> **They ask:** What does `xsGetObjectName` take and give back?

**Vitruvius:** `string xsGetObjectName(int objectId, int playerId, bool internalName)`. It gives back a `string`. `internalName` may be left out. For example:

```xs
void main() {
    xsChatData("You may build a " + xsGetObjectName(12, 1));
}
```

---

### 240

> **They ask:** "could not emit quads" - what does this error mean?

**Vitruvius:** Look for single quotes. XS takes texts only in double quotes: `"text"`.

---

### 241

> **They ask:** What does `xsArraySetFloat` take and give back?

**Vitruvius:** `bool xsArraySetFloat(int arrayId, int index, float value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateFloat(8, 0.0);
    xsArraySetFloat(list, 2, 2.5);
}
```

---

### 242

> **They ask:** Signature of `xsUnsyncIsSandboxMode`, please.

**Vitruvius:** `bool xsUnsyncIsSandboxMode()`. It gives back a `bool`. It takes nothing. For example:

```xs
void main() {
    if (xsUnsyncIsSandboxMode()) {
        xsChatData("The past cannot be changed.");
    }
}
```

---

### 243

> **They ask:** An XS rule that speeds up: first every 60 seconds, then 55, 50 and so on down to 10, each time one sheep for player 1 at 40 40.

**Vitruvius:** The rule sets its own pause anew after each run and stops shortening it at 10.

```xs
const int cSheep = 594;
int pause = 60;

rule flock
    active
    minInterval 60
{
    int sheep = xsCreateUnit(cSheep, 1, vector(40.0, 40.0, 0.0));
    if (sheep == -1) {
        xsChatData("The pasture is full.");
    }
    if (pause > 10) {
        pause = pause - 5;
        xsSetRuleMinIntervalSelf(pause);
    }
}
```

---

### 244

> **They ask:** How do I count by twos in an XS for loop?

**Vitruvius:** A `for` always goes one step at a time. Either multiply inside the loop, `i * 2`, or use a `while` and write `i = i + 2;` yourself.

---

### 245

> **They ask:** Which arguments does xsSetUnitAttributeHeld have in XS, and in what order?

**Vitruvius:** `bool xsSetUnitAttributeHeld(int unitId, float value, int attributeId)`. It gives back a `bool`. `attributeId` may be left out. For example:

```xs
void main() {
    xsSetUnitAttributeHeld(101, 800.0);
}
```

---

### 246

> **They ask:** How do I declare a function ahead of its body in XS?

**Vitruvius:** A function must stand above its first call. If you cannot arrange that, write it first as `mutable` with an empty body, then define it in full later with the same return type and the same parameters. The last body always wins, even for calls above it.

---

### 247

> **They ask:** How do I call a function that is defined further down in the file?

**Vitruvius:** A function must stand above its first call. If you cannot arrange that, write it first as `mutable` with an empty body, then define it in full later with the same return type and the same parameters. The last body always wins, even for calls above it.

---

### 248

> **They ask:** xsArraySetVector arguments?

**Vitruvius:** `bool xsArraySetVector(int arrayId, int index, vector value)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    int list = xsArrayCreateVector(8, cInvalidVector);
    xsArraySetVector(list, 2, vector(10.0, 20.0, 0.0));
}
```

---

### 249

> **They ask:** What is the difference between xsGetTime and xsGetGameTime?

**Vitruvius:** `xsGetTime` runs one second behind: it gives the game time less 1. For the true second take `xsGetGameTime`.

```xs
void main() {
    int late = xsGetTime();
}
```

---

### 250

> **They ask:** What does `xsSetFilePosition` take and give back?

**Vitruvius:** `bool xsSetFilePosition(int byteOffset)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        xsSetFilePosition(8);
        int third = xsReadInt();
        xsCloseFile();
    }
}
```

---

### 251

> **They ask:** How do I read a sent float?

**Vitruvius:** With `xsReadNetFloat`. It reads the next value as a float.

```xs
void receive(int sender = 0) {
    float value = xsReadNetFloat();
}

void main() {
    xsSendNetData("receive");
}
```

---

### 252

> **They ask:** How do I read one entry of an XS array of whole numbers? list[2] is an error.

**Vitruvius:** With `xsArrayGetInt`. XS has no square brackets; this function reads the place, counted from 0. Beyond the end it does not crash but gives a stand-in: `-1`.

```xs
void main() {
    int list = xsArrayCreateInt(8, 0);
    int third = xsArrayGetInt(list, 2);
}
```

---

### 253

> **They ask:** What will I see when this script runs?
>
> ```xs
> void main() {
>     for (i = 0; < 5) {
>         xsChatData("In the loop " + i);
>     }
>     xsChatData("After it " + i);
> }
> ```

**Vitruvius:** In the loop 0 to 4, each in its line, and then After it 5. The counter lives on when the loop is over.

---

### 254

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> mutable bool isOdd(int n) {
>     return false;
> }
>
> bool isEven(int n) {
>     if (n == 0) {
>         return true;
>     }
>     return isOdd(n - 1);
> }
>
> bool isOdd(int n) {
>     if (n == 0) {
>         return false;
>     }
>     return isEven(n - 1);
> }
>
> void main() {
>     if (isEven(10)) {
>         xsChatData("Ten is even.");
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- What `return` gives back must stand in round brackets.
- Every parameter needs a value to start with, as in `int list = -1`.

The whole script, mended:

```xs
mutable bool isOdd(int n = 0) {
    return (false);
}

bool isEven(int n = 0) {
    if (n == 0) {
        return (true);
    }
    return (isOdd(n - 1));
}

bool isOdd(int n = 0) {
    if (n == 0) {
        return (false);
    }
    return (isEven(n - 1));
}

void main() {
    if (isEven(10)) {
        xsChatData("Ten is even.");
    }
}
```

---

### 255

> **They ask:** Signature of `xsGetWorldPlayerId`, please.

**Vitruvius:** `int xsGetWorldPlayerId(int scxPlayerId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int slot = xsGetWorldPlayerId(3);
}
```

---

### 256

> **They ask:** How do I get the name of a civilization instead of its number?

**Vitruvius:** With `xsGetPlayerCivName`. It gives the name of the player's civilization as text.

```xs
void main() {
    xsChatData("Player 1 leads the " + xsGetPlayerCivName(1));
}
```

---

### 257

> **They ask:** Which is faster in XS, while or for?

**Vitruvius:** The `for`. Use it wherever you know the first and the last number, and keep `while` for cases where you do not.

---

### 258

> **They ask:** How do I write a text in capitals?

**Vitruvius:** With `strToUpper`. It gives a copy in capitals. Only plain letters change, not those with accents.

```xs
void main() {
    string loud = strToUpper("victoria");
}
```

---

### 259

> **They ask:** Which arguments does degrees have in XS, and in what order?

**Vitruvius:** `float degrees(float x)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float angle = degrees(3.14159);
}
```

---

### 260

> **They ask:** bitXor arguments?

**Vitruvius:** `int bitXor(int x, int y)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    int changed = bitXor(6, 3);
}
```

---

### 261

> **They ask:** How do I change the cost of a technology?

**Vitruvius:** Use `cModifyTech` with the technology, then a command such as `cAttrSetGoldCost`, the amount and the player. For the time there is `cAttrSetTime`.

---

### 262

> **They ask:** Which arguments does xsStopUnit have in XS, and in what order?

**Vitruvius:** `bool xsStopUnit(int unitId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    xsStopUnit(101);
}
```

---

### 263

> **They ask:** What does `xsSetGoal` take and give back?

**Vitruvius:** `void xsSetGoal(int id, int value)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    xsSetGoal(10, 3);
}
```

---

### 264

> **They ask:** What does `xsChatData("It is " + (3 * 1.5));` show in XS?

**Vitruvius:** 4. The first number, 3, is an int, so each step is cut to a whole number. The true value is 4.5; for that, begin with a float: `3.0 * 1.5` gives 4.500000.

---

### 265

> **They ask:** How do I stop one rule from inside another?

**Vitruvius:** With `xsDisableRule`. It puts the named rule to sleep. The name goes in double quotes, and `xsEnableRule` wakes the rule again.

```xs
void main() {
    xsDisableRule("taxes");
}
```

---

### 266

> **They ask:** What does `xsIsObjectValid` take and give back?

**Vitruvius:** `bool xsIsObjectValid(int objectId, int playerId)`. It gives back a `bool`. Every argument must be given. For example:

```xs
void main() {
    if (xsIsObjectValid(594, 1)) {
        xsChatData("Player 1 knows sheep.");
    }
}
```

---

### 267

> **They ask:** Signature of `xsGetObjectAttribute`, please.

**Vitruvius:** `float xsGetObjectAttribute(int playerId, int objectId, int attribute, int damageClass)`. It gives back a `float`. Every argument must be given. For example:

```xs
void main() {
    float health = xsGetObjectAttribute(1, 38, cHitpoints);
    xsChatData("A knight has " + health);
}
```

---

### 268

> **They ask:** +2 pierce attack for archers, only player 3

**Vitruvius:** Attack carries its damage class in the number: class times 256, plus the value.

```xs
const int cArcher = 4;

int packed(int family = 0, int value = 0) {
    return (family * 256 + value);
}

void main() {
    xsEffectAmount(cAddAttribute, cArcher, cAttack, packed(cDamageClassPierce, 2), 3);
}
```

---

### 269

> **They ask:** How long is a string in XS?

**Vitruvius:** With `strLen`. It counts the characters.

```xs
void main() {
    int length = strLen("Vitruvius");
}
```

---

### 270

> **They ask:** could not parse the code for main... what is wrong here?
>
> ```xs
> const int cWolf = 126;
>
> void main() {
>     float middle = 0.5 * xsGetMapWidth();
>     int missing = 0;
>     for (i = 0; < 12) {
>         float angle = radians(30.0 * i);
>         float x = middle + 10.0 * cos(angle);
>         float y = middle + 10.0 * sin(angle);
>         int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
>         if (wolf == -1) {
>             missing = missing + 1;
>         }
>     }
>     xsChatData('Wolves without a place: ' + missing);
> }
> ```

**Vitruvius:** This is a habit of other languages: the quotes. Texts stand in double quotes only. All the rest is as you wrote it.

```xs
const int cWolf = 126;

void main() {
    float middle = 0.5 * xsGetMapWidth();
    int missing = 0;
    for (i = 0; < 12) {
        float angle = radians(30.0 * i);
        float x = middle + 10.0 * cos(angle);
        float y = middle + 10.0 * sin(angle);
        int wolf = xsCreateUnit(cWolf, 0, xsVectorSet(x, y, 0.0));
        if (wolf == -1) {
            missing = missing + 1;
        }
    }
    xsChatData("Wolves without a place: " + missing);
}
```

---

### 271

> **They ask:** Who calls main() in XS?

**Vitruvius:** The game does, once, when the scenario or map begins. You need no trigger for it.

---

### 272

> **They ask:** This is half C and half XS. Make it all XS, and tell me what you changed.
>
> ```xs
> #define cSheep 594
> int pause = 60;
>
> rule flock
>     active
>     minInterval 60
> {
>     int sheep = xsCreateUnit(cSheep, 1, vector(40.0, 40.0, 0.0));
>     if (sheep == -1) {
>         xsChatData("The pasture is full.");
>     }
>     if (pause > 10) {
>         pause -= 5;
>         xsSetRuleMinIntervalSelf(pause);
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cSheep = 594;
int pause = 60;

rule flock
    active
    minInterval 60
{
    int sheep = xsCreateUnit(cSheep, 1, vector(40.0, 40.0, 0.0));
    if (sheep == -1) {
        xsChatData("The pasture is full.");
    }
    if (pause > 10) {
        pause = pause - 5;
        xsSetRuleMinIntervalSelf(pause);
    }
}
```

---

### 273

> **They ask:** Which number do I give xsEffectAmount to set bonus attack against infantry to 10?

**Vitruvius:** 266: the class times 256 plus the value, 1 × 256 + 10. In the script it reads better as `cDamageClassInfantry * 256 + 10`, with the attribute `cAttack`.

---

### 274

> **They ask:** Which arguments does xsGetPlayerCivilization have in XS, and in what order?

**Vitruvius:** `int xsGetPlayerCivilization(int playerId)`. It gives back an `int`. Every argument must be given. For example:

```xs
void main() {
    if (xsGetPlayerCivilization(1) == cFranks) {
        xsChatData("Vive la France!");
    }
}
```

---

### 275

> **They ask:** Which arguments does xsReadVector have in XS, and in what order?

**Vitruvius:** `vector xsReadVector()`. It gives back a `vector`. It takes nothing. For example:

```xs
void main() {
    if (xsOpenFile("my_scenario")) {
        vector spot = xsReadVector();
        xsCloseFile();
    }
}
```

---

### 276

> **They ask:** cSetTechCost does nothing any more. What replaced it?

**Vitruvius:** Use `cModifyTech` with the technology, then a command such as `cAttrSetGoldCost`, the amount and the player. For the time there is `cAttrSetTime`.

---

### 277

> **They ask:** Can I send a text over the network in XS?

**Vitruvius:** With `xsWriteNetString`. Yes, but keep it short: one sending holds 256 bytes in all.

```xs
void main() {
    xsResetNetData();
    int at = xsWriteNetString("Ad arma!");
}
```

---

### 278

> **They ask:** Which arguments does xsSetPlayerAttribute have in XS, and in what order?

**Vitruvius:** `void xsSetPlayerAttribute(int playerId, int resourceId, float value)`. It gives nothing back. Every argument must be given. For example:

```xs
void main() {
    float wood = xsPlayerAttribute(1, cAttributeWood);
    xsSetPlayerAttribute(1, cAttributeWood, wood + 500);
}
```

---

### 279

> **They ask:** xsGetUnitPosition arguments?

**Vitruvius:** `vector xsGetUnitPosition(int unitId)`. It gives back a `vector`. Every argument must be given. For example:

```xs
void main() {
    vector spot = xsGetUnitPosition(101);
    xsChatData("x " + xsVectorGetX(spot) + ", y " + xsVectorGetY(spot));
}
```

---

### 280

> **They ask:** How do I write e to the power of x?

**Vitruvius:** With `exp`. It raises e to the number that you give.

```xs
void main() {
    float growth = exp(0.5);
}
```

---

### 281

> **They ask:** welcome message with names, colours and civs

**Vitruvius:** The tag before the name gives the colour of the player.

```xs
void main() {
    for (p = 1; <= xsGetNumPlayers()) {
        string line = xsGetPlayerColorTag(p) + xsGetPlayerName(p);
        line = line + " leads the " + xsGetPlayerCivName(p);
        xsChatData(line);
    }
}
```

---

### 282

> **They ask:** How do I turn a number into a string in XS?

**Vitruvius:** Join it to an empty text: `string s = "" + 5;`.

---

### 283

> **They ask:** Which value has 5 + 0.9 in XS?

**Vitruvius:** 5. The first number, 5, is an int, so each step is cut to a whole number. The true value is 5.9; for that, begin with a float: `5.0 + 0.9` gives 5.900000.

---

### 284

> **They ask:** Which arguments does xsDisplayInstructions have in XS, and in what order?

**Vitruvius:** `bool xsDisplayInstructions(string msg, int time, int sourcePlayer, int iconObjectId, int panelPosition, bool useTagColorForIcon, bool playNotificationSound, string soundFilename, int playerId)`. It gives back a `bool`. `iconObjectId` and `panelPosition` and `useTagColorForIcon` and `playNotificationSound` and `soundFilename` and `playerId` may be left out. For example:

```xs
void main() {
    xsDisplayInstructions("Hold the bridge until nightfall!", 15, 1);
}
```

---

### 285

> **They ask:** Can I compare two strings with == in XS?

**Vitruvius:** Yes. `==` and `!=` compare texts, and `<` tells whether the first comes earlier in the alphabet. No `strcmp` is needed.

---

### 286

> **They ask:** Why is if (!alive) an error?

**Vitruvius:** XS has no `!` for "not". Write `if (alive == false)`. The sign `!=` does exist.

---

### 287

> **They ask:** The game refuses this XS and I do not see why. Please mend it.
>
> ```xs
> bool isPrime(int number = 0) {
>     if (number < 2) {
>         return (false);
>     }
>     int d = 2;
>     while (d * d <= number) {
>         if (number % d == 0) {
>             return (false);
>         }
>         d += 1;
>     }
>     return (true);
> }
>
> void main() {
>     for (i = 2; <= 50) {
>         if (isPrime(i)) {
>             xsChatData("Prime: " + i);
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the short sums. There is no `+=` or `-=`. The sum is written out: `gold = gold + 50;`. All the rest is as you wrote it.

```xs
bool isPrime(int number = 0) {
    if (number < 2) {
        return (false);
    }
    int d = 2;
    while (d * d <= number) {
        if (number % d == 0) {
            return (false);
        }
        d = d + 1;
    }
    return (true);
}

void main() {
    for (i = 2; <= 50) {
        if (isPrime(i)) {
            xsChatData("Prime: " + i);
        }
    }
}
```

---

### 288

> **They ask:** Please find the mistake in my XS.
>
> ```xs
> rule goldenFleece
>     active
>     minInterval 5
> {
>     for (p = 1; <= xsGetNumPlayers()) {
>         if (xsPlayerAttribute(p, cAttributeGold) >= 2000.0) {
>             printf(xsGetPlayerName(p) + " is as rich as Crassus.");
>             xsDisableSelf();
>             break;
>         }
>     }
> }
> ```

**Vitruvius:** This is a habit of other languages: the output. The chat is reached with `xsChatData`. All the rest is as you wrote it.

```xs
rule goldenFleece
    active
    minInterval 5
{
    for (p = 1; <= xsGetNumPlayers()) {
        if (xsPlayerAttribute(p, cAttributeGold) >= 2000.0) {
            xsChatData(xsGetPlayerName(p) + " is as rich as Crassus.");
            xsDisableSelf();
            break;
        }
    }
}
```

---

### 289

> **They ask:** I wrote this as I would in C. Turn it into real XS, please.
>
> ```xs
> #define cKnight 38
>
> rule fortuna
>     active
>     minInterval 120
> {
>     for (int p = 1; p <= xsGetNumPlayers(); p++) {
>         int roll = xsGetRandomNumberLH(1, 7);
>         if (roll == 6) {
>             int knight = xsCreateUnit(cKnight, p, vector(60.0 + p, 60.0, 0.0));
>             if (knight == -1) {
>                 xsChatData("Fortune smiles on " + xsGetPlayerName(p) + ", but there is no room.");
>             } else {
>                 xsChatData("Fortune smiles on " + xsGetPlayerName(p));
>             }
>         }
>     }
> }
> ```

**Vitruvius:** XS looks like C, but it parts from it in these things:

- The `for` of XS has a form of its own: `for (i = 0; < 5)`, without a type, without the name in the second part and without a third part.
- `vector(...)` takes only plain numbers. With variables and sums it is `xsVectorSet(...)`.
- XS has no `#define`. A constant is written `const int cKnight = 38;`.

The whole script, mended:

```xs
const int cKnight = 38;

rule fortuna
    active
    minInterval 120
{
    for (p = 1; <= xsGetNumPlayers()) {
        int roll = xsGetRandomNumberLH(1, 7);
        if (roll == 6) {
            int knight = xsCreateUnit(cKnight, p, xsVectorSet(60.0 + p, 60.0, 0.0));
            if (knight == -1) {
                xsChatData("Fortune smiles on " + xsGetPlayerName(p) + ", but there is no room.");
            } else {
                xsChatData("Fortune smiles on " + xsGetPlayerName(p));
            }
        }
    }
}
```

---

[Next page](xs_guide_v1_03.md)
