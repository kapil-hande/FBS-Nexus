-- 36) Book_Name and Price of books not returned for more than 30 days.

SELECT B.Book_Name,B.Price
FROM Book B
JOIN Issue I ON B.Book_No=I.Book_No
WHERE I.Actual_Return_Date IS NULL
AND DATEDIFF(CURDATE(),I.Issue_Date) > 30;