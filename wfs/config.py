# Grid
COLS, ROWS, CELL = 55, 36, 16
SIDEBAR_W = 380
SCREEN_W  = COLS * CELL + SIDEBAR_W
SCREEN_H  = ROWS * CELL
FPS       = 30

# Cell states
EMPTY,TREE,FIRE,EMBER,ASH,WATER,ROCK = 0,1,2,3,4,5,6

# Zones
ZONE_NONE,ZONE_SAFE,ZONE_WARN,ZONE_DANGER = 0,1,2,3

# Elevation
ELEV_FLAT,ELEV_HILL,ELEV_PEAK = 0,1,2

# Cell colors (grid stays dark)
COL = {
    0:(15,20,12), 1:(34,100,34), 2:(255,45,0),
    3:(255,130,0), 4:(45,40,35), 5:(25,95,175), 6:(95,78,58),
}
ZONE_OVERLAY = {
    1:(40,210,80,38), 2:(255,200,0,38), 3:(220,0,0,48),
}

# Grid background
UI_BG = (18,22,18)

# ── Sidebar: dark professional (matches screenshot) ────────────────────────────
SB_BG      = (28,  32,  36)    # dark blue-grey background
SB_TITLE   = (32,  38,  44)    # slightly lighter for title area
SB_BORDER  = (55,  65,  75)    # subtle border

# Section header backgrounds
SB_S_STATUS = (35, 42, 50)
SB_S_SIM    = (30, 40, 55)
SB_S_FIRE   = (50, 32, 28)
SB_S_ZONE   = (28, 45, 32)
SB_S_FF     = (40, 30, 55)
SB_S_CTRL   = (35, 38, 35)

# Section header text colors
SB_C_STATUS = (160, 190, 220)
SB_C_SIM    = (100, 160, 230)
SB_C_FIRE   = (220, 100,  80)
SB_C_ZONE   = ( 80, 200, 100)
SB_C_FF     = (160, 100, 230)
SB_C_CTRL   = (180, 190, 160)

# Text
SB_TEXT   = (210, 215, 220)
SB_MUTED  = (120, 130, 140)
SB_WHITE  = (240, 245, 250)

# Value accent colors
SB_GREEN  = ( 80, 220, 100)
SB_RED    = (240,  80,  65)
SB_AMBER  = (240, 175,  40)
SB_BLUE   = ( 80, 165, 240)
SB_PURPLE = (175,  95, 240)
SB_CYAN   = ( 40, 210, 210)
SB_ORANGE = (240, 135,  40)

# Badge colors for controls
BADGE_BG  = (45,  52,  60)
BADGE_BD  = (80,  95, 110)

# Simulation
DEFAULT_SPEED      = 3
BASE_SPREAD_PROB   = 0.18
WIND_SPREAD_PROB   = 0.28
FIRE_TO_EMBER_PROB = 0.08
EMBER_TO_ASH_PROB  = 0.12
FF_EXT_RADIUS      = 2
FF_MOVES           = 2

WIND_DIRS = {
    "NONE":[], "NORTH":[(-1,-1),(-1,0),(-1,1)],
    "SOUTH":[(1,-1),(1,0),(1,1)], "EAST":[(-1,1),(0,1),(1,1)],
    "WEST":[(-1,-1),(0,-1),(1,-1)],
}
DANGER_DIST,WARN_DIST,SAFE_DIST = 4,8,12
DAY_DUR,NIGHT_ALPHA = 30,150
