"""
Configuration constants for the Spotify EDA project.
"""
from pathlib import Path

# Project root
ROOT = Path(__file__).resolve().parents[1]

# Data paths
RAW_DIR = ROOT / "data" / "raw"
PROCESSED_DIR = ROOT / "data" / "processed"
RAW_TRACKS = RAW_DIR / "spotify_tracks.csv"
RAW_DICT = RAW_DIR / "spotify_data_description.csv"
CLEAN_TRACKS = PROCESSED_DIR / "spotify_tracks_clean.csv"

# Visuals
VISUALS_DIR = ROOT / "visuals"

# Reports
REPORTS_DIR = ROOT / "reports"

# Random seed for reproducibility
RANDOM_SEED = 42

# Sentinel values
SENTINEL_NEG_ONE = -1.0
SENTINEL_LOUDNESS = -100000.0

# Valid ranges for Spotify audio features
VALID_RANGES = {
    "acousticness": (0.0, 1.0),
    "danceability": (0.0, 1.0),
    "energy": (0.0, 1.0),
    "instrumentalness": (0.0, 1.0),
    "liveness": (0.0, 1.0),
    "speechiness": (0.0, 1.0),
    "valence": (0.0, 1.0),
    "tempo": (0.0, 250.0),
    "loudness": (-60.0, 5.0),
    "key": (0, 11),
    "mode": (0, 1),
    "time_signature": (2, 7),  # common: 3, 4; rare: 5, 7
}

# Thresholds
MIN_TRACKS_PER_LANGUAGE = 500
MIN_TRACKS_PER_ARTIST = 5
MIN_YEAR_COUNT = 500
DURATION_MIN_SEC = 30
DURATION_MAX_SEC = 600  # 10 minutes
POPULARITY_ZERO_THRESHOLD = 0

# Visual style
DPI = 300
FIGURE_FACE_COLOR = "#FFFFFF"
GRID_COLOR = "#E1E0D9"
PRIMARY_COLOR = "#2a78d6"      # blue
HIGHLIGHT_COLOR = "#eb6834"    # orange
NEUTRAL_COLOR = "#b0b0aa"      # gray
ACCENT_GREEN = "#008300"       # green
ACCENT_RED = "#e34948"         # red
ACCENT_AQUA = "#1baf7a"        # aqua
TEXT_PRIMARY = "#0b0b0b"
TEXT_SECONDARY = "#52514e"
FONT_FAMILY = "DejaVu Sans"

# Category order for language plots
LANGUAGE_ORDER = ["English", "Korean", "Hindi", "Tamil", "Unknown", "Telugu", "Malayalam"]
LANGUAGE_ORDER_REV = list(reversed(LANGUAGE_ORDER))

# Feature groups for pairplot
KEY_FEATURES = ["popularity", "danceability", "energy", "valence", "loudness", "acousticness", "tempo"]

# Key names for plotting
KEY_NAMES = {0: "C", 1: "C#", 2: "D", 3: "D#", 4: "E", 5: "F",
             6: "F#", 7: "G", 8: "G#", 9: "A", 10: "A#", 11: "B"}