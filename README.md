# 🚀 Customer Intelligence AI  
### AI-Powered Customer Analytics & Decision Intelligence Platform

![Python](https://img.shields.io/badge/Python-3.10-blue)
![Streamlit](https://img.shields.io/badge/Streamlit-Dashboard-red)
![SQL](https://img.shields.io/badge/SQL-Analytics-green)
![Pandas](https://img.shields.io/badge/Pandas-Data%20Processing-purple)
![License](https://img.shields.io/badge/License-MIT-yellow)
![Status](https://img.shields.io/badge/Project-Active-success)

---

## 🌐 Live Application

👉 https://customer-intelligence-ai-mg.streamlit.app/

---

## 🧠 Overview

Customer Intelligence AI is an **AI-powered analytics platform** that transforms raw retail customer data into actionable business insights.

The system simulates a real-world data analytics workflow used in organizations, combining:

- Data preprocessing
- SQL-based business analytics
- AI-driven insight generation
- Interactive dashboards

It acts as a **decision intelligence system** that helps businesses understand customer behavior, revenue patterns, and performance metrics.

---

# 🏗️ System Architecture

```text
                +--------------------------+
                |   Raw Dataset (CSV)      |
                +------------+-------------+
                             |
                             v
                +--------------------------+
                | Data Cleaning Engine     |
                | Missing values handling  |
                | Column normalization     |
                +------------+-------------+
                             |
                             v
                +--------------------------+
                | Feature Engineering      |
                | Age groups               |
                | Behavioral metrics       |
                +------------+-------------+
                             |
                             v
                +--------------------------+
                | SQLite Database          |
                | Structured storage       |
                +------------+-------------+
                             |
                             v
                +--------------------------+
                | SQL Analytics Engine     |
                | KPI generation           |
                | Segmentation             |
                +------------+-------------+
                             |
                             v
                +--------------------------+
                | AI Insight Engine        |
                | Business explanations    |
                +------------+-------------+
                             |
                             v
                +--------------------------+

Dataset
  ↓
Data Cleaning
  ↓
Feature Engineering
  ↓
Database Storage
  ↓
SQL Analysis
  ↓
AI Insight Generation
  ↓
Interactive Dashboard

📊 Key Features
🔹 End-to-End Analytics Pipeline

Raw data → processed → insights → dashboard

Simulates real enterprise workflow

🔹 Data Cleaning & Preparation

Missing value handling

Column normalization

Data transformation

🔹 Feature Engineering

Age-based segmentation

Behavioral classification

Purchase pattern analysis

🔹 SQL-Based Business Insights

Revenue analysis

Customer segmentation

Product performance

Subscription impact

Discount analysis
🔹 AI Insight Generation

Automatically generates business explanations such as:

Subscribers contribute higher revenue and average spend,
indicating stronger long-term customer value.
🔹 Interactive Dashboard

Includes:

KPI cards

Revenue analysis charts

Customer segmentation visuals

Product insights

Dynamic filtering

🔹 Anomaly Detection (Basic)

Statistical pattern observation

Outlier identification (data-driven insights)

📈 Example Insights

Subscribers generate higher revenue

Loyal customers drive business growth

Discount-heavy products may reduce margins

Age groups show distinct purchase behavior

Shipping methods impact spending patterns

🖥️ Dashboard Screenshots
Example:
assets/dashboard_kpi.png
assets/dashboard_segments.png
assets/dashboard_products.png
⚙️ Technology Stack
Backend & Processing

Python

Pandas

NumPy

Database

SQLite

SQL

Visualization

Streamlit

Plotly / Matplotlib

AI Layer

Rule-based insight engine

📁 Project Structure:
customer-intelligence-ai/
│
├── app/                  # Streamlit dashboard
├── src/                  # Data processing & AI logic
├── data/                 # Raw & processed data
├── sql/                  # SQL queries
├── notebooks/            # Jupyter analysis
├── reports/              # Output reports
├── assets/               # Screenshots
├── requirements.txt
└── README.md

🚀 Installation
Clone Repository
git clone https://github.com/Madhur0203/customer-intelligence-ai.git
cd customer-intelligence-ai
Setup Environment
python -m venv venv
venv\Scripts\activate
pip install -r requirements.txt
Run Pipeline
python src/run_pipeline.py
Generate Insights
python src/ai_insights.py
Run Dashboard
streamlit run app/streamlit_app.py
🌐 Deployment

Deployed on:

Streamlit Community Cloud

Live URL:

👉 https://customer-intelligence-ai-mg.streamlit.app/

🚀 Future Roadmap

Natural language query ("Ask your data")

Advanced anomaly detection (ML models)

Real-time data pipeline

Cloud integration (AWS / Snowflake)

Predictive analytics

LLM-powered insights

👨‍💻 Author

Madhur Gattani
MS Information Systems
Pace University

📜 License

This project is licensed under the MIT License.

⭐ Support

If you found this useful:

⭐ Star the repo

🍴 Fork it

📢 Share it
                | Streamlit Dashboard      |
                | Charts + KPIs + Filters  |
                +--------------------------+
