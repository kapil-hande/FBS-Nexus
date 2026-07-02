-- 43) Member types and count of members.

SELECT Member_Type, COUNT(*) AS Total
FROM Member
GROUP BY Member_Type;