-- 30) Book details issued by Richa Sharma.

SELECT B.Book_No,B.Book_Name,I.Issue_Date,I.Return_Date
FROM Book B
JOIN Issue I ON B.Book_No=I.Book_No
JOIN Member M ON M.Member_ID=I.Member_ID
WHERE M.Member_Name='Richa Sharma';