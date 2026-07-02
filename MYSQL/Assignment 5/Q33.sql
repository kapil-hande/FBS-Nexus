-- 33) Issue details whose issue date is not within account date and return date.

SELECT *
FROM Issue
WHERE Issue_Date NOT BETWEEN Issue_Date AND Return_Date;