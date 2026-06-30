# Game Configuration

# Game Settings
GAME_TITLE = "Ancestors: The Humankind Odyssey - Python Edition"
GAME_VERSION = "0.1.0"
FPS = 60

# Display Settings
SCREEN_WIDTH = 1280
SCREEN_HEIGHT = 720
USE_ASCII_MODE = True  # Set to False for pygame graphics

# Time Settings (in game ticks)
TICKS_PER_DAY = 1440
TICKS_PER_SEASON = 30 * TICKS_PER_DAY
TICKS_PER_YEAR = 4 * TICKS_PER_SEASON

# Creature Settings
INITIAL_CLAN_SIZE = 5
MAX_CLAN_SIZE = 50
CREATURE_LIFESPAN = 300  # days (varies by species)

# Survival System
HUNGER_RATE = 0.5  # per tick
THIRST_RATE = 0.7  # per tick
FATIGUE_RATE = 0.3  # per tick
HUNGER_THRESHOLD = 30  # critical level
THIRST_THRESHOLD = 40  # critical level
FATIGUE_THRESHOLD = 50  # critical level

# Breeding System
BREEDING_AGE_MIN = 15  # days
BREEDING_AGE_MAX = 100  # days
BREEDING_CHANCE = 0.05  # per tick (when conditions met)
GESTATION_PERIOD = 10  # days

# Evolution System
EVOLUTION_STAGES = [
    {"name": "Australopithecus", "year": 3_000_000, "traits": ["bipedal", "tooluse"]},
    {"name": "Homo Habilis", "year": 2_400_000, "traits": ["bipedal", "tooluse", "fire_resistant"]},
    {"name": "Homo Erectus", "year": 1_900_000, "traits": ["bipedal", "tooluse", "fire_use", "hunting"]},
    {"name": "Homo Neanderthalensis", "year": 400_000, "traits": ["bipedal", "tooluse", "fire_use", "hunting", "language"]},
    {"name": "Homo Sapiens", "year": 300_000, "traits": ["bipedal", "tooluse", "fire_use", "hunting", "language", "art"]},
]

# Combat System
PREDATOR_SPAWN_RATE = 0.01  # per tick
PREDATOR_TYPES = {
    "Lion": {"health": 100, "damage": 25, "speed": 15},
    "Hyena": {"health": 60, "damage": 15, "speed": 12},
    "Saber-tooth": {"health": 120, "damage": 30, "speed": 13},
    "Leopard": {"health": 50, "damage": 20, "speed": 18},
}

# World Settings
TERRITORY_COUNT = 12
RESOURCE_TYPES = ["berries", "meat", "water", "wood", "stone", "fruit"]
RESOURCE_REGENERATION_RATE = 0.1

# Difficulty Levels
DIFFICULTY_SETTINGS = {
    "Easy": {"hunger_multiplier": 0.5, "predator_frequency": 0.5},
    "Normal": {"hunger_multiplier": 1.0, "predator_frequency": 1.0},
    "Hard": {"hunger_multiplier": 1.5, "predator_frequency": 1.5},
    "Hardcore": {"hunger_multiplier": 2.0, "predator_frequency": 2.0},
}

# Development
DEBUG_MODE = False
AUTO_SAVE_INTERVAL = 100  # ticks
SAVE_FILE = "savegame.json"
