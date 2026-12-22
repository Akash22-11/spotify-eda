# Exploratory Data Analysis Report  -  Spotify Tracks (v2)

**Dataset**: 62,317 tracks (cleaned: 62,239)
**Year Range**: 19712024
**Languages**: 7
**Date**: 2026-12-22

---

## 1. Target Variable: Popularity

- **Distribution**: Highly right-skewed, zero-inflated (28% at 0)
- **Mean**: 15.4
- **Median**: 7
- **Std**: 18.6
- **Skewness**: 1.23
- **Zero popularity**: 28.4%

**Key Insight**: Popularity is not a normal variable  -  most tracks have very low scores, with a long tail of popular tracks. The 28% zeros suggest either new/unpromoted tracks or measurement floor effects.

---

## 2. Audio Feature Distributions

All audio features (danceability, energy, valence, acousticness, speechiness, liveness, instrumentalness) are bounded 01 with varying shapes:

| Feature | Mean | Median | Skew | Notes |
|---------|------|--------|------|-------|
| Danceability | 0.598 | 0.631 | -0.76 | Moderately left-skewed |
| Energy | 0.603 | 0.639 | -0.54 | High-energy bias |
| Valence | 0.496 | 0.508 | -0.12 | Near-symmetric |
| Acousticness | 0.363 | 0.286 | 0.49 | Bimodal (peaks near 0 and 1) |
| Speechiness | 0.088 | 0.049 | 4.49 | Extreme right skew |
| Liveness | 0.195 | 0.125 | 2.30 | Right skew |
| Instrumentalness | 0.147 | 0.000 | 1.82 | Extreme right skew |

**Tempo**: Mean 118.0 BPM, Median 118.0 BPM
**Loudness**: Mean -8.9 dB, range ~-60 to +5 dB
**Duration**: Median 3.9 min, 2,272.0 outliers (IQR rule)

---

## 3. Correlation Analysis

### Pearson vs Spearman with Popularity

| Feature | Pearson r | Spearman rho |
|---------|-----------|------------|
| danceability     | +0.042 | -0.015 |
| energy           | +0.147 | +0.131 |
| valence          | +0.009 | -0.032 |
| tempo            | +0.028 | +0.019 |
| acousticness     | -0.138 | -0.120 |
| loudness         | +0.201 | +0.204 |
| speechiness      | -0.054 | -0.017 |
| instrumentalness | -0.127 | -0.089 |
| liveness         | -0.012 | -0.019 |
| duration_ms      | -0.040 | -0.054 |


**Key Finding**: All correlations with popularity are weak (|r| < 0.25). Loudness has the strongest monotonic relationship (rho = +0.20), but this is still a small effect.

### Strongest Inter-Feature Correlations (|r| > 0.4)

| Feature 1 | Feature 2 | Pearson r | Interpretation |
|-----------|-----------|-----------|----------------|
| energy         | loudness       | +0.80 | Production intensity |
| energy         | acousticness   | -0.64 | Production intensity |
| danceability   | valence        | +0.63 |  -  |
| loudness       | instrumentalness | -0.55 | Production intensity |
| energy         | valence        | +0.53 | Production intensity |
| loudness       | acousticness   | -0.48 | Production intensity |
| danceability   | loudness       | +0.47 | Production intensity |
| loudness       | valence        | +0.47 | Production intensity |
| danceability   | energy         | +0.47 | Production intensity |
| instrumentalness | valence        | -0.43 |  -  |


---

## 4. Language Analysis

Popularity by language (languages with >= 500 tracks, excluding "Unknown"):

| Language | Tracks | Mean Pop | Median Pop |
|----------|--------|----------|------------|
| English    | 23,389 |    14.8 |         5 |
| Tamil      | 12,609 |    11.9 |         3 |
| Korean     |  6,893 |    27.5 |        26 |
| Hindi      |  5,740 |    18.2 |        11 |


**Key Finding**: Korean tracks have dramatically higher average popularity (27.5) vs English (14.8), Hindi (18.2), Tamil (11.9). This likely reflects K-pop's global streaming dominance.

---

## 5. Temporal Trends

### Yearly Popularity
- 1970s–1990s: Very few tracks (n < 500), volatile means
- 2000s: Mean ~1516
- 2010s: Peak around 2012 (mean ~19.5), then decline
- 2020s: 2020 spike (mean 21.1), sharp drop to 9.8 in 2024

### Loudness War
Spearman rho (year vs mean loudness): **0.514** (p = 7.02e-05)
**Confirmed**: Average loudness has increased significantly over time.


### Track Duration
Recent tracks (2020+) median: 3.5 min
Older tracks (pre-2020) median: 4.3 min
**Significant difference**: Recent tracks are shorter.


---

## 6. Artist Analysis

Top artists by track count: Shankar Mahadevan (1,391), Alan Silvestri (1,178), Daniel Pemberton (1,156)  -  largely soundtrack/compositional work.
Top artists by mean popularity (min 10 tracks): varies by artist.

---

## 7. Key Takeaways

1. **Popularity is weakly predicted by audio features**  -  max |rho| = 0.20 (loudness)
2. **Language is a stronger signal**  -  Korean tracks 2x more popular than English
3. **Loudness war is real**  -  significant increasing trend in loudness over decades
4. **Popularity distribution is zero-inflated**  -  28% of tracks at 0
5. **Temporal skew**  -  data heavily weighted toward 2020s; pre-2005 trends unreliable
6. **No genre data**  -  unlike v1, this dataset cannot analyze genre effects

---

*All figures computed from cleaned dataset. See `data_cleaning_report.md` for preprocessing details.*
