
import pandas as pd
import numpy as np
from pathlib import Path

FREQ_MAP = {
    'Weekly': 7,
    'Bi-Weekly': 14,
    'Fortnightly': 14,
    'Monthly': 30,
    'Every 3 Months': 90,
    'Quarterly': 90,
    'Annually': 365,
}

def clean_customer_data(input_csv: str | Path, output_csv: str | Path) -> pd.DataFrame:
    df = pd.read_csv(input_csv)
    df.columns = [
        c.lower().replace(' ', '_').replace('(', '').replace(')', '').replace('/', '_').replace('__', '_')
        for c in df.columns
    ]
    df = df.rename(columns={'frequency_of_purchases': 'purchase_frequency'})

    df['review_rating'] = df.groupby('category')['review_rating'].transform(
        lambda s: s.fillna(s.median())
    )

    df['purchase_frequency_days'] = df['purchase_frequency'].map(FREQ_MAP)
    df['age_group'] = pd.qcut(df['age'], 4, labels=['Young Adult', 'Adult', 'Middle-Aged', 'Senior'])
    df['is_subscriber'] = (df['subscription_status'].str.lower() == 'yes').astype(int)
    df['discount_flag'] = (df['discount_applied'].str.lower() == 'yes').astype(int)
    df['promo_flag'] = (df['promo_code_used'].str.lower() == 'yes').astype(int)
    df['estimated_annual_spend'] = (365 / df['purchase_frequency_days']) * df['purchase_amount_usd']
    df['rating_band'] = pd.cut(
        df['review_rating'],
        bins=[0, 2.99, 3.99, 4.49, 5],
        labels=['Low', 'Medium', 'High', 'Excellent'],
        include_lowest=True
    )
    df['customer_segment'] = pd.cut(
        df['previous_purchases'],
        bins=[-1, 1, 10, 25, 100],
        labels=['New', 'Returning', 'Loyal', 'VIP']
    )
    df['discount_dependency'] = np.where(
        (df['discount_flag'] == 1) & (df['purchase_amount_usd'] >= df['purchase_amount_usd'].median()),
        'High Value Discount User',
        np.where(df['discount_flag'] == 1, 'Discount User', 'Non-Discount User')
    )

    if 'promo_code_used' in df.columns:
        df = df.drop(columns=['promo_code_used'])

    Path(output_csv).parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(output_csv, index=False)
    return df


if __name__ == '__main__':
    base = Path(__file__).resolve().parents[1]
    input_csv = base / 'data' / 'raw' / 'customer_shopping_behavior.csv'
    output_csv = base / 'data' / 'processed' / 'customer_shopping_behavior_cleaned.csv'
    clean_customer_data(input_csv, output_csv)
    print(f'Cleaned dataset written to: {output_csv}')
