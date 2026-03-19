
from pathlib import Path
from data_prep import clean_customer_data
from load_to_sqlite import load_csv_to_sqlite
from ai_insights import save_insight_report

if __name__ == '__main__':
    base = Path(__file__).resolve().parents[1]
    input_csv = base / 'data' / 'raw' / 'customer_shopping_behavior.csv'
    clean_csv = base / 'data' / 'processed' / 'customer_shopping_behavior_cleaned.csv'
    db_path = base / 'data' / 'processed' / 'customer_intelligence.db'
    report_path = base / 'reports' / 'ai_insight_report.md'

    clean_customer_data(input_csv, clean_csv)
    load_csv_to_sqlite(clean_csv, db_path)
    save_insight_report(db_path, report_path)

    print('Pipeline completed successfully.')
