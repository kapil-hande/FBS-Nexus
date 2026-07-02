-- 31) Members who issued Database books.

SELECT DISTINCT M.*
FROM Member M
JOIN Issue I ON M.Member_ID=I.Member_ID
JOIN Book B ON B.Book_No=I.Book_No
WHERE B.Category='Database';
