-- 26) Member ID with highest and lowest number of books issued.

SELECT Member_ID, COUNT(*) AS Total
FROM Issue
GROUP BY Member_ID
ORDER BY Total DESC;