-- 29) Member ID, Member Name and maximum books issued.

SELECT M.Member_ID,
       M.Member_Name,
       COUNT(*) AS Max_Books
FROM Member M
JOIN Issue I
ON M.Member_ID=I.Member_ID
GROUP BY M.Member_ID,M.Member_Name
ORDER BY Max_Books DESC;