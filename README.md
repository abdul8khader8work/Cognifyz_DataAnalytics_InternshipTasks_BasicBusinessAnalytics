# Zomato Restaurant Data Analysis - Cognifyz Data Analyst Internship

**Excel + Python end-to-end analysis of 9,500+ restaurants across cuisines, cities, ratings, and pricing.**

![Python](https://img.shields.io/badge/Python-3.10+-blue?logo=python)
![Pandas](https://img.shields.io/badge/Pandas-2.0+-150458?logo=pandas)
![Excel](https://img.shields.io/badge/Excel-Power%20Query%20%7C%20Pivot%20Tables-217346?logo=microsoft-excel)
![Seaborn](https://img.shields.io/badge/Seaborn-0.12+-4C72B0)
![Scikit-learn](https://img.shields.io/badge/Scikit--learn-1.3+-F7931E?logo=scikit-learn)
![Status](https://img.shields.io/badge/Status-Completed%20-checkmark)

---

## Table of Contents

- [Project Overview](#-project-overview)
- [Methodology](#-methodology)
- [Tasks Completed](#-tasks-completed)
- [Key Findings](#-key-findings)
- [Technical Skills](#-technical-skills-demonstrated)
- [Project Structure](#-project-structure)
- [Installation & Usage](#-installation--usage)
- [Results & Outputs](#-results--outputs)
- [Challenges & Solutions](#-challenges--solutions)
- [Future Improvements](#-future-improvements)
- [Acknowledgments](#-acknowledgments)
- [Contact](#-contact--links)

---

## Project Overview

**Dataset:** Zomato restaurant data (9,551 rows x 22 columns)  
**Source:** Cognifyz Data Analyst Internship program  
**Scope:** Restaurants across India, UAE, UK, USA, and other countries - heavily concentrated in Delhi NCR (about 82% of records)

**Business Questions:**
- Which cuisines dominate the market?
- Where are restaurants clustered geographically?
- Do chains perform differently from independents?
- How do price range, delivery, and table booking interact?
- What drives ratings - and what's just noise?

**My Goal:** Build a portfolio piece that shows I can take messy real-world data, clean it rigorously in both Excel and Python, and extract insights a business would actually act on.

---

## Methodology

### Excel Approach (Quick Exploration & Stakeholder-Friendly)
- **Power Query** for initial cleaning: split comma-separated cuisines, handle nulls, standardize text
- **Pivot Tables** for rapid aggregation - cuisine counts, city distributions, price-range breakdowns
- **Advanced formulas** (COUNTIFS, AVERAGEIFS, TEXTJOIN) for conditional metrics without code
- **Data Model** relationships between dimension tables (City, Cuisine, Price Range) and fact table
- **Conditional formatting** to flag outliers (0 ratings, extreme vote counts)

> Why Excel? Stakeholders can open it, slice it, and trust it. No environment setup required.

### Python Approach (Scalability & Advanced Analytics)
- **Pandas** for reproducible cleaning pipelines - split/explode cuisines, filter 0-ratings, standardize service flags
- **Seaborn/Matplotlib** for publication-ready charts (300 DPI, consistent styling)
- **SciPy** for chi-square tests on service availability vs. price range
- **Geospatial** scatter + KDE density maps for Delhi NCR clusters
- **Scikit-learn** preprocessing for future clustering/ML work
- **NLTK** tokenization for cuisine combo normalization (alphabetical sort -> dedupe)

> Why Python? The dataset is too large for comfortable Excel pivots on cuisine combos. Python handles 90+ unique cuisine combinations, statistical testing, and map visualizations without crashing.

---

## Tasks Completed

| # | Task | Technique | Key Insight |
|---|------|-----------|-------------|
| 1 | **Top 3 Cuisines** | Split -> Explode -> Count | North Indian (3,960), Chinese (2,735), Fast Food (1,986) - North Indian alone is 41% of all cuisine mentions |
| 2 | **Cuisine Coverage %** | Unique restaurant mask per cuisine | 41.5% of restaurants serve North Indian, 28.6% Chinese, 20.8% Fast Food - overlaps mean sum > 100% |
| 3 | **Top City by Volume** | Value counts | New Delhi: 5,473 restaurants (57.3%). Dataset is basically a Delhi NCR study |
| 4 | **Avg Rating by City** | Groupby + filter (rating > 0) + min sample | London 4.54 (n=20), Gurgaon 3.33 (n=890) - small samples inflate averages |
| 5 | **Highest Reliable Avg Rating** | Min 30 restaurants filter | Gurgaon leads at 3.33 among cities with real volume |
| 6 | **Price Range Distribution** | Histogram + bar chart | Heavy skew: Range 1 = 46.5%, Range 2 = 32.6%, Range 3 = 14.7%, Range 4 = 6.1% |
| 7 | **Price Range %** | Normalized value counts | Confirms pyramid - budget dominates |
| 8 | **Online Delivery Adoption** | Value counts | Only 25.7% offer delivery - surprisingly low for 2024 |
| 9 | **Rating: Delivery vs. No Delivery** | Box plot + groupby | Non-delivery avg 3.47 vs delivery 3.38. Established places don't need apps |
| 10 | **Rating Distribution** | Binned histogram (5 bins) | 55.5% sit in "Average" (2.5-3.5). Only 2.8% hit "Excellent" (4.5+) |
| 11 | **Votes Analysis** | Mean/median + log-scale viz | Mean 157, median 31 - massive right skew. Rated places avg 202 votes; unrated ~1 |
| 12 | **Cuisine Combinations** | Alphabetical sort -> dedupe -> count | Top combo: North Indian solo (936). Top hybrid: Chinese + North Indian (616) |
| 13 | **Combo Ratings (min 10)** | Groupby + filter + sort | Modern Indian 4.34, Indian 4.25 lead. Fast Food + Raw Meats bottom at 2.99 |
| 14 | **Restaurant Map** | Scatter + color by rating/price | 9,052 geocoded. 7,393 in Delhi NCR zoom - clear metro-corridor clustering |
| 15 | **Cluster Analysis** | KDE + locality groupby | Connaught Place (122), Cyber Hub highest rated (3.86), Khan Market priciest (2.70) |
| 16 | **Chain Identification** | Exact name match >1 outlet | 734 chains, 2,839 outlets. Cafe Coffee Day (83), Domino's (79), Subway (63) |
| 17 | **Chain vs. Independent** | Groupby chain flag + stats | Chains: 3.34 / 215 votes. Independents: 3.49 / 196 votes. Chains trade rating for volume |
| 18 | **Price vs. Delivery/Booking** | Crosstab + chi-square | Delivery peaks at mid-range (41% at Range 2). Booking climbs monotonically (0% -> 47%) |
| 19 | **Service Likelihood by Price** | Correlation + monotonicity check | Booking r=0.50 (strong). Delivery r=0.08 (weak, non-monotonic). Different business models |
| 20 | **Geospatial + Service Overlay** | Multi-layer maps | Delivery dense in mid-range corridors; booking clusters in premium hubs (Cyber Hub, Khan Market) |

> Visualizations for each task live in `/images/` - e.g., `![Task 1](images/task_01_top_cuisines.png)`

---

## Key Findings

- **Delhi NCR is the story** - 82% of data lives here. Any "national" insight is really a Delhi insight
- **North Indian isn't just popular - it's the backbone** - appears in 41% of restaurants, anchors most hybrids
- **Chains sacrifice ratings for scale** - KFC (2.91), Pizza Hut Delivery (2.81) drag down chain average. Premium chains (Chili's 4.58, Barbeque Nation 4.35) prove it doesn't have to be that way
- **Delivery != Quality** - mid-range places (Range 2) drive delivery adoption. Premium places (Range 4) don't bother - they fill seats via reservations
- **Location = Price = Rating** - Cyber Hub, Khan Market, Hauz Khas Village form a premium triangle: high price (2.7+), high rating (3.8+), high booking adoption (45%+)
- **"0" rating = unrated, not terrible** - filtering this out changed every city average. Almost made Gurgaon look worse than it is

---

## Technical Skills Demonstrated

| Category | Tools & Techniques |
|----------|-------------------|
| **Data Cleaning** | Power Query (split, pivot, unpivot), Pandas (explode, melt, regex clean), null/zero handling, dtype optimization |
| **Statistical Analysis** | Chi-square independence tests, correlation (Pearson/point-biserial), sample-size-aware aggregation, outlier detection (IQR/z-score) |
| **Visualization** | Seaborn (bar, box, KDE, heatmap), Matplotlib (custom annotations, subplots), geospatial scatter + density maps |
| **Geospatial** | Coordinate filtering, bounding-box zoom, 2D histogram/KDE clustering, locality-level aggregation |
| **NLP / Text** | Cuisine tokenization, combo normalization (sort + join), fuzzy chain detection (exact + manual review) |
| **Business Intelligence** | KPI design (coverage %, reliable averages), cohort comparison (chain vs. indie), actionable insight framing |

---

## Project Structure

```text
Cognifyz_DataAnalytics_InternshipTasks_BasicBusinessAnalytics/
|
├── data/
│   └── Dataset.csv                 # Raw Zomato dataset (9,551 rows)
│
├── excel/
│   ├── 01_Data_Cleaning.xlsx       # Power Query steps, cleaned tables
│   ├── 02_Pivot_Analysis.xlsx      # All pivot tables + slicers
│   ├── 03_Dashboard.xlsx           # Interactive dashboard with charts
│   └── Data_Model_Diagram.png      # Star schema screenshot
│
├── python/
│   ├── 01_environment_setup.py     # Imports, config, folder creation
│   ├── 02_data_loading.py          # CSV load, dtype check, initial audit
│   ├── 03_cleaning_pipeline.py     # Reusable cleaning functions
│   ├── 04_task_01_to_20.py         # All 20 tasks in sequence
│   ├── 05_geospatial_analysis.py   # Maps, KDE, locality stats
│   ├── 06_chain_analysis.py        # Chain detection + rating comparison
│   ├── 07_statistical_tests.py     # Chi-square, correlations
│   └── utils/
│       ├── plotting.py             # Consistent chart styling
│       └── helpers.py              # Shared functions (split_explode, pct_format)
│
├── analysis_results/               # Auto-generated by scripts
│   ├── task_01_top_cuisines.csv
│   ├── task_01_top_cuisines.png
│   ├── task_02_top_cuisines_pct.csv
│   ├── ...
│   └── task_21_price_service_likelihood.png
│
├── images/                         # README-ready visualizations (copied from analysis_results)
│   ├── task_01_top_cuisines.png
│   ├── task_03_city_distribution.png
│   ├── task_13_restaurant_map.png
│   ├── task_14_cluster_analysis.png
│   ├── task_15_chain_identification.png
│   └── task_16_price_vs_services.png
│
├── requirements.txt                # Python dependencies
├── README.md                       # This file
└── LICENSE                         # MIT
```

---

## Installation & Usage

### Prerequisites
- Python 3.10+
- Microsoft Excel 2016+ (for .xlsx files with Power Query)
- Git

### Quick Start (Python)

```bash
# Clone the repo
git clone https://github.com/abdul8khader8work/Cognifyz_DataAnalytics_InternshipTasks_BasicBusinessAnalytics.git
cd Cognifyz_DataAnalytics_InternshipTasks_BasicBusinessAnalytics

# Create virtual environment
python -m venv venv
source venv/bin/activate  # Windows: venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt

# Run full analysis (generates analysis_results/ + images/)
python python/04_task_01_to_20.py
```

### Reproduce Excel Work
1. Open `excel/01_Data_Cleaning.xlsx` -> **Data** -> **Queries & Connections** -> refresh to see Power Query steps
2. Open `excel/02_Pivot_Analysis.xlsx` -> pivot tables are on separate sheets, connected to cleaned data
3. Open `excel/03_Dashboard.xlsx` -> slicers filter all charts simultaneously

### requirements.txt
```text
pandas>=2.0
numpy>=1.24
matplotlib>=3.7
seaborn>=0.12
scipy>=1.10
scikit-learn>=1.3
openpyxl>=3.1
```

---

## Results & Outputs

**All CSVs & PNGs** -> `analysis_results/` (20+ files per task)  
**README Images** -> `images/` (16 curated charts)

### Sample Outputs

**Task 1 - Top Cuisines**
![Task 1](images/task_01_top_cuisines.png)

**Task 13 - Restaurant Map (Delhi NCR Zoom)**
![Task 13](images/task_13_restaurant_map.png)

**Task 16 - Price vs. Services**
![Task 16](images/task_16_price_vs_services.png)

**Task 17 - Chain Ratings Comparison**
| Type | Avg Rating | Avg Votes | Count |
|------|-----------|-----------|-------|
| Chains | 3.34 | 215 | 2,374 |
| Non-Chains | 3.49 | 196 | 5,029 |

---

## Challenges & Solutions

> **Challenge 1: "0" ratings looked like bad data.**  
> At first my city averages were dragged down. Then I realized - Zomato uses 0 for "not rated yet," not "zero stars." Filtering `rating > 0` fixed every downstream metric. Always check what your zeros mean.

> **Challenge 2: Cuisine combos like "Chinese, North Indian" vs "North Indian, Chinese" counted separately.**  
> Wrote a normalizer: split on comma -> strip whitespace -> sort alphabetically -> join. "Chinese, North Indian" and "North Indian, Chinese" now both become "Chinese, North Indian." 90 unique combos collapsed to 60 real ones.

> **Challenge 3: Chain detection by exact name missed "Giani" vs "Giani's".**  
> Exact matching gave 734 chains. Manual review of top 50 caught 5 more mergeable pairs. Fuzzy matching (Levenshtein) would help but adds false positives - kept it simple, documented the limitation.

> **Challenge 4: Global map was useless - 82% of points in one tiny rectangle.**  
> Built a Delhi NCR bounding-box zoom (28.4-28.9 deg N, 76.8-77.4 deg E). That's where the patterns live. Don't force a world map when your data is local.

---

## Future Improvements

- **Predictive modeling** - regress rating on cuisine, price, location, chain flag, service offerings
- **Customer segmentation** - cluster restaurants by (cuisine mix, price, rating, votes) for targeted marketing
- **Time-series** - if order/timestamp data existed, analyze peak hours, seasonal trends
- **NLP on reviews** - sentiment analysis on review text (not in current dataset)
- **Interactive dashboard** - Plotly Dash or Streamlit for stakeholder exploration
- **Automated data quality report** - Great Expectations suite for pipeline monitoring

---

## Acknowledgments

- **Cognifyz Technologies** - for the internship opportunity, mentorship, and real-world dataset
- **Zomato** - data source (used under educational fair use)
- **Open-source community** - Pandas, Seaborn, Scikit-learn, and every maintainer who makes this stack possible

---

## Contact & Links

**Abdul Khader** - Data Analyst Intern  
[[LinkedIn][https://www.linkedin.com/in/syed-abdul-khader-087026361?utm_source=share_via&utm_content=profile&utm_medium=member_android  ]
syedabdulkhader190@gmail.com  
[GitHub Portfolio](https://github.com/abdul8khader8work)  
[Tableau Public](https://public.tableau.com/app/abdul8khader8work) *(coming soon)*

---

*Built during Cognifyz Data Analyst Internship (Aug 2026). All code, outputs, and insights are my own work unless credited otherwise.*
