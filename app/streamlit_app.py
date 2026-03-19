
import sqlite3
import pandas as pd
import streamlit as st

st.set_page_config(page_title='Customer Intelligence AI', layout='wide')

DB_PATH = 'data/processed/customer_intelligence.db'

@st.cache_data
def load_data():
    conn = sqlite3.connect(DB_PATH)
    df = pd.read_sql_query('SELECT * FROM customer_behavior', conn)
    conn.close()
    return df

df = load_data()

st.title('Customer Intelligence AI')
st.caption('End-to-end retail analytics project built with Python, SQL, Streamlit, and an AI-style insight layer.')

col1, col2, col3, col4 = st.columns(4)
col1.metric('Total Revenue', f"${df['purchase_amount_usd'].sum():,.0f}")
col2.metric('Average Order Value', f"${df['purchase_amount_usd'].mean():.2f}")
col3.metric('Average Rating', f"{df['review_rating'].mean():.2f}")
col4.metric('Subscribers', int(df['is_subscriber'].sum()))

st.sidebar.header('Filters')
selected_category = st.sidebar.multiselect('Category', sorted(df['category'].unique()), default=sorted(df['category'].unique()))
selected_season = st.sidebar.multiselect('Season', sorted(df['season'].unique()), default=sorted(df['season'].unique()))
selected_gender = st.sidebar.multiselect('Gender', sorted(df['gender'].unique()), default=sorted(df['gender'].unique()))

filtered = df[
    df['category'].isin(selected_category) &
    df['season'].isin(selected_season) &
    df['gender'].isin(selected_gender)
]

st.subheader('Revenue by Category')
st.bar_chart(filtered.groupby('category')['purchase_amount_usd'].sum().sort_values(ascending=False))

st.subheader('Average Rating by Category')
st.bar_chart(filtered.groupby('category')['review_rating'].mean().sort_values(ascending=False))

st.subheader('Revenue by Location')
st.line_chart(filtered.groupby('location')['purchase_amount_usd'].sum().sort_values(ascending=False).head(15))

st.subheader('Filtered Data')
st.dataframe(filtered, use_container_width=True)

st.subheader('AI-style Executive Insight')
top_cat = filtered.groupby('category')['purchase_amount_usd'].sum().sort_values(ascending=False)
if not top_cat.empty:
    best_cat = top_cat.index[0]
    best_rev = top_cat.iloc[0]
    worst_rating_cat = filtered.groupby('category')['review_rating'].mean().sort_values().index[0]
    worst_rating = filtered.groupby('category')['review_rating'].mean().sort_values().iloc[0]
    st.info(
        f'The strongest revenue category in the current filter is {best_cat} with ${best_rev:,.2f} in sales. '
        f'The weakest satisfaction signal appears in {worst_rating_cat} with an average rating of {worst_rating:.2f}. '
        'This suggests a good optimization path is to protect high-revenue categories while improving customer experience in lower-rated ones.'
    )
