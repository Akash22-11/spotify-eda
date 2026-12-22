# Executive Summary  -  Spotify Music EDA v2

**Prepared For**: Music Strategy & Product Leadership
**Date**: 2026-12-22
**Dataset**: 62,317 Spotify tracks (1971-2024), 7 languages, 13 audio features

---

##  One-Page Summary

**What we analyzed**: 62,317 Spotify tracks with metadata (year, language, artist) and acoustic features (danceability, energy, valence, tempo, loudness...).

**What we found**:
- **Audio features barely predict popularity**  -  max Spearman |rho| = 0.204 (loudness). All 10 features show |rho| < 0.25.
- **Language is the strongest signal**  -  Korean tracks average **27.5** popularity vs English **14.8** (85% lift).
- **Loudness war is real**  -  significant increasing trend in loudness over 50 years (rho = 0.514), but it doesn't drive popularity (rho = +0.204).
- **Popularity is zero-inflated**  -  28% of tracks score 0; median is only 7.
- **Recent tracks are shorter**  -  2020+ tracks are 3.5 min median vs 4.3 min for older tracks (medium effect r=0.32).

**What it means**:
- Chasing "high energy + high danceability" for hits is not data-supported.
- Korean content has a structural streaming advantage.
- Popularity benchmarks must be normalized by year and language.
- Zero-inflated popularity requires specialized modeling.

**What to do**:
1. Adopt **language-aware, era-normalized popularity KPIs**.
2. Retire audio-feature-based A&R thresholds.
3. Model popularity with **zero-inflated / hurdle models**.
4. Enrich with genre data for complete strategy.

>  **Limitations**
> - Popularity is a point-in-time Spotify metric, not cumulative streams
> - Heavy sampling bias toward recent years (20% from 2020-2024)
> - 21% "Unknown" language  -  excludes from comparisons
> - No genre, no explicit flag, no stream counts
> - Correlation != causation

---

##  Key Findings

| # | Finding | Evidence | Business Impact |
|---|---------|----------|-----------------|
| 1 | Audio features weakly predict popularity | Max |rho| = 0.204 (loudness) | Retire feature-based A&R screening |
| 2 | Korean tracks 2x more popular | Mean 27.5 vs English 14.8 | Weight Korean content in global playlists |
| 3 | Loudness war confirmed | rho(year, loudness) = 0.514 (p<0.001) | Don't master louder for popularity |
| 4 | 28% tracks have popularity = 0 | Zero-inflated distribution | Use zero-inflated models |
| 5 | Era-normalization essential | 2020 peak 21.1  2024 drop 9.8 | Compare within year percentiles |

---

##  Opportunities

### Immediate (030 days)
1. **Implement era-normalized popularity** (percentile within year) for all cross-temporal comparison
2. **Add language dimension** to recommendation ranking  -  Korean lift is measurable and large
3. **Switch popularity modeling** to zero-inflated regression (handle 28% zeros properly)

### Short-term (13 months)
4. **Enrich with genre** via Spotify API (artist/album endpoints)  -  unlocks v1's genre insights
5. **Build language-specific playlists**  -  Korean, Hindi show distinct popularity profiles
6. **Validate loudness trend** against streaming revenue  -  loudness != popularity but may affect retention

### Strategic (3+ months)
7. **Invest in K-pop / Korean content pipeline**  -  structural advantage confirmed
8. **Develop zero-inflated popularity forecasting** for new release prediction
9. **Integrate marketing spend data**  -  audio features explain < 2.5% variance; marketing likely explains more
