-- 46) Members who have not returned books yet.

SELECT DISTINCT M.*
FROM Member M
JOIN Issue I ON M.Member_ID=I.Member_ID
WHERE I.Actual_Return_Date IS NULL;