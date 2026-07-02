-- 28) Book_No, Book_Name and Issue_Date of Database books issued in December.

SELECT B.Book_No, B.Book_Name, I.Issue_Date
FROM Book B
JOIN Issue I
ON B.Book_No=I.Book_No
WHERE B.Category='Database'
AND MONTH(I.Issue_Date)=12;