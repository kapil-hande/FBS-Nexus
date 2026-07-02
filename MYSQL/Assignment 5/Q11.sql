-- 11) List Lib_Issue_ID, Issue_Date, Return_Date and number of days book was issued.

SELECT Lib_Issue_ID,
       Issue_Date,
       Return_Date,
       DATEDIFF(Return_Date, Issue_Date) AS Days_Issued
FROM Issue;