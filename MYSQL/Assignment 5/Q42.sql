-- 42) Number of books issued to lifetime members.

SELECT COUNT(*)
FROM Issue I
JOIN Member M
ON I.Member_ID=M.Member_ID
WHERE M.Member_Type='Lifetime';