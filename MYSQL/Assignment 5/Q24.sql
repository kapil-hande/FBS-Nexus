-- 24) List book numbers not issued to any member.

SELECT Book_No
FROM Book
WHERE Book_No NOT IN
(
SELECT Book_No
FROM Issue
);