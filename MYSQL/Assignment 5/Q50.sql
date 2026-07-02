-- 50) Members who issued books costing more than 300 and authored by Scott Urman.

SELECT DISTINCT M.Member_Name
FROM Member M
JOIN Issue I ON M.Member_ID=I.Member_ID
JOIN Book B ON B.Book_No=I.Book_No
WHERE B.Price > 300
AND B.Author='Scott Urman';