# Business Insights Report  -  Spotify EDA v2

**Audience**: Music strategists, playlist curators, product teams
**Date**: 2026-12-22

---

## Executive Summary

This analysis of 62,317 Spotify tracks reveals that **audio features alone are poor predictors of streaming popularity** (max |rho| = 0.20). Instead, **language** and **temporal context** are the dominant signals: Korean-language tracks average 2x the popularity of English tracks, and a significant "loudness war" trend exists over the past 50 years.

---

## Key Findings with Business Impact

### 1. Audio Features != Hit Predictors
**Evidence**: Max Spearman |rho| = 0.204 (loudness). All audio features show |rho| < 0.25 with popularity.
**Impact**: Retire audio-feature-based A&R screening (e.g., "target danceability > 0.7"). These features explain < 2.25% of popularity variance.
**Recommendation**: Shift to language-aware and temporal-aware popularity benchmarks.

### 2. Korean Language Tracks Outperform
**Evidence**: Korean mean popularity = 27.5 (n = 6,893) vs English 14.8 (n = 23,392) vs Hindi 18.2 (n = 5,740).
**Impact**: K-pop's global streaming dominance is measurable in raw popularity scores. Playlist curators should weight Korean content appropriately.
**Quantified**: Korean tracks are ~12.7 points more popular than English on average  -  a 85% relative lift.

### 3. Loudness War Confirmed
**Evidence**: Spearman rho = 0.514 (p = 7.02e-05) between year and mean loudness.
**Impact**: Mastering louder has been a sustained industry trend. However, correlation with popularity is weak (rho = +0.204), so loudness alone is not a success driver.
**Recommendation**: Don't push loudness for popularity gains; it's a production norm, not a success driver.

### 4. Popularity Is Zero-Inflated
**Evidence**: 28% of tracks have popularity = 0 (median = 7).
**Impact**: Popularity is a censored measure  -  zeros may mean "unmeasured" not "unpopular". Models should use zero-inflated or hurdle approaches.
**Recommendation**: Treat popularity=0 as a separate class or use log(1+popularity) transformations.

### 5. Temporal Skew Requires Era-Normalized KPIs
**Evidence**: 23,890 tracks from 2020s vs < 500/year before 2005. 2024 mean popularity dropped to 9.8 from 2020 peak of 21.1.
**Impact**: Comparing a 2024 track to a 2010 track on raw popularity is meaningless.
**Recommendation**: Normalize popularity by year/era percentile before cross-temporal comparison.

### 6. No Genre Data  -  Major Limitation
**Impact**: Cannot replicate v1's finding that "genre is the dominant factor." This dataset only supports language-level analysis.
**Recommendation**: Enrich with genre via artist/album metadata or Spotify API for full strategy.

---

## Recommendations by Team

### Playlist Curators / Recommendation Teams
1. **Weight Korean-language content higher** in global playlists  -  85% popularity lift vs English baseline.
2. **Use era-normalized popularity percentiles** instead of raw scores for cross-decade recommendations.
3. **Deprioritize audio-feature targeting**  -  energy/danceability/valence thresholds don't predict hits.

### Artists / Labels
1. **Don't master louder for popularity**  -  loudness correlates rho = +0.014 with popularity (zero practical effect).
2. **Language choice matters**  -  Korean releases have structural streaming advantage.
3. **Avoid chasing "high energy + high danceability"**  -  weakest predictor among audio features.

### Product Teams (Listener Segmentation)
1. **Segment by language first**, audio features second  -  language explains more variance.
2. **Model popularity as zero-inflated**  -  28% zeros require hurdle/zero-inflated models.
3. **Include year as a feature** in any popularity prediction model  -  strong temporal trends.

---

## Limitations

- **Popularity is a snapshot** (current at collection), not cumulative streams or historical measure
- **Sampling skew**: 20% of tracks from 2020-2024; pre-2005 trends based on < 1000 tracks total
- **"Unknown" language**: 21% of catalog  -  biases language comparisons
- **No genre, no explicit flag, no stream counts**  -  limits segmentation depth
- **Correlation != causation**  -  popularity driven by marketing, playlists, artist brand, not audio features
- **Single-artist column**  -  `artist_name` often holds multiple artists (comma-separated); not exploded here

---

*All numbers derived from cleaned dataset. See `eda_report.md` for statistical details.*
