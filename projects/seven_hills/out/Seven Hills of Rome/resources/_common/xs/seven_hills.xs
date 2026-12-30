// The Seven Hills of Rome: who holds which hill, and what it pays.
// The map script loads this file with #includeXS. build.py fills in the hill positions.

const int HILLS = 7;
const float HOLD_DISTANCE = 7.0;      // tiles from the top of the hill
const float GOLD_PER_MINUTE = 20.0;   // for each hill
const int MASTER_OF_ROME = 4;         // with this many hills...
const float MASTER_BONUS = 1.5;       // ...each one pays this much more

bool ready = false;
int nextPlayer = 1;                   // one player is examined each second, to keep the game smooth
int lastPayday = 0;
int hillX = -1;                       // arrays, made once in setUp()
int hillY = -1;
int hillName = -1;
int hillOwner = -1;                   // 0 while nobody has claimed it
int soleVisitor = -1;                 // 0 nobody, 1 to 8 one player alone, -1 contested
int soldierClass = -1;
int unitList = -1;                    // used again and again: a new list each time would eat memory

void addHill(int number = 0, string name = "", int percentX = 0, int percentY = 0) {
    float width = xsGetMapWidth();
    float x = width * percentX / 100.0;
    float y = width * percentY / 100.0;
    xsArraySetString(hillName, number, name);
    xsArraySetFloat(hillX, number, x);
    xsArraySetFloat(hillY, number, y);
}

void setUp() {
    hillX = xsArrayCreateFloat(HILLS, 0.0, "sevenHillsX");
    hillY = xsArrayCreateFloat(HILLS, 0.0, "sevenHillsY");
    hillName = xsArrayCreateString(HILLS, "", "sevenHillsName");
    hillOwner = xsArrayCreateInt(HILLS, 0, "sevenHillsOwner");
    soleVisitor = xsArrayCreateInt(HILLS, 0, "sevenHillsVisitor");
    unitList = xsArrayCreateInt(1, -1, "sevenHillsUnits");
    soldierClass = xsArrayCreateInt(8, -1, "sevenHillsClasses");
    xsArraySetInt(soldierClass, 0, cInfantryClass);
    xsArraySetInt(soldierClass, 1, cArcherClass);
    xsArraySetInt(soldierClass, 2, cCavalryClass);
    xsArraySetInt(soldierClass, 3, cScoutCavalryClass);
    xsArraySetInt(soldierClass, 4, cCavalryArcherClass);
    xsArraySetInt(soldierClass, 5, cElephantArcherClass);
    xsArraySetInt(soldierClass, 6, cConquistadorClass);
    xsArraySetInt(soldierClass, 7, cHandCannoneerClass);
    addHill(0, "The Palatine", 50, 50);
    addHill(1, "The Quirinal", 64, 36);
    addHill(2, "The Viminal", 69, 55);
    addHill(3, "The Esquiline", 55, 69);
    addHill(4, "The Caelian", 36, 64);
    addHill(5, "The Aventine", 31, 45);
    addHill(6, "The Capitoline", 45, 31);
    lastPayday = xsGetGameTime();
    ready = true;
    xsChatData("Seven hills, one city. Hold %d of them to be master of Rome.", MASTER_OF_ROME);
}

// Notes that this player has a soldier on this hill.
void visit(int hill = 0, int player = 0) {
    int before = xsArrayGetInt(soleVisitor, hill);
    if (before == 0) {
        xsArraySetInt(soleVisitor, hill, player);
    } else if (before != player) {
        xsArraySetInt(soleVisitor, hill, -1);
    }
}

void lookFor(int player = 0) {
    int kind = 0;
    while (kind < 8) {
        unitList = xsGetPlayerUnitIds(player, xsArrayGetInt(soldierClass, kind), unitList);
        int size = xsArrayGetSize(unitList);
        int i = 0;
        while (i < size) {
            int unit = xsArrayGetInt(unitList, i);
            // The list may still hold numbers from an earlier search, so each one is checked.
            if (xsDoesUnitExist(unit)) {
                if (xsGetUnitOwner(unit) == player) {
                    vector place = xsGetUnitPosition(unit);
                    int hill = 0;
                    while (hill < HILLS) {
                        float dx = xsVectorGetX(place) - xsArrayGetFloat(hillX, hill);
                        float dy = xsVectorGetY(place) - xsArrayGetFloat(hillY, hill);
                        if (dx * dx + dy * dy <= HOLD_DISTANCE * HOLD_DISTANCE) {
                            visit(hill, player);
                        }
                        hill = hill + 1;
                    }
                }
            }
            i = i + 1;
        }
        kind = kind + 1;
    }
}

// A hill passes to whoever stands on it alone, and stays theirs until another takes it.
void judgeHills() {
    int hill = 0;
    while (hill < HILLS) {
        int owner = xsArrayGetInt(hillOwner, hill);
        int visitor = xsArrayGetInt(soleVisitor, hill);
        if (owner > 0) {
            if (xsGetPlayerInGame(owner) == false) {
                owner = 0;
                xsArraySetInt(hillOwner, hill, 0);
            }
        }
        if (visitor > 0 && visitor != owner) {
            xsArraySetInt(hillOwner, hill, visitor);
            xsChatData(xsArrayGetString(hillName, hill) + " now obeys player %d.", visitor);
        }
        xsArraySetInt(soleVisitor, hill, 0);
        hill = hill + 1;
    }
}

int hillsOf(int player = 0) {
    int count = 0;
    int hill = 0;
    while (hill < HILLS) {
        if (xsArrayGetInt(hillOwner, hill) == player) {
            count = count + 1;
        }
        hill = hill + 1;
    }
    return (count);
}

void payHolders() {
    int now = xsGetGameTime();
    float perHill = GOLD_PER_MINUTE * (now - lastPayday) / 60.0;
    lastPayday = now;
    int player = 1;
    while (player <= 8) {
        int count = hillsOf(player);
        if (count > 0) {
            float gold = perHill * count;
            if (count >= MASTER_OF_ROME) {
                gold = gold * MASTER_BONUS;
            }
            xsSetPlayerAttribute(player, cAttributeGold, xsPlayerAttribute(player, cAttributeGold) + gold);
        }
        player = player + 1;
    }
}

rule sevenHillsWatch
    active
    minInterval 1
    maxInterval 1
{
    if (ready == false) {
        setUp();
    }
    // Pass over empty seats, and examine the next player who is still in the game.
    while (nextPlayer <= 8 && xsGetPlayerInGame(nextPlayer) == false) {
        nextPlayer = nextPlayer + 1;
    }
    if (nextPlayer <= 8) {
        lookFor(nextPlayer);
        nextPlayer = nextPlayer + 1;
    } else {
        judgeHills();
        payHolders();
        nextPlayer = 1;
    }
}
