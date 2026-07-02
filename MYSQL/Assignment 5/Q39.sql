-- 39) Details of highest 3 priced books.

SELECT *
FROM Book
ORDER BY Price DESC
LIMIT 3;