"""
Data loading utilities.
"""

import pandas as pd

from src.config import CLEAN_TRACKS, RAW_DICT, RAW_TRACKS


def load_raw_tracks() -> pd.DataFrame:
    """Load the raw Spotify tracks CSV."""
    return pd.read_csv(RAW_TRACKS)


def load_data_dictionary() -> pd.DataFrame:
    """Load the data description CSV (Column Name, Description)."""
    return pd.read_csv(RAW_DICT)


def load_clean_tracks() -> pd.DataFrame:
    """Load the cleaned dataset."""
    return pd.read_csv(CLEAN_TRACKS)


def save_clean_tracks(df: pd.DataFrame) -> None:
    """Save the cleaned dataset."""
    CLEAN_TRACKS.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(CLEAN_TRACKS, index=False)
    print(f"Saved cleaned data to {CLEAN_TRACKS}")