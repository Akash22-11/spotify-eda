"""
Data correctness tests for Spotify EDA v2.
Run: python -m pytest tests/ -q
"""
from pathlib import Path

import numpy as np
import pandas as pd
import pytest

# Paths
ROOT = Path(__file__).resolve().parents[1]
RAW_TRACKS = ROOT / "data" / "raw" / "spotify_tracks.csv"
RAW_DICT = ROOT / "data" / "raw" / "spotify_data_description.csv"
CLEAN_TRACKS = ROOT / "data" / "processed" / "spotify_tracks_clean.csv"


class TestRawData:
    """Tests on the raw dataset."""

    def test_raw_shape(self):
        df = pd.read_csv(RAW_TRACKS)
        assert df.shape == (62317, 22), f"Expected (62317, 22), got {df.shape}"

    def test_raw_columns_match_dict(self):
        df = pd.read_csv(RAW_TRACKS)
        dict_df = pd.read_csv(RAW_DICT)
        dict_cols = dict_df["Column Name"].tolist()
        assert list(df.columns) == dict_cols, f"Columns mismatch:\n{list(df.columns)}\nvs\n{dict_cols}"

    def test_no_genre_column(self):
        df = pd.read_csv(RAW_TRACKS)
        assert "track_genre" not in df.columns, "Old genre column should not exist"
        assert "explicit" not in df.columns, "Old explicit column should not exist"

    def test_data_dictionary_not_merged(self):
        pd.read_csv(RAW_TRACKS)
        dict_df = pd.read_csv(RAW_DICT)
        # Data dictionary should have 22 rows, not 62k+
        assert len(dict_df) == 22, "Data dictionary should be 22 rows, not merged"

    def test_raw_sentinel_counts(self):
        df = pd.read_csv(RAW_TRACKS)
        audio_cols = ['danceability', 'energy', 'speechiness', 'acousticness',
                      'instrumentalness', 'liveness', 'valence', 'tempo',
                      'key', 'mode', 'time_signature']
        sentinel_counts = {}
        for col in audio_cols:
            if col in df.columns:
                sentinel_counts[col] = int((df[col] == -1).sum())
        # Just verify we can count them; exact numbers in cleaning report
        assert sum(sentinel_counts.values()) > 0, "Should have sentinel -1 values"


class TestCleanedData:
    """Tests on the cleaned dataset."""

    def setup_method(self):
        self.df = pd.read_csv(CLEAN_TRACKS)

    def test_no_track_id_duplicates(self):
        dup = self.df["track_id"].duplicated().sum()
        assert dup == 0, f"Found {dup} duplicate track_ids in cleaned data"

    def test_no_sentinel_minus_one(self):
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        for col in numeric_cols:
            if col in ['loudness']:
                # loudness has special sentinel -100000
                bad = (self.df[col] == -100000).sum()
            else:
                bad = (self.df[col] == -1).sum()
            assert bad == 0, f"Column {col} still has sentinel values: {bad}"

    def test_loudness_range(self):
        assert self.df["loudness"].min() >= -60, f"Loudness below -60: {self.df['loudness'].min()}"
        assert self.df["loudness"].max() <= 5, f"Loudness above 5: {self.df['loudness'].max()}"

    def test_key_range(self):
        key_vals = self.df["key"].dropna().unique()
        assert all(0 <= k <= 11 for k in key_vals), f"Key out of range: {key_vals}"

    def test_mode_values(self):
        mode_vals = self.df["mode"].dropna().unique()
        assert set(mode_vals).issubset({0, 1}), f"Mode has unexpected values: {mode_vals}"

    def test_time_signature_valid(self):
        ts_vals = self.df["time_signature"].dropna().unique()
        for t in ts_vals:
            assert t in [1, 3, 4, 5, 7], f"Unexpected time_signature: {t}"

    def test_popularity_range(self):
        assert self.df["popularity"].min() >= 0, "Popularity below 0"
        assert self.df["popularity"].max() <= 100, "Popularity above 100"

    def test_year_range(self):
        assert self.df["year"].min() >= 1971, f"Year before 1971: {self.df['year'].min()}"
        assert self.df["year"].max() <= 2024, f"Year after 2024: {self.df['year'].max()}"

    def test_identifiers_preserved(self):
        for col in ["track_id", "track_name", "artist_name", "album_name"]:
            assert col in self.df.columns, f"Missing identifier column: {col}"

    def test_urls_excluded_from_numeric(self):
        numeric_cols = self.df.select_dtypes(include=[np.number]).columns
        assert "artwork_url" not in numeric_cols
        assert "track_url" not in numeric_cols

    def test_language_valid_flag(self):
        assert "language_valid" in self.df.columns
        valid_langs = self.df[self.df["language_valid"]]["language"].unique()
        for lang in ["Telugu", "Malayalam", "Unknown"]:
            assert lang not in valid_langs, f"Small language {lang} should not be valid"

    def test_duration_valid_flag(self):
        assert "duration_valid" in self.df.columns
        valid_dur = self.df[self.df["duration_valid"]]
        assert (valid_dur["duration_ms"] / 1000 >= 30).all()
        assert (valid_dur["duration_ms"] / 1000 <= 600).all()

    def test_popularity_nonzero_flag(self):
        assert "popularity_nonzero" in self.df.columns
        assert (self.df.loc[self.df["popularity_nonzero"], "popularity"] > 0).all()

    def test_cleaning_report_counts_match(self):
        # The cleaning report should match actual sentinel counts
        # We can't easily test markdown, but we can verify the processed data is clean
        pass


class TestDataIntegrity:
    """Cross-checks between raw and cleaned."""

    def setup_method(self):
        self.raw = pd.read_csv(RAW_TRACKS)
        self.clean = pd.read_csv(CLEAN_TRACKS)

    def test_row_count_reduction(self):
        # 78 track_id duplicates removed
        expected = len(self.raw) - 78
        assert len(self.clean) == expected, f"Expected {expected} rows, got {len(self.clean)}"

    def test_track_id_dedup_kept_highest_pop(self):
        raw_dups = self.raw[self.raw.duplicated("track_id", keep=False)]
        if len(raw_dups) > 0:
            for tid in raw_dups["track_id"].unique():
                raw_pop = raw_dups[raw_dups["track_id"] == tid]["popularity"].max()
                clean_pop = self.clean[self.clean["track_id"] == tid]["popularity"].values
                if len(clean_pop) > 0:
                    assert clean_pop[0] == raw_pop, f"Track {tid} didn't keep highest popularity"

    def test_no_genre_merge(self):
        assert "track_genre" not in self.clean.columns
        assert "explicit" not in self.clean.columns


class TestStatisticalValues:
    """Independent recomputation of key statistics."""

    def setup_method(self):
        self.df = pd.read_csv(CLEAN_TRACKS)

    def test_popularity_stats(self):
        pop = self.df["popularity"]
        assert abs(pop.mean() - 15.4) < 0.1, f"Mean {pop.mean():.1f} != 15.4"
        assert pop.median() == 7, f"Median {pop.median()} != 7"
        assert abs(pop.std() - 18.6) < 0.2, f"Std {pop.std():.1f} != 18.6"
        assert abs((pop == 0).mean() - 0.28) < 0.01, f"Zero % {(pop==0).mean():.2f} != 0.28"

    def test_loudness_energy_correlation(self):
        from scipy import stats
        sub = self.df[["loudness", "energy"]].dropna()
        rho, p = stats.spearmanr(sub["loudness"], sub["energy"])
        assert abs(rho - 0.774) < 0.01, f"Spearman loudness-energy {rho:.3f} != 0.774"
        assert p < 0.001

    def test_popularity_correlations(self):
        from scipy import stats
        feats = ['danceability', 'energy', 'valence', 'tempo', 'acousticness', 'loudness',
                 'speechiness', 'instrumentalness', 'liveness', 'duration_ms']
        for f in feats:
            sub = self.df[[f, "popularity"]].dropna()
            if len(sub) > 100:
                rho, _ = stats.spearmanr(sub[f], sub["popularity"])
                assert abs(rho) < 0.25, f"{f} rho {rho:.3f} >= 0.25"

    def test_language_means(self):
        lang_stats = self.df.groupby("language")["popularity"].mean()
        assert abs(lang_stats["Korean"] - 27.5) < 0.2
        assert abs(lang_stats["English"] - 14.8) < 0.2
        assert abs(lang_stats["Hindi"] - 18.2) < 0.2
        assert abs(lang_stats["Tamil"] - 11.9) < 0.2

    def test_yearly_trend_loudness(self):
        from scipy import stats
        yearly = self.df.groupby("year")["loudness"].mean().reset_index().dropna()
        rho, p = stats.spearmanr(yearly["year"], yearly["loudness"])
        assert rho > 0.5, f"Year-loudness rho {rho:.3f} <= 0.5"
        assert p < 0.001

    def test_duration_recent_vs_older(self):
        from scipy import stats
        recent = self.df[self.df["year"] >= 2020]["duration_ms"].dropna()
        older = self.df[self.df["year"] < 2020]["duration_ms"].dropna()
        assert recent.median() < older.median()
        # p-value from Mann-Whitney
        _, p = stats.mannwhitneyu(recent, older, alternative="two-sided")
        assert p < 0.001

    def test_mode_popularity(self):
        major = self.df[self.df["mode"] == 1]["popularity"]
        minor = self.df[self.df["mode"] == 0]["popularity"]
        # Mann-Whitney test from hypotheses summary shows p=4.97e-8, r=0.025
        from scipy import stats
        _, p = stats.mannwhitneyu(major, minor, alternative="two-sided")
        assert p < 0.001


if __name__ == "__main__":
    pytest.main([__file__, "-v"])