import pygame

# Window Settings
WINDOW_WIDTH = 900
WINDOW_HEIGHT = 500
FPS = 60

# Colors
BLACK = (0, 0, 0)
DARK_GRAY = (26, 26, 26)
WHITE = (255, 255, 255)
RED = (255, 68, 68)
GREEN = (0, 255, 153)

# Game Settings
MAX_LIVES = 3
STAGE_TIME_LIMIT = 60  # seconds
TYPING_PENALTY = 0.1   # damage per mistake
LAG_PENALTY = 0.05     # damage per second when behind

# Sound Settings
TYPING_SOUNDS = {
    "soft": "assets/sfx/keyboard_soft.wav",
    "mechanical": "assets/sfx/keyboard_mechanical.wav",
    "tactile": "assets/sfx/keyboard_tactile.wav"
}

# Language Settings
LANGUAGES = {
    "id": "Indonesia",
    "en": "English",
    "jp": "日本語",
    "kr": "한국어",
    "cn": "中文",
    "es": "Español",
    "ru": "Русский"
}

# Default Settings
DEFAULT_SETTINGS = {
    "language": "id",
    "keyboard_sound": "soft",
    "time_limit": 60,
    "difficulty": "normal"
}

# UI Settings
FONT_SIZE = 32
SMALL_FONT_SIZE = 24
TEXT_INPUT_HEIGHT = 50
PROGRESS_BAR_HEIGHT = 20

# Asset Paths
KEYBOARD_LETTERS_PATH = "assets/Keyboard Letters and Symbols.png"
KEYBOARD_EXTRAS_PATH = "assets/Keyboard Extras.png"
FONT_PATH = "assets/font.ttf"
MUSIC_PATH = "assets/Music.mp3"

# Keyboard Display Settings
KEYBOARD_BASE_X = 50
KEYBOARD_BASE_Y = 350  # Akan muncul di bawah area mengetik


# Scene States
SCENE_MENU = "menu"
SCENE_GAME = "game"
SCENE_SETTINGS = "settings"
SCENE_END = "end"