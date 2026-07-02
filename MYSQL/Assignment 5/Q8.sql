-- 8) Modify price of book 103 to Rs 300 and category to RDBMS.

UPDATE Book
SET Price=300,
    Category='RDBMS'
WHERE Book_No=103;