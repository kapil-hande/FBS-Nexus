-- 25) Members existing in member table and issued at least one book.

SELECT DISTINCT M.*
FROM Member M
JOIN Issue I
ON M.Member_ID = I.Member_ID;