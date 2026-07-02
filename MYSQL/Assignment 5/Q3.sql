-- 3) Update all blank return dates with 31-Dec-2006 excluding 7005 and 7006.

UPDATE Issue
SET Return_Date='2006-12-31'
WHERE Return_Date IS NULL
AND Lib_Issue_ID NOT IN (7005,7006);