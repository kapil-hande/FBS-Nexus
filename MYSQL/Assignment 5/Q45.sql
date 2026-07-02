-- 45) Members with member type who issued books during December.

SELECT DISTINCT M.Member_Name,M.Member_Type
FROM Member M
JOIN Issue I ON M.Member_ID=I.Member_ID
WHERE MONTH(I.Issue_Date)=12;