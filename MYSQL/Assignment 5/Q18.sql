-- 18) List categories and count of books.

SELECT Category, COUNT(*) AS Total_Books
FROM Book
GROUP BY Category;