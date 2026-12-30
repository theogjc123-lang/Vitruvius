// Gift of the Nile: the flood, and what it is worth.
// The map script loads this file with #includeXS. build.py fills in the width of the green land.
//
// The river runs from corner to corner, so on the middle of the water x + y equals the map's width.
// That makes the distance of any farm from the river a simple sum.

const int BLACK_LAND = @BLACK_LAND@;        // farms this near the middle of the river are paid, in tiles
const int FARM = 50;
const int FIRST_FLOOD = 480;          // game seconds
const int YEAR = 300;                 // from one flood to the next
const int WARNING = 60;               // the Nilometer is read this long before

int nextFlood = FIRST_FLOOD;
int cubits = 0;                       // 0 until the Nilometer has been read
int farmList = -1;                    // used again and again: a new list each time would eat memory

// Pliny the Elder, Natural History 5.58: at twelve cubits Egypt feels hunger, at thirteen
// she still goes without, fourteen brings good cheer, fifteen security, and sixteen delight.
int foodPerFarm(int height = 0) {
    if (height <= 12) {
        return (0);
    }
    if (height == 13) {
        return (8);
    }
    if (height == 14) {
        return (20);
    }
    if (height == 15) {
        return (30);
    }
    return (45);
}

void readNilometer() {
    cubits = xsGetRandomNumberLH(12, 17);     // 12 to 16: the upper limit is never drawn
    if (cubits <= 12) {
        xsChatData("The Nilometer shows %d cubits: hunger. This flood will give nothing.", cubits);
    } else if (cubits == 13) {
        xsChatData("The Nilometer shows %d cubits: a lean year.", cubits);
    } else if (cubits == 14) {
        xsChatData("The Nilometer shows %d cubits: good cheer. Sow by the river!", cubits);
    } else if (cubits == 15) {
        xsChatData("The Nilometer shows %d cubits: security. Sow by the river!", cubits);
    } else {
        xsChatData("The Nilometer shows %d cubits: delight! Sow by the river!", cubits);
    }
}

// A search may leave old numbers at the end of the list, and then a farm would be paid twice.
void wipeFarmList() {
    int size = xsArrayGetSize(farmList);
    int i = 0;
    while (i < size) {
        xsArraySetInt(farmList, i, -1);
        i = i + 1;
    }
}

int farmsByTheRiver(int player = 0) {
    int count = 0;
    wipeFarmList();
    farmList = xsGetPlayerUnitIds(player, FARM, farmList);
    int size = xsArrayGetSize(farmList);
    int i = 0;
    while (i < size) {
        int farm = xsArrayGetInt(farmList, i);
        if (farm >= 0) {
            vector place = xsGetUnitPosition(farm);
            float across = xsVectorGetX(place) + xsVectorGetY(place) - xsGetMapWidth();
            // The true distance is across divided by the square root of 2. Squares spare us the root.
            if (across * across <= 2.0 * BLACK_LAND * BLACK_LAND) {
                count = count + 1;
            }
        }
        i = i + 1;
    }
    return (count);
}

void flood() {
    int each = foodPerFarm(cubits);
    int player = 1;
    while (player <= 8 && each > 0) {
        if (xsGetPlayerInGame(player)) {
            float food = farmsByTheRiver(player) * each;
            xsSetPlayerAttribute(player, cAttributeFood, xsPlayerAttribute(player, cAttributeFood) + food);
        }
        player = player + 1;
    }
    if (each > 0) {
        xsChatData("The river rises! Every farm on the black land gives %d food.", each);
    }
    cubits = 0;
}

rule nileYear
    active
    minInterval 1
    maxInterval 1
{
    if (farmList < 0) {
        farmList = xsArrayCreateInt(1, -1, "nileFarms");
        xsChatData("Egypt is the gift of the river. Farms within %d tiles of it are paid at every flood.", BLACK_LAND);
    }
    int now = xsGetGameTime();
    if (cubits == 0 && now >= nextFlood - WARNING) {
        readNilometer();
    }
    if (now >= nextFlood) {
        flood();
        nextFlood = nextFlood + YEAR;
    }
}
