# 🚀 Customer Intelligence AI  
### End-to-End Retail Analytics Platform with SQL, Python, Streamlit & AI Insights

---

## 🧠 Overview

Customer Intelligence AI is a production-style data analytics project that demonstrates how raw business data can be transformed into actionable insights using modern analytics and AI techniques.

This project simulates a real-world analytics workflow used in companies, combining:

- Data Engineering (Python + SQL)
- Business Analytics (SQL queries)
- Visualization (Streamlit dashboard)
- AI-powered Insight Generation

It is designed to showcase full-stack data capabilities for roles such as Data Analyst, Business Analyst, Data Engineer, and AI/Analytics Engineer.

---

## 🎯 Business Problem

Organizations collect large volumes of customer and transaction data but struggle to:

- Extract meaningful insights quickly  
- Understand customer behavior patterns  
- Identify revenue drivers  
- Support data-driven decision-making  

This project solves these challenges by building a complete analytics pipeline that converts raw data into clear business insights and visual dashboards.

---

## 💡 Solution

Customer Intelligence AI provides:

- Structured data processing pipeline  
- SQL-driven business insights  
- Customer segmentation analysis  
- KPI-based reporting  
- AI-generated executive summaries  
- Interactive dashboard for decision-making  

---

## ⚙️ Tech Stack

### 🔹 Programming & Data Processing
- Python  
- Pandas  
- NumPy  

### 🔹 Database & Querying
- SQLite  
- SQL  

### 🔹 Visualization
- Streamlit  
- Plotly / Matplotlib  

### 🔹 AI Layer
- Rule-based + AI-style insight generator  

---
## 🏗️ System Architecture
            ┌────────────────────────────┐
            │   Raw Dataset (CSV File)   │
            └────────────┬───────────────┘
                         ↓
            ┌────────────────────────────┐
            │   Data Cleaning (Python)   │
            │   - Missing values         │
            │   - Formatting             │
            └────────────┬───────────────┘
                         ↓
            ┌────────────────────────────┐
            │ Feature Engineering        │
            │ - Age groups              │
            │ - Behavioral metrics      │
            └────────────┬───────────────┘
                         ↓
            ┌────────────────────────────┐
            │ SQLite Database            │
            │ (Structured storage)       │
            └────────────┬───────────────┘
                         ↓
            ┌────────────────────────────┐
            │ SQL Analysis Layer         │
            │ - Revenue insights         │
            │ - Segmentation             │
            └────────────┬───────────────┘
                         ↓
            ┌────────────────────────────┐
            │ AI Insight Engine          │
            │ - Business explanations    │
            └────────────┬───────────────┘
                         ↓
            ┌────────────────────────────┐
            │ Streamlit Dashboard        │
            │ - KPIs                    │
            │ - Charts                  │
            │ - Filters                 │
            └────────────────────────────┘


---

## 📊 Key Features

- End-to-end data pipeline  
- Automated data cleaning and preprocessing  
- Feature engineering for segmentation  
- SQL-based business analysis  
- Revenue and customer insights  
- AI-generated business recommendations  
- Interactive dashboard  
- Real-world analytics workflow simulation  

---

## 📈 Business Insights Generated

- Subscribers generate higher revenue and spending  
- Discount-driven products may impact profit margins  
- Customer age groups show different buying behaviors  
- Loyal customers significantly influence revenue  
- Shipping methods impact purchasing patterns  

---

## 🖥️ Dashboard Preview

### 📊 Revenue & KPI Overview
![Dashboard KPI](assets/dashboard_kpi.png)

### 📈 Customer Segmentation
![Segmentation](assets/dashboard_segmentation.png)

### 📊 Product Insights
![Products](assets/dashboard_products.png)

> 📌 Add your screenshots in the `assets/` folder after running the app.

---

## 🚀 How to Run Locally

1️⃣ Clone Repository

```bash
git clone https://github.com/YOUR_USERNAME/customer-intelligence-ai.git
cd customer-intelligence-ai

# ==============================
# 🚀 CUSTOMER INTELLIGENCE AI SETUP
# ==============================

# 1. Go to project folder
cd customer-intelligence-ai

# 2. Create virtual environment
python -m venv venv

# 3. Activate virtual environment
venv\Scripts\activate

# 4. Upgrade pip
python -m pip install --upgrade pip

# 5. Install dependencies
pip install -r requirements.txt

# 6. Run data pipeline (clean + load DB)
python src/run_pipeline.py

# 7. Generate AI insights
python src/ai_insights.py

# 8. Run dashboard
streamlit run app/streamlit_app.py

---

###🧠 Future Enhancements

Natural Language Query System (Ask your data)

Real-time streaming pipeline

Cloud database (Snowflake / AWS)

Machine learning predictions

LLM-based advanced analytics

User authentication system

💼 Resume / Interview Description

Built an end-to-end customer intelligence platform that processes retail data using Python, performs SQL-based analytics, generates AI-driven business insights, and visualizes results through an interactive dashboard.

👨‍💻 Author

Madhur Gattani
MS Information Systems – Pace University

📜 License

This project is licensed under the MIT License.

⭐ Support

If you found this project useful:

⭐ Star the repository

🍴 Fork the project

📢 Share with others
