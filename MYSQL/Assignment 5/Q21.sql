-- 21) Display members who issued more than 2 books.

SELECT Member_ID, COUNT(*) AS Total_Books
FROM Issue
GROUP BY Member_ID
HAVING COUNT(*) > 2;