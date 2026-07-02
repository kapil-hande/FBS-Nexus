-- 27) Books issued in December and July (without arithmetic/logical operators).

SELECT *
FROM Issue
WHERE MONTHNAME(Issue_Date) IN ('December','July');