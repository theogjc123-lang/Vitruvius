// Camp on the Rhine: the clock, the raids and the supply boat.
// build.py puts this text inside the scenario, so players install one file only.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

const int VAR_NIGHT = 0;          // which night it is, 1 to 5; 0 before the first
const int VAR_SECONDS = 1;        // until the next sunset or sunrise
const int VAR_SUNSET = 2;         // set to 1 here, set back to 0 by the trigger that answers it
const int VAR_SUNRISE = 3;
const int VAR_RAID = 4;           // 1 from the north, 2 from the east, 3 from the south; 0 when answered
const int VAR_WON = 5;

const int NIGHTS = 5;
const int FIRST_DAY = 180;        // seconds to dig in
const int DAY = 150;
const int DARKNESS = 150;
const int FIRST_BAND = 10;        // after sunset
const int BAND_GAP = 20;          // between one band and the next
const int TWO_SIDES_FROM = 4;     // from this night on, the bands come from changing sides

const float BOAT_FOOD = 200.0;    // what the supply boat lands at every sunrise
const float BOAT_WOOD = 100.0;
const float BOAT_GOLD = 100.0;

bool isNight = false;
int secondsLeft = FIRST_DAY;
int night = 0;
int side = 0;
int bandsLeft = 0;
int secondsToBand = 0;

void give(int resource = -1, float amount = 0.0) {
    xsSetPlayerAttribute(1, resource, xsPlayerAttribute(1, resource) + amount);
}

void sunset() {
    isNight = true;
    secondsLeft = DARKNESS;
    night = night + 1;
    bandsLeft = night + 1;                    // two bands on the first night, six on the last
    secondsToBand = FIRST_BAND;
    side = xsGetRandomNumberLH(1, 4);         // 1, 2 or 3: the upper limit is never drawn
    xsSetTriggerVariable(VAR_NIGHT, night);
    xsSetTriggerVariable(VAR_SUNSET, 1);
}

void sunrise() {
    isNight = false;
    secondsLeft = DAY;
    xsSetTriggerVariable(VAR_SUNRISE, 1);
    if (night >= NIGHTS) {
        xsSetTriggerVariable(VAR_WON, 1);
    } else {
        give(cAttributeFood, BOAT_FOOD);
        give(cAttributeWood, BOAT_WOOD);
        give(cAttributeGold, BOAT_GOLD);
    }
}

void sendBands() {
    if (bandsLeft > 0) {
        secondsToBand = secondsToBand - 1;
        if (secondsToBand <= 0) {
            xsSetTriggerVariable(VAR_RAID, side);
            bandsLeft = bandsLeft - 1;
            secondsToBand = BAND_GAP;
            if (night >= TWO_SIDES_FROM) {
                side = side + 1;
                if (side > 3) {
                    side = 1;
                }
            }
        }
    }
}

// Called once every game second by the "Tick" trigger.
void campTick() {
    secondsLeft = secondsLeft - 1;
    if (isNight) {
        sendBands();
        if (secondsLeft <= 0) {
            sunrise();
        }
    } else {
        if (secondsLeft <= 0) {
            sunset();
        }
    }
    xsSetTriggerVariable(VAR_SECONDS, secondsLeft);
}
