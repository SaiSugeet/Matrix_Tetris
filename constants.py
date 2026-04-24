# Game dimensions
SCREEN_WIDTH = 700
SCREEN_HEIGHT = 640
BLOCK_PIXEL = 24
GAME_COLS = 10
GAME_ROWS = 20

# Playfield position
PLAY_X = 60
PLAY_Y = 40

# Colors (RGB)
BG = (0, 0, 0)
MATRIX = (0, 255, 102)
DARK = (0, 100, 40)

# Visual effects
SCANLINE_ALPHA = 28
SHOW_RAIN = False

# Key repeat settings
DAS_INITIAL = 0.15
DAS_INTERVAL = 0.06

# Game mechanics
SOFT_DROP_MULT = 6

# Preview block settings
PREVIEW_CELL = BLOCK_PIXEL * 2
PREVIEW_ORIGIN_X = PLAY_X + GAME_COLS * BLOCK_PIXEL + 50
PREVIEW_ORIGIN_Y = PLAY_Y + 40
