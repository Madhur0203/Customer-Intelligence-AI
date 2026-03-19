
import sqlite3
import pandas as pd
from pathlib import Path

def run_query(db_path: str | Path, sql: str) -> pd.DataFrame:
    conn = sqlite3.connect(db_path)
    df = pd.read_sql_query(sql, conn)
    conn.close()
    return df

def generate_rule_based_insight(df: pd.DataFrame, title: str) -> str:
    if df.empty:
        return f'{title}: no rows returned.'
    preview = df.head(5).to_dict(orient='records')

    first = df.iloc[0].to_dict()
    bullets = [f'Insight for {title}:']
    for key, value in first.items():
        bullets.append(f'- {key}: {value}')

    if 'total_revenue' in df.columns:
        top = df.iloc[0]
        label_cols = [c for c in df.columns if c not in {'total_revenue', 'avg_order_value', 'avg_rating', 'orders'}]
        label = ', '.join(f"{col}={top[col]}" for col in label_cols[:2]) if label_cols else 'top segment'
        bullets.append(f'- Highest revenue segment: {label} with ${top["total_revenue"]:,.2f}.')

    if 'avg_rating' in df.columns:
        low = df.loc[df['avg_rating'].astype(float).idxmin()].to_dict()
        label_cols = [c for c in df.columns if c != 'avg_rating']
        label = ', '.join(f"{col}={low[col]}" for col in label_cols[:2]) if label_cols else 'segment'
        bullets.append(f'- Lowest rating signal appears in {label} at {float(low["avg_rating"]):.2f}.')

    bullets.append('- Recommendation: compare the top and weakest segments before making pricing or retention changes.')
    return '\n'.join(bullets)

def save_insight_report(db_path: str | Path, out_file: str | Path) -> None:
    queries = {
        'Revenue by category': """
            SELECT category, ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
                   ROUND(AVG(review_rating),2) AS avg_rating, COUNT(*) AS orders
            FROM customer_behavior
            GROUP BY category
            ORDER BY total_revenue DESC
        """,
        'Subscription impact': """
            SELECT subscription_status, ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
                   ROUND(AVG(estimated_annual_spend),2) AS avg_est_annual_spend
            FROM customer_behavior
            GROUP BY subscription_status
            ORDER BY total_revenue DESC
        """,
    }

    lines = ['# AI Insight Report', '']
    for title, sql in queries.items():
        df = run_query(db_path, sql)
        lines.append(f'## {title}')
        lines.append(generate_rule_based_insight(df, title))
        lines.append('')

    Path(out_file).write_text('\n'.join(lines), encoding='utf-8')

if __name__ == '__main__':
    base = Path(__file__).resolve().parents[1]
    db_path = base / 'data' / 'processed' / 'customer_intelligence.db'
    out_file = base / 'reports' / 'ai_insight_report.md'
    save_insight_report(db_path, out_file)
    print(f'Insight report written to: {out_file}')
