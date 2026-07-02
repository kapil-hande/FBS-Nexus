-- 10) List books containing word SQL in book name.

SELECT *
FROM Book
WHERE Book_Name LIKE '%SQL%';