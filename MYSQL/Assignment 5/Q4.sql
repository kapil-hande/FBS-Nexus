-- 4) List all issue details having books issued for more than 30 days.

SELECT *
FROM Issue
WHERE DATEDIFF(CURDATE(), Issue_Date) > 30;