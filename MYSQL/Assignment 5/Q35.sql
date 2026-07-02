-- 35) Members who issued same book as Garima.

SELECT DISTINCT M.Member_Name
FROM Member M
JOIN Issue I ON M.Member_ID=I.Member_ID
WHERE I.Book_No IN
(
SELECT I2.Book_No
FROM Issue I2
JOIN Member M2
ON M2.Member_ID=I2.Member_ID
WHERE M2.Member_Name='Garima'
);