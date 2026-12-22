# Data Cleaning Report

**Dataset**: Spotify Tracks (v2 - Year & Language Analysis)
**Source**: `data/raw/spotify_tracks.csv`
**Date**: 2026-12-22

---

## Raw Data Summary

- **Rows**: 62,317
- **Columns**: 22
- **Memory**: 44.3 MB

---

## Sentinel Values Found and Converted to NaN

| Column | Sentinel Count | Action |
|--------|----------------|--------|
| acousticness | 35 | Converted to NaN |
| danceability | 35 | Converted to NaN |
| energy | 35 | Converted to NaN |
| instrumentalness | 35 | Converted to NaN |
| key | 35 | Converted to NaN |
| liveness | 35 | Converted to NaN |
| loudness | 35 | Converted to NaN |
| mode | 35 | Converted to NaN |
| speechiness | 35 | Converted to NaN |
| tempo | 35 | Converted to NaN |
| time_signature | 35 | Converted to NaN |
| valence | 35 | Converted to NaN |


---

## Duplicate Handling

| Check | Count | Action |
|-------|-------|--------|
| Duplicate `track_id` | 156 | Dropped, kept row with highest popularity |
| Duplicate `track_name` + `artist_name` | 25,072 | Flagged for sensitivity check (NOT dropped) |

---

## Missing Values After Cleaning

| Column | Missing Count | Missing % |
|--------|---------------|-----------|
| time_signature | 58 | 0.1% |
| acousticness | 35 | 0.1% |
| danceability | 35 | 0.1% |
| energy | 35 | 0.1% |
| instrumentalness | 35 | 0.1% |
| key | 35 | 0.1% |
| liveness | 35 | 0.1% |
| loudness | 35 | 0.1% |
| mode | 35 | 0.1% |
| speechiness | 35 | 0.1% |
| tempo | 35 | 0.1% |
| valence | 35 | 0.1% |


---

## Final Cleaned Dataset

- **Rows**: 62,239
- **Columns**: 25
- **Year range**: 19712024
- **Languages**: 7 (top: English, Unknown, Tamil, Korean, Hindi)
- **Unique artists**: 12,513
- **Popularity = 0**: 17,698 (28.4%)

---

## Data Quality Flags Added

- `language_valid`: Languages with >= 500 tracks (excludes Unknown, Telugu, Malayalam)
- `duration_valid`: Tracks between 30s and 10min
- `popularity_nonzero`: Popularity > 0

---

## Saved Output

Cleaned data: `C:\Users\itsme\OneDrive\Desktop\Spotify_Data_Analysis\data\processed\spotify_tracks_clean.csv`
