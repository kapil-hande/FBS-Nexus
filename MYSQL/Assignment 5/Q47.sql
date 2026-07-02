-- 47) Members who joined on same date as Garima.

SELECT *
FROM Member
WHERE Join_Date=
(
SELECT Join_Date
FROM Member
WHERE Member_Name='Garima'
);