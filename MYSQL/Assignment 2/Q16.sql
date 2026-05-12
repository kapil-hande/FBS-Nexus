CREATE TABLE BOOKS(
Book_No INT PRIMARY KEY,
Book_Name VARCHAR(30) NOT NULL,
Author_Name VARCHAR(30),
Cost DECIMAL(10,2),
Category VARCHAR(20),
CHECK (Category IN ('System','Fiction','Database','RDBMS','Others','Science'))
);