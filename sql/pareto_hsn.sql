-- Top 10 HS codes by total value
SELECT
    "HS CODE",
    SUM("TOTAL VALUE_INR") AS total_value_inr
FROM trade_data
GROUP BY "HS CODE"
ORDER BY total_value_inr DESC
LIMIT 10;
