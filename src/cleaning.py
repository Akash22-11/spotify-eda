"""
Data cleaning functions for Spotify tracks dataset.
"""

import numpy as np
import pandas as pd

from src.config import (
    DURATION_MAX_SEC,
    DURATION_MIN_SEC,
    MIN_TRACKS_PER_LANGUAGE,
    SENTINEL_LOUDNESS,
    SENTINEL_NEG_ONE,
)


def find_sentinels(df: pd.DataFrame) -> dict[str, int]:
    """Count sentinel values (-1, -100000) in each numeric column before cleaning."""
    sentinel_counts = {}
    numeric_cols = df.select_dtypes(include=[np.number]).columns

    for col in numeric_cols:
        if col == "loudness":
            count = (df[col] == SENTINEL_LOUDNESS).sum()
        else:
            count = (df[col] == SENTINEL_NEG_ONE).sum()
        if count > 0:
            sentinel_counts[col] = int(count)

    return sentinel_counts


def convert_sentinels_to_nan(df: pd.DataFrame) -> pd.DataFrame:
    """Convert sentinel values to NaN in audio feature columns."""
    df = df.copy()

    # Columns that use -1 as missing placeholder
    sentinel_cols = [
        "acousticness", "danceability", "energy", "instrumentalness",
        "liveness", "speechiness", "valence", "tempo",
        "key", "mode", "time_signature"
    ]

    for col in sentinel_cols:
        if col in df.columns:
            df.loc[df[col] == SENTINEL_NEG_ONE, col] = np.nan

    # time_signature: 0 is also invalid (must be 1,3,4,5,7)
    if "time_signature" in df.columns:
        df.loc[df["time_signature"] == 0, "time_signature"] = np.nan

    # Loudness has special sentinel -100000
    if "loudness" in df.columns:
        df.loc[df["loudness"] == SENTINEL_LOUDNESS, "loudness"] = np.nan

    return df


def fix_dtypes(df: pd.DataFrame) -> pd.DataFrame:
    """Fix column dtypes after cleaning."""
    df = df.copy()

    # key, mode, time_signature should be integers (or categoricals)
    for col in ["key", "mode", "time_signature"]:
        if col in df.columns:
            # Convert to nullable Int64 to preserve NaN
            df[col] = pd.to_numeric(df[col], errors="coerce").astype("Int64")

    # Ensure year is int
    if "year" in df.columns:
        df["year"] = pd.to_numeric(df["year"], errors="coerce").astype("Int64")

    # Ensure popularity is int
    if "popularity" in df.columns:
        df["popularity"] = pd.to_numeric(df["popularity"], errors="coerce").astype("Int64")

    return df


def deduplicate_tracks(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Deduplicate by track_id, keeping row with highest popularity.
    Also identify name+artist duplicates for sensitivity check.
    """
    df = df.copy()
    initial_count = len(df)

    # Track_id dedup (primary)
    track_id_dups = df["track_id"].duplicated(keep=False)
    dup_count = track_id_dups.sum()

    if dup_count > 0:
        # Keep row with highest popularity for each track_id
        df = df.sort_values("popularity", ascending=False).drop_duplicates(
            subset=["track_id"], keep="first"
        )

    # Identify name+artist duplicates (for sensitivity)
    df["artist_name_clean"] = df["artist_name"].astype(str).str.strip()
    df["track_name_clean"] = df["track_name"].astype(str).str.strip()
    name_artist_dups = df.duplicated(subset=["track_name_clean", "artist_name_clean"], keep=False)
    name_artist_dup_count = name_artist_dups.sum()

    stats = {
        "initial_rows": initial_count,
        "track_id_duplicates": int(dup_count),
        "name_artist_duplicates": int(name_artist_dup_count),
        "final_rows": len(df),
    }

    return df, stats


def drop_url_columns(df: pd.DataFrame) -> pd.DataFrame:
    """Drop URL columns for numerical analysis."""
    df = df.copy()
    url_cols = ["artwork_url", "track_url"]
    existing = [c for c in url_cols if c in df.columns]
    if existing:
        df = df.drop(columns=existing)
    return df


def flag_small_languages(df: pd.DataFrame, min_tracks: int = MIN_TRACKS_PER_LANGUAGE) -> pd.DataFrame:
    """Add a flag column for languages with sufficient sample size.
    Also excludes 'Unknown' language regardless of count."""
    df = df.copy()
    lang_counts = df["language"].value_counts()
    valid_langs = lang_counts[lang_counts >= min_tracks].index
    # Explicitly exclude 'Unknown' even if it has many tracks
    valid_langs = valid_langs.difference(["Unknown"])
    df["language_valid"] = df["language"].isin(valid_langs)
    return df


def flag_duration_outliers(df: pd.DataFrame,
                           min_sec: int = DURATION_MIN_SEC,
                           max_sec: int = DURATION_MAX_SEC) -> pd.DataFrame:
    """Add flag for tracks with duration outside typical range."""
    df = df.copy()
    duration_sec = df["duration_ms"] / 1000.0
    df["duration_valid"] = (duration_sec >= min_sec) & (duration_sec <= max_sec)
    return df


def flag_popularity_zero(df: pd.DataFrame) -> pd.DataFrame:
    """Add flag for popularity == 0 tracks."""
    df = df.copy()
    df["popularity_nonzero"] = df["popularity"] > 0
    return df


def clean_tracks(df: pd.DataFrame) -> tuple[pd.DataFrame, dict]:
    """
    Full cleaning pipeline.
    Returns cleaned DataFrame and cleaning statistics.
    """
    stats = {}

    # 1. Find sentinels before cleaning
    stats["sentinels_before"] = find_sentinels(df)

    # 2. Convert sentinels to NaN
    df = convert_sentinels_to_nan(df)

    # 3. Fix dtypes
    df = fix_dtypes(df)

    # 4. Deduplicate
    df, dedup_stats = deduplicate_tracks(df)
    stats.update(dedup_stats)

    # 5. Drop URL columns for numerical work
    df = drop_url_columns(df)

    # 6. Flag categories for analysis
    df = flag_small_languages(df)
    df = flag_duration_outliers(df)
    df = flag_popularity_zero(df)

    # 7. Missing values summary after cleaning
    stats["missing_after"] = df.isna().sum().to_dict()
    stats["rows_after"] = len(df)
    stats["cols_after"] = len(df.columns)

    return df, stats


def get_cleaning_summary(before_stats: dict, after_stats: dict) -> pd.DataFrame:
    """Create a before/after cleaning summary table."""
    rows = []

    # Sentinel counts
    for col, count in before_stats.get("sentinels_before", {}).items():
        rows.append({
            "Check": f"Sentinel (-1/-100000) in {col}",
            "Before": count,
            "After": "Converted to NaN",
            "Action": "Sentinel → NaN"
        })

    # Duplicates
    rows.append({
        "Check": "Duplicate track_id",
        "Before": before_stats.get("track_id_duplicates", 0),
        "After": 0,
        "Action": "Dropped, kept highest popularity"
    })
    rows.append({
        "Check": "Duplicate track_name + artist_name",
        "Before": before_stats.get("name_artist_duplicates", 0),
        "After": "Flagged for sensitivity",
        "Action": "Not dropped; sensitivity check"
    })

    # Rows
    rows.append({
        "Check": "Total rows",
        "Before": before_stats.get("initial_rows", "N/A"),
        "After": after_stats.get("rows_after", "N/A"),
        "Action": "Cleaned"
    })

    return pd.DataFrame(rows)