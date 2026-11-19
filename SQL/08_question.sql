-- 1581. Customer Who Visited but Did Not Make Any Transactions



SELECT v.customer_id,
COUNT(*) AS count_no_trans
FROM Visits AS v
LEFT JOIN Transactions AS t
    ON t.visit_id = v.visit_id
    WHERE t.visit_id IS NULL
GROUP BY customer_id
ORDER BY count_no_trans DESC;
