-- Total export value per month (INR)
SELECT
    substr("DATE", 1, 7) AS year_month,  -- 2025-10
    SUM("TOTAL VALUE_INR") AS total_value_inr
FROM trade_data
GROUP BY year_month
ORDER BY year_month;
