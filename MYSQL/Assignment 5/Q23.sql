-- 23) Display month and number of books issued each month.

SELECT MONTH(Issue_Date) AS Month_No,
       COUNT(*) AS Books_Issued
FROM Issue
GROUP BY MONTH(Issue_Date)
ORDER BY Books_Issued DESC;