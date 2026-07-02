-- 51) Lifetime members who joined during 2006 and issued only one book.

SELECT M.*
FROM Member M
JOIN Issue I ON M.Member_ID=I.Member_ID
WHERE M.Member_Type='Lifetime'
AND YEAR(M.Join_Date)=2006
GROUP BY M.Member_ID
HAVING COUNT(*)=1;