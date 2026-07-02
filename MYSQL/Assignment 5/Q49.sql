-- 49) Authors whose books are least issued by lifetime members.

SELECT B.Author
FROM Book B
JOIN Issue I ON B.Book_No=I.Book_No
JOIN Member M ON M.Member_ID=I.Member_ID
WHERE M.Member_Type='Lifetime'
GROUP BY B.Author
ORDER BY COUNT(*) ASC
LIMIT 1;