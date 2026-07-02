-- 6) List books belonging to Science, Database, Fiction, Management.

SELECT *
FROM Book
WHERE Category IN ('Science','Database','Fiction','Management');