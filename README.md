# Spotify Music EDA v2 — Year & Language Analysis

An exploratory data analysis of 62,317 Spotify tracks (1971–2024) with metadata (year, language, artist) and acoustic features (danceability, energy, valence, tempo, loudness, etc.), looking at what drives streaming popularity.

For a concise overview of the findings, business implications, and recommended next steps, see the [Executive Summary](reports/executive_summary.md).

---

## Key findings

- **Audio features barely predict popularity** — max Spearman |ρ| = 0.20 (loudness). All 10 audio features show |ρ| < 0.25 with popularity. Conventional "hit-making" features (danceability, energy, valence) are not predictive.
- **Language is the strongest signal** — Korean tracks average 27.5 popularity vs English 14.8 (85% lift). Language explains more variance than any audio feature.
- **Loudness war is real** — significant increasing trend in loudness over 50 years (ρ = 0.51, p < 0.001), but loudness does not drive popularity (ρ = +0.01).
- **Popularity is zero-inflated** — 28% of tracks score 0; median is only 7. Popularity is a censored measure, not a normal variable.
- **Era-normalization essential** — 2020 peak popularity (21.1) dropped to 9.8 in 2024. Comparing raw popularity across years is misleading.

---

## Repository layout

```
.
├── build_eda_assets.py        # Regenerates all charts, cleaned data, and reports
├── requirements.txt
├── README.md
│
├── data/
│   ├── raw/
│   │   ├── spotify_tracks.csv              # 62,317 tracks, 22 columns
│   │   └── spotify_data_description.csv    # Data dictionary (22 rows)
│   └── processed/
│       └── spotify_tracks_clean.csv        # Cleaned dataset
│
├── notebooks/
│   └── spotify_eda.ipynb       # Main EDA notebook (fully executed)
│
├── src/
│   ├── config.py               # Paths, thresholds, visual style
│   ├── data_loader.py          # Loading utilities
│   ├── cleaning.py             # Sentinel→NaN, dedup, type fixes, flags
│   ├── stats_utils.py          # Correlation, hypothesis tests, effect sizes
│   └── plotting.py             # Reusable chart helpers
│
├── visuals/                    # 14 PNG charts (300 DPI)
│   ├── 01_popularity_distribution.png
│   ├── 02_top_languages_count.png
│   ├── 03_audio_features_distribution.png
│   ├── 04_popularity_vs_audio_features.png
│   ├── 05_correlation_heatmaps.png
│   ├── 06_popularity_by_language.png
│   ├── 07_yearly_popularity_trend.png
│   ├── 08_temporal_audio_features.png
│   ├── 09_key_features_pairplot.png
│   ├── 10_top_artists_count.png
│   ├── 11_top_artists_popularity.png
│   ├── 12_duration_distribution.png
│   ├── 13_bivariate_pairs.png
│   └── 14_key_mode_analysis.png
│
├── reports/                    # 4 Markdown reports
│   ├── data_cleaning_report.md
│   ├── eda_report.md
│   ├── business_insights_report.md
│   ├── executive_summary.md
│   └── hypotheses_summary.csv
│
└── archive/                    # v1 genre-analysis material (tagged v1-genre-analysis)
```

---

## Dataset summary (v2)

| Metric | Value |
|---|---|
| **Raw tracks** | 62,317 |
| **Cleaned tracks** | 62,239 (after removing 156 duplicate track_ids, keeping highest popularity) |
| **Columns** | 22 (track_id, track_name, artist_name, year, popularity, artwork_url, album_name, 13 audio features, track_url, language) |
| **Year range** | 1971 – 2024 |
| **Languages** | 7 (English, Korean, Hindi, Tamil, Unknown, Telugu, Malayalam) |
| **Target feature** | `popularity` (0–100 score, Spotify metric, zero-inflated) |
| **Audio features** | danceability, energy, speechiness, acousticness, instrumentalness, liveness, valence, tempo, loudness, key, mode, time_signature, duration_ms |
| **Known quality issues** | `-1` used as missing placeholder in audio features/key/mode/time_signature/tempo; loudness sentinel `-100000` dB; ~200 tracks <30s, ~370 >10min; "Unknown" language 21%; heavy recent-year sampling bias |

### Feature ranges (corrected for sentinels)

| Feature | Valid Range | Sentinel Fixed |
|---|---|---|
| danceability, energy, speechiness, acousticness, instrumentalness, liveness, valence | 0.0 – 1.0 | -1 → NaN |
| tempo | 0 – 250 BPM | -1 → NaN |
| loudness | -60 – +5 dB | -100000 → NaN |
| key | 0 – 11 (Int64) | -1 → NaN |
| mode | 0, 1 (Int64) | -1 → NaN |
| time_signature | 3, 4 common; 1, 5, 7 rare (Int64) | -1 → NaN |

---

## Reproducing the analysis

### Setup

**Requirements**
- Python ≥ 3.9
- Dependencies in `requirements.txt` (pandas, numpy, matplotlib, seaborn, scipy, jupyter, nbconvert)

**Clone and run**
```bash
git clone https://github.com/Akash22-11/spotify-eda.git
cd spotify-eda

# Virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

### Regeneration

```bash
# Regenerate all charts, cleaned data, and reports
python build_eda_assets.py
```

Outputs created:
- `visuals/01_popularity_distribution.png` through `12_duration_distribution.png`
- `data/processed/spotify_tracks_clean.csv`
- `reports/*.md` (4 reports + hypotheses summary)

### Run the notebook

```bash
jupyter lab notebooks/spotify_eda.ipynb
```

The notebook is fully executed with outputs saved. To re-execute:
```bash
jupyter nbconvert --to notebook --execute --inplace notebooks/spotify_eda.ipynb
```

### Google Colab

1. Upload `data/raw/spotify_tracks.csv` to Colab session
2. Run the notebook — paths use `pathlib` and resolve relative to repo root
3. Or mount Google Drive and clone repo there

---

## Reports

| File | Purpose |
|---|---|
| `reports/executive_summary.md` | One-page, non-technical overview for leadership |
| `reports/eda_report.md` | Full statistical findings, distributions, correlations, temporal/language analysis |
| `reports/business_insights_report.md` | Actionable recommendations for curators, artists, product teams with quantified impact |
| `reports/data_cleaning_report.md` | Every cleaning step, sentinel counts, duplicate handling, missing values |
| `reports/hypotheses_summary.csv` | 6 hypothesis tests: test, statistic, p-value, effect size, decision, plain-English meaning |

---

## Limitations

- **Popularity is a point-in-time metric**, not cumulative streams or historical measure
- **Heavy sampling bias** — 38% of tracks from 2020–2024; pre-2005 trends based on < 1000 tracks/year
- **"Unknown" language** — 21% of catalog; excluded from language comparisons
- **No genre, no explicit flag, no stream counts** — limits segmentation depth
- **Correlation ≠ causation** — popularity driven by marketing, playlists, artist brand, not audio features
- **Single-artist column** — `artist_name` often holds multiple artists (comma-separated); not exploded

---

## License

MIT License — free to use for learning, portfolio, or reference.