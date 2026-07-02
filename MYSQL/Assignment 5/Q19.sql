-- 19) Display Book_No and number of times issued.

SELECT Book_No, COUNT(*) AS Times_Issued
FROM Issue
GROUP BY Book_No
ORDER BY Times_Issued DESC;