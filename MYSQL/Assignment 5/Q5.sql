-- 5) List books having price between 500 and 750 and category Database.

SELECT *
FROM Book
WHERE Price BETWEEN 500 AND 750
AND Category='Database';