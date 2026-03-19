-- overall_kpis
SELECT 
  COUNT(*) AS total_customers,
  ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
  ROUND(AVG(purchase_amount_usd),2) AS avg_order_value,
  ROUND(AVG(review_rating),2) AS avg_rating,
  SUM(is_subscriber) AS subscribers
FROM customer_behavior;

-- revenue_by_gender
SELECT gender, ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
       ROUND(AVG(purchase_amount_usd),2) AS avg_order_value
FROM customer_behavior
GROUP BY gender
ORDER BY total_revenue DESC;

-- revenue_by_age_group
SELECT age_group, ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
       COUNT(*) AS orders,
       ROUND(AVG(estimated_annual_spend),2) AS avg_est_annual_spend
FROM customer_behavior
GROUP BY age_group
ORDER BY total_revenue DESC;

-- top_categories
SELECT category, ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
       COUNT(*) AS orders, ROUND(AVG(review_rating),2) AS avg_rating
FROM customer_behavior
GROUP BY category
ORDER BY total_revenue DESC;

-- top_products_by_rating
SELECT item_purchased, category, ROUND(AVG(review_rating),2) AS avg_rating,
       COUNT(*) AS purchases
FROM customer_behavior
GROUP BY item_purchased, category
HAVING COUNT(*) >= 20
ORDER BY avg_rating DESC, purchases DESC
LIMIT 10;

-- subscription_impact
SELECT subscription_status,
       COUNT(*) AS customers,
       ROUND(AVG(purchase_amount_usd),2) AS avg_order_value,
       ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
       ROUND(AVG(estimated_annual_spend),2) AS avg_est_annual_spend
FROM customer_behavior
GROUP BY subscription_status;

-- shipping_value_analysis
SELECT shipping_type,
       COUNT(*) AS orders,
       ROUND(AVG(purchase_amount_usd),2) AS avg_order_value,
       ROUND(SUM(purchase_amount_usd),2) AS total_revenue
FROM customer_behavior
GROUP BY shipping_type
ORDER BY avg_order_value DESC;

-- high_revenue_low_rating
SELECT item_purchased, category,
       ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
       ROUND(AVG(review_rating),2) AS avg_rating,
       COUNT(*) AS orders
FROM customer_behavior
GROUP BY item_purchased, category
HAVING total_revenue > (
  SELECT AVG(product_revenue) FROM (
    SELECT SUM(purchase_amount_usd) AS product_revenue
    FROM customer_behavior
    GROUP BY item_purchased
  )
)
AND avg_rating < 3.8
ORDER BY total_revenue DESC;

-- discount_sensitivity
SELECT category,
       ROUND(100.0 * AVG(discount_flag),2) AS discount_rate_pct,
       ROUND(AVG(CASE WHEN discount_flag = 1 THEN purchase_amount_usd END),2) AS avg_discounted_order,
       ROUND(AVG(CASE WHEN discount_flag = 0 THEN purchase_amount_usd END),2) AS avg_non_discounted_order
FROM customer_behavior
GROUP BY category
ORDER BY discount_rate_pct DESC;

-- state_opportunity
SELECT location,
       ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
       ROUND(AVG(review_rating),2) AS avg_rating,
       COUNT(*) AS orders
FROM customer_behavior
GROUP BY location
HAVING COUNT(*) >= 50
ORDER BY total_revenue DESC, avg_rating ASC
LIMIT 15;

-- segment_distribution
SELECT customer_segment, COUNT(*) AS customers,
       ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
       ROUND(AVG(estimated_annual_spend),2) AS avg_est_annual_spend
FROM customer_behavior
GROUP BY customer_segment
ORDER BY 
  CASE customer_segment
    WHEN 'New' THEN 1
    WHEN 'Returning' THEN 2
    WHEN 'Loyal' THEN 3
    WHEN 'VIP' THEN 4
  END;

-- seasonal_performance
SELECT season, category,
       ROUND(SUM(purchase_amount_usd),2) AS total_revenue,
       ROUND(AVG(review_rating),2) AS avg_rating
FROM customer_behavior
GROUP BY season, category
ORDER BY season, total_revenue DESC;