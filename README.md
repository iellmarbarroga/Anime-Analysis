# 🎌 MyAnimeList User Behavior & Anime Analysis

> An end-to-end data analytics project exploring anime preferences, user demographics, and watching behavior using live data from the MyAnimeList API (Jikan v4).

---

## 📌 Project Overview

This project analyzes **500 random MyAnimeList (MAL) users** and **984 top-ranked anime** to uncover patterns in:
- What anime are most popular and highly rated
- How age and gender influence anime preferences and watching behavior
- Which anime and characters are most favorited across different demographics
- Whether demographic differences in preference are statistically significant

---

## ❓ Research Questions

1. What does the score distribution of top-ranked anime look like?
2. Is popularity correlated with quality (score)?
3. Which genres dominate the top 984 anime?
4. How do anime preferences differ across age groups and genders?
5. Which anime and characters are truly universal — loved by everyone?
6. Does your age determine what era of anime you love?
7. Is genre preference significantly different between genders?
8. Do older users watch more anime than younger users?
9. Do males and females differ in watching behavior?

---

## 🗂️ Project Structure

```
ANIME ANALYSIS/
├── data/
│   ├── clean_data/                       # Clean and ready-for-analysis csv files
│   │   ├── clean_anime.csv
│   │   ├── clean_users.csv
│   │   ├── clean_fave_anime.csv
│   │   └── clean_fave_chars.csv
│   ├── anime_genres.csv
│   ├── user_profiles.csv
│   ├── user_favorites_anime.csv
│   ├── user_favorites_chars.csv
│   └── user_stats.csv
├── EDA/
│   ├── data_cleaning.ipynb
│   ├── EDA_anime.ipynb
│   ├── EDA_users.ipynb
│   └── EDA_favorites.ipynb
├── analysis/
│   ├── generational_analysis.ipynb
│   ├── gender_taste_gap.ipynb
│   ├── universal_anime_analysis.ipynb
│   └── user_stats_analysis.ipynb
├── notebooks/
│   ├── collect_users.ipynb                  # Random user collection via Jikan API
│   ├── collect_favorites.ipynb              # User favorites collection
│   └── quick_cleaning_and_genre.ipynb
│   └── users_stats.ipynb                   # Script to collect user statistics
├── scripts/
│   └── collect_top_1000_anime.py           # Script to collect top 1000 anime
└── README.md
```

---

## 🛠️ Tools & Stack

| Tool | Purpose |
|---|---|
| Python (Pandas, NumPy) | Data collection, cleaning, analysis |
| Matplotlib, Seaborn | Data visualization |
| SciPy | Statistical testing (ANOVA, t-test, chi-square, Tukey HSD) |
| Jikan REST API v4 | Live MyAnimeList data source |
| GitHub | Version control and portfolio hosting |

---

## 📦 Data Sources

**Jikan API v4** (`api.jikan.moe`) — unofficial MAL API, free, no authentication required.

| Dataset | Endpoint | Records |
|---|---|---|
| Top Anime | `/top/anime` | 984 anime |
| User Profiles | `/random/users` | 500 users |
| User Statistics | `/users/{username}/full` | 499 users |
| User Favorites Anime | `/users/{username}/favorites` | 2,436 entries |
| User Favorites Characters | `/users/{username}/favorites` | 2,669 entries |

---

## 🔍 Data Collection Notes

### Anime Collection
- Pulled from `/top/anime` endpoint across 40 pages (25 per page)
- Target was 1,000 anime — final result was **984** due to missing/null rank values
- Genres were returned as nested JSON and normalized into a separate lookup table (`anime_genres.csv`)

### User Collection
- Used `/random/users` endpoint to ensure a **random, unbiased sample**
- **Hit rate: ~10%** — only approximately 1 in 10 random MAL users had both `birthday` and `gender` filled in
- Required ~5,000 API attempts to collect 500 complete user profiles
- Duplicate prevention implemented using a username set — all 500 users are unique
- **26 users (5.2%) returned HTTP 404** during `mal_id` enrichment — accounts were likely deleted or made private after initial collection. Replaced with fresh random users to maintain sample size of 500

---

## ⚠️ Data Limitations

### User Demographics
- **Only ~10% of MAL users fill in birthday and gender** — the 500 users in this dataset skew toward users who completed their profiles
- **Gender distribution is heavily male** (363 Male / 129 Female / 7 Non-Binary), consistent with MAL's known demographic makeup
- **Only 1 user under 18 was found** — teenagers rarely fill in their birthday on social platforms. Entry was dropped
- **Age group distribution is dominated by 25-34 year olds (62%)** — likely users who grew up watching anime in the 2000s-2010s
- **Non-Binary sample is very small (7 users)** — insufficient for statistically meaningful analysis; excluded from statistical tests
- **45+ group is small (16 users)** — reduces statistical power for this group specifically

### Anime Dataset
- **Scores start at 7.9** — dataset represents the right tail of the full MAL score distribution. Findings reflect elite anime only
- **424 anime (43%) have no season/year data** — primarily movies, specials, and OVAs not tied to a seasonal broadcast schedule
- **105 anime have no English title** — filled with the original Japanese/romaji title

### Favorites Data
- Not all users have favorites — some users have empty favorites lists
- Favorites reflect deliberate user choice so they represent stronger preference signals than watch history alone
- **Fairy Tail** appears in universal favorites but does not rank in the top 984 by score (~7.6 MAL score) — included as a separate note

---

## 📊 Key Findings

### 🎬 Anime Analysis

**Score Distribution:**
- Scores follow a **right-skewed distribution** — most top anime cluster between 7.9-8.2
- Truly exceptional anime (9.0+) are rare outliers — only a handful achieve this
- The score floor of 7.9 reflects the dataset's elite nature (top 984 only)

**Score vs Popularity:**
- **Strong positive correlation** — the most popular anime also tend to be the highest rated
- Notable outliers exist: niche anime with small but passionate fanbases that score highly despite low mainstream popularity
- The best anime (9.0+) all fall within popularity rank 500

**Genre Landscape:**
- **Action dominates** at 350+ anime, followed by Drama (310) and Comedy (255)
- Horror and Ecchi are rare in the top 984 — the quality filter effect
- Average score differences across genres are minimal (all ~8.1-8.2) — genre alone does not determine quality

**Most Favorited Anime (overall):**

| Rank | Anime | User Favorites |
|---|---|---|
| 1 | Fullmetal Alchemist: Brotherhood | 58 |
| 2 | Steins;Gate | 54 |
| 3 | Death Note | 46 |
| 4 | One Piece | 46 |
| 5 | Hunter x Hunter (2011) | 42 |
| 6 | Code Geass: Hangyaku no Lelouch | 35 |
| 7 | Clannad: After Story | 31 |
| 8 | Shingeki no Kyojin | 30 |
| 9 | Tengen Toppa Gurren Lagann | 25 |
| 10 | Naruto: Shippuuden | 25 |

---

### 👤 User Demographics

**Age Group Distribution:**

| Age Group | Count | Percentage |
|---|---|---|
| 25-34 | 310 | 62.12% |
| 18-24 | 87 | 17.43% |
| 35-44 | 86 | 17.23% |
| 45+ | 16 | 3.21% |

**Gender Distribution:**

| Gender | Count | Percentage |
|---|---|---|
| Male | 363 | 72.75% |
| Female | 129 | 25.85% |
| Non-Binary | 7 | 1.40% |

**Age Group vs Gender:**

| Age Group | Female % | Male % | Non-Binary % |
|---|---|---|---|
| 18-24 | 16.09% | 82.76% | 1.15% |
| 25-34 | 28.39% | 69.68% | 1.94% |
| 35-44 | 23.26% | 76.74% | 0.00% |
| 45+ | 43.75% | 56.25% | 0.00% |

> Older age groups show more gender balance — the 45+ group is nearly equal at 56/44 Male/Female, while the 18-24 group is 83% Male. This suggests anime viewership becomes more gender-diverse with age.

---

### ❤️ Favorites Analysis

**Top 10 Most Favorited Characters (overall):**

| Rank | Character | Anime | Favorites |
|---|---|---|---|
| 1 | Lamperouge, Lelouch | Code Geass | 44 |
| 2 | Okabe, Rintarou | Steins;Gate | 27 |
| 3 | Monkey D., Luffy | One Piece | 26 |
| 4 | Yagami, Light | Death Note | 24 |
| 5 | Guts | Berserk | 23 |
| 6 | Roronoa, Zoro | One Piece | 22 |
| 7 | Lawliet, L | Death Note | 21 |
| 8 | Levi | Shingeki no Kyojin | 20 |
| 9 | Elric, Edward | FMA Brotherhood | 19 |
| 10 | Uzumaki, Naruto | Naruto | 17 |

**Top Anime by Age Group:**

| Age Group | #1 | #2 | #3 |
|---|---|---|---|
| 18-24 | Steins;Gate (14) | Hunter x Hunter (13) | Shingeki no Kyojin (13) |
| 25-34 | FMA Brotherhood (39) | Steins;Gate (35) | Death Note (29) |
| 35-44 | FMA Brotherhood (11) | Code Geass (9) | Death Note (9) |
| 45+ | Death Note (3) | Cowboy Bebop (2) | Monster (2) |

**Top Anime by Gender:**

| Rank | Male | Female |
|---|---|---|
| 1 | Steins;Gate (50) | Death Note (12) |
| 2 | FMA Brotherhood (46) | FMA Brotherhood (12) |
| 3 | One Piece (41) | Shingeki no Kyojin (9) |
| 4 | Death Note (33) | Ouran Koukou Host Club (9) |
| 5 | Hunter x Hunter (33) | Haikyuu!! (9) |

**Top Characters by Gender:**

| Rank | Male | Female |
|---|---|---|
| 1 | Lelouch (39) | L Lawliet (10) |
| 2 | Okabe Rintarou (27) | Tamaki Suou (6) |
| 3 | Monkey D. Luffy (23) | Levi (6) |
| 4 | Guts (22) | Edward Elric (6) |
| 5 | Light Yagami (20) | Itachi Uchiha (5) |

---

### 🔬 Statistical Analysis

#### 1. Generational Analysis — Anime Era Preference by Age Group

**Favorite anime era distribution by decade:**

| Decade | 18-24 | 25-34 | 35-44 | 45+ |
|---|---|---|---|---|
| 1965-1979 | 0.40% | 0.19% | 0.00% | 0.00% |
| 1980-1989 | 2.17% | 1.79% | 1.67% | 1.82% |
| 1990-1999 | 9.88% | 6.97% | 13.38% | 10.91% |
| 2000-2009 | 20.55% | 31.16% | **58.86%** | **41.82%** |
| 2010-2019 | **51.19%** | **52.27%** | 21.74% | 30.91% |
| 2020+ | 15.81% | 7.61% | 4.35% | 14.55% |

**ANOVA Test:** F=31.26, p<0.001 ✅ — Age groups prefer significantly different anime eras

**Tukey HSD Post-hoc:**

| Comparison | Mean Diff | p-value | Significant |
|---|---|---|---|
| 18-24 vs 25-34 | -1.22 yrs | 0.009 | ✅ |
| 18-24 vs 35-44 | -5.17 yrs | <0.001 | ✅ |
| 18-24 vs 45+ | -2.55 yrs | 0.083 | ❌ |
| 25-34 vs 35-44 | -3.96 yrs | <0.001 | ✅ |
| 25-34 vs 45+ | -1.33 yrs | 0.575 | ❌ |
| 35-44 vs 45+ | +2.63 yrs | 0.084 | ❌ |

> The 35-44 group shows the most distinct era preference — significantly different from both 18-24 and 25-34 groups, favoring anime that is on average 4-5 years older. The 45+ group shows no significant differences likely due to small sample size (n=16).

---

#### 2. Universal Anime Analysis

**10 anime appear in favorites across ALL age groups AND both genders:**

| Anime | Score | Year | Type | Members |
|---|---|---|---|---|
| Monster | 8.89 | 2004 | TV | 1,310,039 |
| Cowboy Bebop | 8.75 | 1998 | TV | 2,039,789 |
| Death Note | 8.62 | 2006 | TV | 4,260,354 |
| Yojouhan Shinwa Taikei | 8.55 | 2010 | TV | 491,631 |
| JoJo Part 4: Diamond wa Kudakenai | 8.50 | 2016 | TV | 1,253,274 |
| Naruto: Shippuuden | 8.29 | 2007 | TV | 2,724,015 |
| Fullmetal Alchemist (2003) | 8.12 | 2003 | TV | 1,550,436 |
| Black Lagoon | 8.03 | 2006 | TV | 1,102,337 |
| Bleach | 7.99 | 2004 | TV | 2,185,185 |
| Fairy Tail* | ~7.60 | 2009 | TV | — |

*Fairy Tail does not rank in the top 984 by score but appears universally in user favorites across all demographics.

> All 10 universal anime are TV format and aired between 1998-2016 — suggesting mature, long-form storytelling from anime's golden era transcends demographic boundaries.

---

#### 3. Gender Taste Gap — Chi-Square Test of Independence

**Chi-square Test:** χ²=54.10, dof=18, p<0.001 ✅ — Gender and genre preference are NOT independent

**Top genres where each gender deviates from expected:**

| Genre | Female Deviation | Male Deviation |
|---|---|---|
| Sci-Fi | -27.8 | **+27.8** ← largest gap |
| Supernatural | **+10.6** | -10.6 |
| Romance | +8.2 | -8.2 |
| Mystery | +7.8 | -7.8 |
| Action | -6.6 | +6.6 |
| Sports | +6.0 | -6.0 |
| Suspense | -5.2 | +5.2 |
| Boys Love | +4.5 | -4.5 |

> Sci-Fi is the most gendered genre — males over-index by 27.8 units, the largest gap of any genre. Surprisingly, Supernatural — not Romance — is the most female-leaning genre. Sports shows unexpectedly strong female preference driven by Haikyuu!! fans.

---

#### 4. User Statistics Deep Dive

**Descriptive statistics by age group:**

| Metric | 18-24 | 25-34 | 35-44 | 45+ |
|---|---|---|---|---|
| Days Watched (mean) | 80.24 | 97.08 | 73.53 | 61.69 |
| Days Watched (median) | 65.60 | 68.70 | 46.40 | 44.25 |
| Mean Score (mean) | 7.18 | 7.02 | 6.68 | 5.97 |
| Completed (median) | 197 | 176 | 88 | 69.5 |
| Rewatched (mean) | 9.24 | 14.18 | 16.71 | 19.50 |

**Descriptive statistics by gender:**

| Metric | Male | Female |
|---|---|---|
| Days Watched (mean) | 95.19 | 72.59 |
| Days Watched (median) | 72.75 | 39.80 |
| Mean Score (mean) | 6.92 | 6.99 |
| Completed (median) | 191.5 | 118.0 |

**Statistical Tests:**

| Test | Variables | Result |
|---|---|---|
| ANOVA | Days Watched by Age Group | p=0.095 ❌ |
| ANOVA | Mean Score by Age Group | p=0.207 ❌ |
| ANOVA | Rewatched by Age Group | p=0.749 ❌ |
| T-test | Days Watched by Gender | p=0.023 ✅ |
| T-test | Mean Score by Gender | p=0.781 ❌ |

> Only one finding was statistically confirmed — **male audience watch significantly more anime than female audience** (t=2.28, p=0.023). Age group differences in watching behavior and rating patterns were not statistically significant, likely due to high variance within groups caused by extreme outliers (some users with 1000+ completed anime).

---

### 💡 Key Insights

1. **FMA Brotherhood, Death Note, and One Piece are true generational classics** — they appear in the top favorites across ALL age groups and BOTH genders

2. **Anime era preference shifts significantly with age** — younger users (18-24) gravitate toward 2010s anime while the 35-44 group shows strong nostalgia for 2000s titles (59% of their favorites) — confirmed by ANOVA (F=31.26, p<0.001)

3. **Gender significantly influences genre preference** — Sci-Fi is the most gendered genre (males over-index by 27.8 units) while Supernatural is surprisingly the most female-leaning genre — confirmed by chi-square (χ²=54.10, p<0.001)

4. **Males watch significantly more anime than females** — 95 vs 72 mean days watched (t-test, p=0.023). However, both genders rate anime almost identically (p=0.781)

5. **Gender reveals the strongest taste differences** — female users favor bishonen characters and shoujo/sports anime, while male users lean toward action protagonists and mecha

6. **All 10 truly universal anime are TV format from 1998-2016** — long-form storytelling from anime's golden era transcends all demographic boundaries

7. **Older users rewatch more** — the 45+ group has the highest mean rewatches (19.5) vs 18-24 (9.24) suggesting nostalgia-driven behavior, though this was not statistically significant

8. **The 35-44 age group shows the sharpest behavioral shift** — significantly less watching time than younger groups, likely reflecting increased life responsibilities

---

## 🔄 Future Work

- **Non-parametric testing** (Kruskal-Wallis, Mann-Whitney U) for skewed watching behavior data — more robust to outliers than ANOVA/t-test
- **Larger 45+ sample** — current n=16 limits statistical power for this group
- **Anime recommendation patterns** — analyzing which anime are recommended together across demographics
- **Time series analysis** — how anime preferences shift over years using join date vs favorite anime era

---

## 🚀 How to Run

1. Clone the repository
2. Install dependencies:
```bash
pip install pandas numpy matplotlib seaborn scipy requests jupyterlab
```
3. Launch JupyterLab:
```bash
jupyter lab
```
4. Run notebooks in this order:
   - `EDA/data_cleaning.ipynb`
   - `EDA/EDA_anime.ipynb`
   - `EDA/EDA_users.ipynb`
   - `EDA/EDA_favorites.ipynb`
   - `analysis/generational_analysis.ipynb`
   - `analysis/universal_anime.ipynb`
   - `analysis/gender_taste_gap.ipynb`
   - `analysis/user_statistics.ipynb`

> **Note:** Raw data collection notebooks do not need to be re-run — all data is already saved in the `data/` folder.

---

## 👤 Author

**Iellmar Barroga**
Data Management Associate → Aspiring Data Analyst
IQVIA Solutions Operations Center Philippines
