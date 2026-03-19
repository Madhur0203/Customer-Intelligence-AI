# Customer Intelligence AI

Customer Intelligence AI is an end-to-end analytics project built from the uploaded `customer_shopping_behavior.csv` dataset. It follows a real analyst workflow:

1. clean and enrich the raw data in Python,
2. load the final dataset into SQL,
3. answer business questions with SQL queries,
4. generate executive-style insights,
5. explore the results in a dashboard app.

## Project Stack

- **Python**: pandas, NumPy
- **SQL**: SQLite
- **Dashboard**: Streamlit
- **AI-style Insights**: rule-based narrative generator ready to be upgraded to OpenAI or another LLM

## Dataset

- Source file used: `data/raw/customer_shopping_behavior.csv`
- Rows: **3,900**
- Original columns: **18**

## Project Structure

```text
customer-intelligence-ai/
├── app/
│   └── streamlit_app.py
├── data/
│   ├── raw/
│   │   └── customer_shopping_behavior.csv
│   └── processed/
│       ├── customer_shopping_behavior_cleaned.csv
│       └── customer_intelligence.db
├── notebooks/
│   └── customer_intelligence_analysis.ipynb
├── reports/
│   ├── executive_summary.md
│   ├── ai_insight_report.md
│   └── *.csv query outputs
├── sql/
│   ├── schema.sql
│   └── analysis_queries.sql
├── src/
│   ├── data_prep.py
│   ├── load_to_sqlite.py
│   ├── ai_insights.py
│   └── run_pipeline.py
├── README.md
├── requirements.txt
└── .gitignore
```

## Business Questions Answered

This project includes SQL queries for:

- overall KPI summary
- revenue by gender
- revenue by age group
- top categories by revenue
- top products by rating
- subscription impact
- shipping value analysis
- high-revenue but low-rating product watchlist
- discount sensitivity by category
- state/location opportunity analysis
- customer segment distribution
- seasonal performance by category

## Data Preparation Logic

The pipeline performs the following transformations:

- standardizes column names to SQL-friendly format
- fills missing `review_rating` values using the median rating within each category
- converts purchase frequency text into day-based numerical values
- creates `age_group`
- creates `customer_segment`
- creates subscriber, discount, and promo flags
- estimates annual spend based on purchase frequency and order value
- removes the redundant `promo_code_used` column after turning it into a flag

## Quick Start

### 1. Install dependencies

```bash
pip install -r requirements.txt
```

### 2. Re-run the full pipeline

```bash
cd src
python run_pipeline.py
```

### 3. Launch the dashboard

```bash
streamlit run app/streamlit_app.py
```

## Key Output Files

- `data/processed/customer_shopping_behavior_cleaned.csv` → final cleaned dataset
- `data/processed/customer_intelligence.db` → SQLite database
- `sql/analysis_queries.sql` → business SQL analysis
- `reports/executive_summary.md` → concise stakeholder summary
- `reports/ai_insight_report.md` → AI-style narrative findings

## Example Interview Pitch

> I built an end-to-end retail customer intelligence project using Python, SQL, and an AI-style insight layer. I cleaned raw customer shopping data, engineered business features, loaded the data into SQLite, wrote stakeholder-focused SQL queries, and built an interactive dashboard for exploration and decision support.

## Future Upgrades

- connect to PostgreSQL or Snowflake
- replace rule-based insights with GPT or another LLM
- add churn prediction
- add customer lifetime value modeling
- deploy the dashboard to Streamlit Cloud or Render
