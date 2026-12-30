// The flame of Vesta: the fire, the robbers and the dawn.
// build.py puts this text inside the scenario, so players install one file only.
// The numbers below must match VARIABLES in build.py (check_project.py compares them).

const int VAR_KEEPER = 1;         // 1 when a woman of yours stands at the hearth
const int VAR_ROBBERS = 4;        // how many bands to send now, 1 or 2; set back to 0 by the trigger that answers it
const int VAR_ENDING = 5;         // 1 dawn, 2 the fire is out
const int VAR_FIRE = 6;           // how many torches to show, 1 to 5; set only when that changes

const int FULL = 100;
const int NIGHT = 720;            // seconds
const int BURNS_EVERY = 3;        // the fire loses 1 in this many seconds
const int FEED = 2;               // what a keeper adds each second
const float WOOD = 3.0;           // what that costs
const int TORCH = 20;             // each torch stands for this much fire
const int SLACK = 5;              // a torch goes out only this far below its mark, or it would flicker
const int FIRST_ROBBERS = 210;
const int ROBBERS_EVERY = 90;
const int DOUBLE_FROM = 480;      // after this, two bands at a time

int now = 0;
int flame = 60;                   // 0 to 100
int torches = 3;                  // what the player sees now
bool over = false;

void burn() {
    if (now % BURNS_EVERY == 0) {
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

// One torch for every 20 of fire that has begun: 1 to 20 is one, 81 to 100 is five.
void show() {
    int wanted = (flame + TORCH - 1) / TORCH;
    if (wanted > torches || flame <= (torches - 1) * TORCH - SLACK) {
        if (wanted > 0) {
            torches = wanted;
            xsSetTriggerVariable(VAR_FIRE, torches);
        }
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
        burn();
        robbers();
        show();
        if (flame <= 0) {
            flame = 0;
            over = true;
            xsSetTriggerVariable(VAR_ENDING, 2);
        } else if (now >= NIGHT) {
            over = true;
            xsSetTriggerVariable(VAR_ENDING, 1);
        }
    }
}
