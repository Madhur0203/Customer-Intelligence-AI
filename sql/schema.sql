
DROP TABLE IF EXISTS customer_behavior;

CREATE TABLE customer_behavior (
    customer_id INTEGER,
    age INTEGER,
    gender TEXT,
    item_purchased TEXT,
    category TEXT,
    purchase_amount_usd REAL,
    location TEXT,
    size TEXT,
    color TEXT,
    season TEXT,
    review_rating REAL,
    subscription_status TEXT,
    shipping_type TEXT,
    discount_applied TEXT,
    previous_purchases INTEGER,
    payment_method TEXT,
    purchase_frequency TEXT,
    purchase_frequency_days INTEGER,
    age_group TEXT,
    is_subscriber INTEGER,
    discount_flag INTEGER,
    promo_flag INTEGER,
    estimated_annual_spend REAL,
    rating_band TEXT,
    customer_segment TEXT,
    discount_dependency TEXT
);
