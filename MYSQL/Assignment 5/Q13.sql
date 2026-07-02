-- 13) Display count of books issued to Member 101.

SELECT COUNT(*) AS Total_Books
FROM Issue
WHERE Member_ID=101;