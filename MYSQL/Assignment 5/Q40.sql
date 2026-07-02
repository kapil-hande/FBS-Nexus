-- 40) Total cost of books currently issued but not returned.

SELECT SUM(B.Price) AS Total_Cost
FROM Book B
JOIN Issue I ON B.Book_No=I.Book_No
WHERE I.Actual_Return_Date IS NULL;