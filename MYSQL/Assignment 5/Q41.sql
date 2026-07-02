-- 41) Book issued maximum number of times.

SELECT Book_No, COUNT(*) AS Total
FROM Issue
GROUP BY Book_No
ORDER BY Total DESC
LIMIT 1;