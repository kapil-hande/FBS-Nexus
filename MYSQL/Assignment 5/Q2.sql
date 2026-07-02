-- 2) List the issue details for books that are not returned yet.

SELECT *
FROM Issue
WHERE Actual_Return_Date IS NULL;