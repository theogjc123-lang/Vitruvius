// The Rubicon: where the river is, and who stands on the wrong side of it.
// Two scripts include this file: rubicon.xs for the map and senate.xs for the computer opponent.
// Each of them gets its own copy of the variables below. They share the sums, not the memory.
//
// The river runs from the west corner to the east corner, so in the middle of the water x equals y.
// North of it x is larger, south of it y is larger, on every size of map.

const int BANK = @BANK@;              // so many tiles from the middle of the water, and you are ashore
const int LEGION = @LEGION@;            // so many soldiers on the other bank are a crossing; fewer are scouts
const int KINDS = 8;

bool riverReady = false;
int homeBank = -1;               // lists, made once in setUpRiver()
int soldierKind = -1;
int found = -1;                  // used again and again: a new list each time would eat memory

// 1 is the north bank, 2 the south bank, 0 the river itself.
int bankOf(int unit = -1) {
    vector place = xsGetUnitPosition(unit);
    float across = xsVectorGetX(place) - xsVectorGetY(place);
    // The true distance is across divided by the square root of 2. Squares spare us the root.
    if (across * across <= 2.0 * BANK * BANK) {
        return (0);
    }
    if (across > 0.0) {
        return (1);
    }
    return (2);
}

// A search may leave old numbers at the end of the list, so the list is wiped first.
void findUnits(int player = 0, int kind = 0) {
    int size = xsArrayGetSize(found);
    int i = 0;
    while (i < size) {
        xsArraySetInt(found, i, -1);
        i = i + 1;
    }
    found = xsGetPlayerUnitIds(player, kind, found);
}

// Home is where the first Town Center stands.
void setUpRiver() {
    found = xsArrayCreateInt(1, -1, "riverFound");
    homeBank = xsArrayCreateInt(9, 0, "riverHome");
    soldierKind = xsArrayCreateInt(KINDS, -1, "riverKinds");
    xsArraySetInt(soldierKind, 0, cInfantryClass);
    xsArraySetInt(soldierKind, 1, cArcherClass);
    xsArraySetInt(soldierKind, 2, cCavalryClass);
    xsArraySetInt(soldierKind, 3, cScoutCavalryClass);
    xsArraySetInt(soldierKind, 4, cCavalryArcherClass);
    xsArraySetInt(soldierKind, 5, cElephantArcherClass);
    xsArraySetInt(soldierKind, 6, cConquistadorClass);
    xsArraySetInt(soldierKind, 7, cHandCannoneerClass);
    int player = 1;
    while (player <= 8) {
        if (xsGetPlayerInGame(player)) {
            findUnits(player, 109);
            int center = xsArrayGetInt(found, 0);
            if (center >= 0) {
                xsArraySetInt(homeBank, player, bankOf(center));
            }
        }
        player = player + 1;
    }
    riverReady = true;
}

bool hasCrossed(int player = 0) {
    int home = xsArrayGetInt(homeBank, player);
    if (home == 0) {
        return (false);
    }
    int count = 0;
    int kind = 0;
    while (kind < KINDS) {
        findUnits(player, xsArrayGetInt(soldierKind, kind));
        int size = xsArrayGetSize(found);
        int i = 0;
        while (i < size) {
            int unit = xsArrayGetInt(found, i);
            if (unit >= 0) {
                int bank = bankOf(unit);
                if (bank != 0 && bank != home) {
                    count = count + 1;
                }
            }
            i = i + 1;
        }
        kind = kind + 1;
    }
    return (count >= LEGION);
}
