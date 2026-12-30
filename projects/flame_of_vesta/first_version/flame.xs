// The flame of Vesta: the fire, the rain, the robbers and the dawn.
// build.py puts this text inside the scenario, so players install one file only.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

const int VAR_FLAME = 0;          // 0 to 100
const int VAR_KEEPER = 1;         // 1 when a woman of yours stands at the hearth
const int VAR_SECONDS = 2;        // until dawn
const int VAR_RAIN = 3;           // 1 it begins, 2 it ends; set back to 0 by the trigger that answers it
const int VAR_ROBBERS = 4;        // how many bands to send now, 1 or 2; set back to 0 likewise
const int VAR_ENDING = 5;         // 1 dawn, 2 the fire is out

const int FULL = 100;
const int NIGHT = 720;            // seconds
const int BURNS_EVERY = 3;        // the fire loses 1 in this many seconds; in the rain, 1 every second
const int FEED = 2;               // what a keeper adds each second
const float WOOD = 3.0;           // what that costs
const int FIRST_RAIN = 150;
const int RAIN_EVERY = 180;
const int RAIN_LASTS = 40;
const int FIRST_ROBBERS = 210;
const int ROBBERS_EVERY = 90;
const int DOUBLE_FROM = 480;      // after this, two bands at a time

int now = 0;
int flame = 60;
bool over = false;

bool raining() {
    if (now < FIRST_RAIN) {
        return (false);
    }
    return ((now - FIRST_RAIN) % RAIN_EVERY < RAIN_LASTS);
}

void weather() {
    if (now >= FIRST_RAIN) {
        int since = (now - FIRST_RAIN) % RAIN_EVERY;
        if (since == 0) {
            xsSetTriggerVariable(VAR_RAIN, 1);
        }
        if (since == RAIN_LASTS) {
            xsSetTriggerVariable(VAR_RAIN, 2);
        }
    }
}

void burn() {
    if (raining() || now % BURNS_EVERY == 0) {
        flame = flame - 1;
    }
    float wood = xsPlayerAttribute(1, cAttributeWood);
    if (xsTriggerVariable(VAR_KEEPER) == 1 && wood >= WOOD && flame < FULL) {
        flame = flame + FEED;
        xsSetPlayerAttribute(1, cAttributeWood, wood - WOOD);
    }
    if (flame > FULL) {
        flame = FULL;
    }
}

void robbers() {
    if (now >= FIRST_ROBBERS && now < NIGHT - 30 && (now - FIRST_ROBBERS) % ROBBERS_EVERY == 0) {
        if (now >= DOUBLE_FROM) {
            xsSetTriggerVariable(VAR_ROBBERS, 2);
        } else {
            xsSetTriggerVariable(VAR_ROBBERS, 1);
        }
    }
}

// Called once every game second by the "Tick" trigger.
void flameTick() {
    if (over == false) {
        now = now + 1;
        weather();
        burn();
        robbers();
        if (flame <= 0) {
            flame = 0;
            over = true;
            xsSetTriggerVariable(VAR_ENDING, 2);
        } else if (now >= NIGHT) {
            over = true;
            xsSetTriggerVariable(VAR_ENDING, 1);
        }
    }
    xsSetTriggerVariable(VAR_FLAME, flame);
    xsSetTriggerVariable(VAR_SECONDS, NIGHT - now);
}
