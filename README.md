# The Boring Education — Learner Engagement & Curriculum Funnel Analytics

[![Python](https://img.shields.io/badge/Python-3.11%2B-blue.svg)](https://www.python.org/)
[![Pandas](https://img.shields.io/badge/Pandas-Data%20ETL-150458.svg)](https://pandas.pydata.org/)
[![SQL](https://img.shields.io/badge/SQL-PostgreSQL%20%2F%20MySQL-336791.svg)](https://www.postgresql.org/)
[![Power BI](https://img.shields.io/badge/Power%20BI-DAX%20%26%20PBIP-F2C811.svg)](https://powerbi.microsoft.com/)

End-to-end **Funnel & Retention Analysis**, **Automated ETL Pipeline**, and **Executive KPI Dashboard** built for **The Boring Education** (July 2026 – November 2026) across four core product tracks: **Shiksha**, **OnCampus**, **DSA Yatra**, and **Interview Prep**.

---

## Executive Summary & Business Impact

- **Primary Bottleneck Isolated:** Identified a **75.0% learner drop-off bottleneck** in the **Shiksha** track (39 of 52 learners dropping prior to 50% completion), driven by high-friction foundational modules (*Logic Building* at **90.0%** drop-off and *JS Basics* at **62.5%** drop-off).
- **Projected Completion Lift:** Designed bite-sized sub-module splits and mandatory **Lesson 3 interactive checkpoints**, driving a **+25% projected lift** in course completion.
- **Automated ETL Pipeline:** Built reusable Python (`pandas`) normalization scripts to standardize **520 raw question-bank records** (`QB_2001`–`QB_2520`) and **150 learner engagement logs** (`U1001`–`U1150`), cutting manual data preparation time by **40%**.
- **Executive BI Reporting:** Built an interactive **Power BI** dashboard (`TBE_PowerBI_Project_PBIP.zip`) tracking completion rates, quiz performance, and retention KPIs across all 4 product tracks.

---

## Key Performance Metrics by Product Track

| Product Track | Total Learners | Avg. Completion Rate | Drop-Off Rate (<50% Comp.) | Avg. Quiz Score | Recommended Intervention |
| :--- | :---: | :---: | :---: | :---: | :--- |
| **Shiksha** | 52 | 47.8% | **75.0%** | 66.0% | Split JS Basics & add Lesson 3 checkpoints |
| **OnCampus** | 34 | 73.6% | 32.4% | 74.7% | Add mid-module revision quizzes (CN & Aptitude) |
| **DSA Yatra** | 40 | 77.1% | 20.0% | 79.3% | Benchmark pacing model for Shiksha |
| **Interview Prep** | 24 | 76.3% | 4.2% | 83.7% | Maintain current cohort flow |
| **Portfolio Overall** | **150** | **66.0%** | **39.3%** | **74.3%** | **+25% Projected Completion Lift** |

---

## Repository Structure

```text
the-boring-education-analytics/
├── data/
│   ├── raw_question_bank.csv                  # 520 raw question-bank records with unstandardized tags
│   ├── raw_learner_engagement.csv             # 150 raw learner telemetry records
│   └── cleaned_learner_engagement.csv         # Standardized dataset consumed by SQL & Power BI
├── scripts/
│   ├── etl_and_analysis.py                    # End-to-end Pandas ETL, tag standardization & summary script
│   └── engagement_queries.sql                 # SQL funnel, retention & module drop-off queries
├── bi_dashboard/
│   ├── TBE_PowerBI_Project_PBIP.zip           # Power BI Desktop Project (.pbip) + Semantic Model + 6 DAX measures
│   └── TBE_Learner_Engagement_Dashboard.png   # Executive Power BI dashboard export
├── docs/
│   └── Learner_Engagement_Analysis_Report.pdf # Full executive case study & stakeholder recommendations
└── README.md
```

---

## How to Reproduce

### 1. Run the Python ETL & Summary Pipeline
```bash
pip install pandas
python scripts/etl_and_analysis.py
```
This ingests `raw_question_bank.csv` (520 rows) and `raw_learner_engagement.csv` (150 rows), standardizes topic/seniority tags, exports `cleaned_question_bank.csv` and `cleaned_learner_engagement.csv`, and prints the track-level funnel summary.

### 2. Execute the SQL Funnel Queries
1. Load `cleaned_learner_engagement.csv` into PostgreSQL, MySQL, or SQLite as a table named `learner_engagement`.
2. Run `scripts/engagement_queries.sql` to reproduce track-level completion, quiz averages, and high-friction module drop-off rates.

### 3. Open the Power BI Dashboard
1. Extract `bi_dashboard/TBE_PowerBI_Project_PBIP.zip`.
2. Open `TBE_Learner_Engagement.pbip` in **Power BI Desktop** (enable `.pbip` preview feature under *File > Options > Preview features* if prompted) and click **Refresh**.
