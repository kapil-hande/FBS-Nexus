-- 37) Authors and book names where author has written more than one book.

SELECT Author, Book_Name
FROM Book
WHERE Author IN
(
SELECT Author
FROM Book
GROUP BY Author
HAVING COUNT(*) > 1
);