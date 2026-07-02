-- 48) Members who issued books of author Loni in December.

SELECT DISTINCT M.*
FROM Member M
JOIN Issue I ON M.Member_ID=I.Member_ID
JOIN Book B ON B.Book_No=I.Book_No
WHERE B.Author='Loni'
AND MONTH(I.Issue_Date)=12;