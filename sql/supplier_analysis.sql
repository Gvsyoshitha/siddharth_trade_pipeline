-- Top 10 suppliers by total value
SELECT
    "IEC" AS supplier,
    SUM("TOTAL VALUE_INR") AS total_value_inr
FROM trade_data
GROUP BY supplier
ORDER BY total_value_inr DESC
LIMIT 10;
