-- 34) Members who have not issued any book.

SELECT *
FROM Member
WHERE Member_ID NOT IN
(
SELECT Member_ID
FROM Issue
);