
import sqlite3
import pandas as pd
from pathlib import Path

def load_csv_to_sqlite(csv_path: str | Path, db_path: str | Path, table_name: str = 'customer_behavior') -> None:
    df = pd.read_csv(csv_path)
    Path(db_path).parent.mkdir(parents=True, exist_ok=True)
    conn = sqlite3.connect(db_path)
    df.to_sql(table_name, conn, if_exists='replace', index=False)
    conn.close()

if __name__ == '__main__':
    base = Path(__file__).resolve().parents[1]
    csv_path = base / 'data' / 'processed' / 'customer_shopping_behavior_cleaned.csv'
    db_path = base / 'data' / 'processed' / 'customer_intelligence.db'
    load_csv_to_sqlite(csv_path, db_path)
    print(f'SQLite database created at: {db_path}')
