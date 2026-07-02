-- 38) Member ID and Name of people who issued highest and lowest books.

SELECT M.Member_ID,M.Member_Name,COUNT(*) AS Total
FROM Member M
JOIN Issue I ON M.Member_ID=I.Member_ID
GROUP BY M.Member_ID,M.Member_Name;