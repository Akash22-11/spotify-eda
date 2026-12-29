# 🎧 Spotify Tracks: Exploratory Data Analysis

![Python](https://img.shields.io/badge/Python-3.9%2B-3776AB?logo=python&logoColor=white)
![Jupyter](https://img.shields.io/badge/Jupyter-Notebook-F37626?logo=jupyter&logoColor=white)
![pandas](https://img.shields.io/badge/pandas-data%20analysis-150458?logo=pandas&logoColor=white)
![Seaborn](https://img.shields.io/badge/Seaborn-visualization-4C72B0)
![Status](https://img.shields.io/badge/status-complete-1DB954)

An end-to-end exploratory data analysis (EDA) of **114,000 Spotify tracks across many genres**. The project explores how audio features such as danceability, energy, valence and tempo behave, how they differ between genres, and which of them relate to track popularity.

> **Goal in one line:** understand what Spotify tracks "sound like" in numbers, and what separates popular tracks from the rest.

---

## 📑 Table of Contents
1. [Project Overview](#-project-overview)
2. [Questions Explored](#-questions-explored)
3. [Dataset](#-dataset)
4. [Repository Structure](#-repository-structure)
5. [Methodology](#-methodology)
6. [Key Findings](#-key-findings)
7. [Visualizations](#-visualizations)
8. [Limitations](#-limitations)
9. [Future Work](#-future-work)
10. [How to Run](#-how-to-run)
11. [Tech Stack](#-tech-stack)
12. [Author](#-author)

---

## 🎯 Project Overview

Streaming platforms describe every track with numeric audio features. This project uses those features to answer practical questions for playlist curators, artists and analysts: what does a typical track look like, how do genres differ, and what (if anything) goes with higher popularity?

**What this repository contains**
- A documented Jupyter Notebook covering data cleaning and EDA
- Exported charts in the `figures/` folder
- A written summary of the findings in this README

---

## ❓ Questions Explored

1. How are the main audio features distributed across all tracks?
2. How do genres differ in energy, danceability, valence, tempo and acousticness?
3. Which audio features are most strongly related to each other?
4. Which features, if any, relate to track popularity?
5. Are there outliers or data-quality issues (for example zero-length tracks or odd tempo values)?
6. Do explicit tracks, track length or musical mode (major/minor) relate to popularity?

---

## 📦 Dataset

- **File:** `<!-- TODO: exact file name, e.g. dataset.csv -->`
- **Size:** about 114,000 tracks <!-- TODO: confirm exact rows × columns from df.shape -->
- **Scope:** tracks grouped by genre
- **Source:** <!-- TODO: add the dataset link (e.g. Kaggle) and its licence -->

### Data dictionary

<!-- TODO: verify these column names against df.columns and delete any that your file does not have. -->

| Group | Column | Description |
|---|---|---|
| Identity | `track_id` | Unique Spotify track identifier |
| | `artists` | Artist name(s) |
| | `album_name` | Album the track belongs to |
| | `track_name` | Title of the track |
| | `track_genre` | Genre label |
| Popularity and size | `popularity` | Popularity score from 0 to 100 |
| | `duration_ms` | Track length in milliseconds |
| | `explicit` | Whether the track has explicit lyrics |
| Audio features | `danceability` | How suitable a track is for dancing (0–1) |
| | `energy` | Perceived intensity and activity (0–1) |
| | `valence` | Musical positiveness: sad to happy (0–1) |
| | `acousticness` | Confidence that the track is acoustic (0–1) |
| | `instrumentalness` | Likelihood the track has no vocals (0–1) |
| | `liveness` | Presence of a live audience (0–1) |
| | `speechiness` | Presence of spoken words (0–1) |
| | `loudness` | Overall loudness in dB |
| | `tempo` | Estimated tempo in BPM |
| | `key` | Musical key (0–11, pitch class) |
| | `mode` | Major (1) or minor (0) |
| | `time_signature` | Estimated beats per bar |

---

## 🗂 Repository Structure

<!-- TODO: adjust this tree so it matches your real folders and file names. -->
```text
spotify-eda/
│
├── data/
│   └── dataset.csv                # raw Spotify tracks data
│
├── notebooks/
│   └── spotify_eda.ipynb          # full EDA notebook
│
├── figures/                       # exported charts
│   └── ...
│
├── requirements.txt
└── README.md
```

---

## 🧭 Methodology

```mermaid
flowchart LR
    A[Load data] --> B[Inspect and clean]
    B --> C[Univariate analysis]
    C --> D[Bivariate analysis]
    D --> E[Genre comparison]
    E --> F[Insights and summary]
```

### 1. Data inspection and cleaning
- Checked shape, data types, missing values and duplicate tracks
- Removed or flagged invalid values (for example zero-length tracks or tempo of 0)
- Dropped unused index or identifier columns where needed
- Converted `duration_ms` to minutes for easier reading

### 2. Univariate analysis
- Histograms and box plots for each numeric audio feature
- Count plots for categorical fields such as genre, explicit and mode
- Looked at skewness, spread and outliers

### 3. Bivariate analysis
- Correlation heatmap of the audio features
- Scatter plots of the strongest feature pairs
- Popularity compared against each audio feature

### 4. Genre analysis
- Average audio profile per genre
- Top and bottom genres for energy, danceability, valence and popularity

---

## ⭐ Key Findings

> 🔧 **Replace this block with your own top 4–6 findings, using the exact numbers from your notebook.** Use this format so it reads well on GitHub:

| # | Finding | Evidence |
|---|---|---|
| 1 | _e.g. Energy and acousticness move in opposite directions_ | _correlation value from your heatmap_ |
| 2 | _e.g. Danceability and valence are positively related_ | _correlation value_ |
| 3 | _e.g. Popularity is weakly related to any single audio feature_ | _highest correlation with popularity_ |
| 4 | _e.g. Genres differ strongly in energy and tempo_ | _top and bottom genres with values_ |
| 5 | _e.g. A large share of tracks have very low popularity_ | _share of tracks under a threshold_ |

---

## 📊 Visualizations

<!-- TODO: replace the paths with your real image files, then remove this comment. -->

| Distribution of popularity | Correlation heatmap |
|---|---|
| ![Popularity](figures/popularity_distribution.png) | ![Correlation](figures/correlation_heatmap.png) |

| Audio features by genre | Feature vs popularity |
|---|---|
| ![Genres](figures/genre_profile.png) | ![Popularity vs features](figures/popularity_vs_features.png) |

---

## ⚠️ Limitations

- Audio features are model-estimated by Spotify, so they are approximations, not ground truth.
- Popularity is a snapshot score that changes over time, so findings describe this dataset only.
- Genre labels are assigned by the dataset, and the same song can appear under several genres.
- EDA finds associations, not causes. A feature that goes with popularity does not make a track popular.

---

## 🔮 Future Work

- Add statistical tests (for example ANOVA across genres) to back up visual differences
- Build a simple popularity prediction model and check which features matter
- Cluster tracks by audio profile to discover sub-genres
- Build an interactive dashboard (Plotly or Streamlit)
- Extend the work to a second Spotify tracks dataset, analysed separately and not merged with this one

---

## ▶️ How to Run

**1. Clone the repository**
```bash
git clone https://github.com/Akash22-11/spotify-eda.git
cd spotify-eda
```

**2. Create a virtual environment (recommended)**
```bash
python -m venv venv
# Windows
venv\Scripts\activate
# macOS / Linux
source venv/bin/activate
```

**3. Install dependencies**
```bash
pip install -r requirements.txt
```
If you do not have a `requirements.txt` yet, create one with:
```text
pandas
numpy
matplotlib
seaborn
scipy
jupyter
```

**4. Launch the notebook**
```bash
jupyter notebook notebooks/spotify_eda.ipynb
```
Run all cells from top to bottom. Make sure the dataset file is in the `data/` folder, or update the file path in the first cell.

---

## 🛠 Tech Stack

| Area | Tools |
|---|---|
| Language | Python |
| Data handling | pandas, NumPy |
| Visualization | Matplotlib, Seaborn |
| Statistics | SciPy |
| Environment | Jupyter Notebook |

---

## 👤 Author

**Akash**
GitHub: [@Akash22-11](https://github.com/Akash22-11)
<!-- TODO: add LinkedIn / email if you want them public -->

---

## 📄 License

<!-- TODO: add a LICENSE file (MIT is a common choice for student projects) and keep the line below. -->
This project is licensed under the MIT License. See the `LICENSE` file for details.

---

⭐ If you found this project useful, consider giving it a star.
