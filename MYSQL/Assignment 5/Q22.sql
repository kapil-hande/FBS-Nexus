-- 22) Display Member_ID, Book_No and count of same book issued.

SELECT Member_ID, Book_No, COUNT(*) AS Count_Issued
FROM Issue
GROUP BY Member_ID, Book_No
ORDER BY Count_Issued DESC;