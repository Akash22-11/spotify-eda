# Progress Log - Spotify EDA Notebook Fix

## Summary
Fixed inflated correlation claims and method mismatches in the Spotify EDA notebook. All markdown numbers now match recomputed values.

---

## Fixes Applied (Phase 2)

### 1. Cell `dfd85d10` (Section 7 Takeaway)
- **Problem**: loudness↔acousticness claimed ρ = −0.73; actual Spearman = −0.48, Pearson = −0.48
- **Fix**: Changed markdown from "loudness↔acousticness rho=−0.73" to "loudness↔acousticness ρ=−0.48"
- **Verification**: Both methods give −0.48

### 2. Cell `6f2f25ed` (Summary of Evidence table)
- **Problem A**: "Mastering louder != more popular (rho = +0.01)" — track-level loudness vs popularity is actually +0.20 (Spearman/Pearson)
- **Fix A**: Changed to "(ρ = +0.20 track-level)"
- **Problem B**: "Korean 27.5 vs English 14.8 (85% lift)" — actual lift is 86.6% → 87%
- **Fix B**: Changed to "(87% lift)"
- **Verification**: Korean 27.5 vs English 14.8 → (27.5−14.8)/14.8 = 86.6% → 87%

### 3. Cell `b4332473` (Hypothesis H5)
- **Problem**: "rho(loudness, popularity) = +0.01" in meaning text
- **Fix**: Changed to "rho(loudness, popularity) = +0.20 track-level"
- **Verification**: Spearman = 0.204, Pearson = 0.201

### 4. Cell `04708cfd` (Hypotheses Takeaway)
- **Problem**: Missing clarification about track-level loudness correlation
- **Fix**: Added "H5 clarifies track-level loudness vs popularity rho=+0.20 (not +0.01)"

---

## Verification Results (Phase 3)

### Notebook Validation
- nbformat: OK (v4.5, 45 cells, 22 code, 23 markdown)
- No execution errors in stored outputs

### Runtime Checks
- Raw rows: 62,317 → Clean rows: 62,239 (78 track_id duplicates removed)
- Infinite values: 0
- track_id with multiple languages: 0
- Zero popularity rows: 17,698 (28.4%)

### Final Correlation Table (Spearman, clean data)
| Pair | ρ |
|------|-----|
| loudness↔energy | 0.774 |
| loudness↔acousticness | -0.483 |
| loudness vs popularity | 0.204 |
| energy vs popularity | 0.131 |
| danceability vs popularity | -0.015 |
| valence vs popularity | -0.032 |
| acousticness vs popularity | -0.120 |
| speechiness vs popularity | -0.017 |
| instrumentalness vs popularity | -0.089 |
| liveness vs popularity | -0.019 |
| tempo vs popularity | 0.019 |
| duration vs popularity | -0.054 |
| year vs mean_loudness | 0.514 |

### Cross-Check (5 random markdown numbers)
1. loudness↔acousticness ρ = −0.483 (markdown: −0.48) — PASS
2. Korean vs English lift = 87% (markdown: 87%) — PASS
3. max |ρ| with popularity = 0.204 (markdown: 0.20) — PASS
4. loudness↔energy ρ = 0.774 (markdown: 0.77) — PASS
5. year vs mean_loudness ρ = 0.514 (markdown: 0.51) — PASS

---

## Remaining Risks
1. **Name+artist duplicates** (25,072 flagged): Correlations strengthen when these are dropped (loudness vs popularity: 0.20 → 0.31). Current analysis keeps them as sensitivity check only.
2. **Zero-inflated popularity** (28.4%): Mean/Spearman on full data may be influenced by floor effect. Hurdle model recommended.
3. **No genre column**: Language is strongest available signal but genre would be more granular.

---

REVIEW COMPLETE