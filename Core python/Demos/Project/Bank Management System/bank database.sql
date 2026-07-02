CREATE DATABASE bankdb;

USE bankdb;

CREATE TABLE accounts(
    acc_no INT PRIMARY KEY AUTO_INCREMENT,
    name VARCHAR(100),
    age INT,
    mobile VARCHAR(15),
    balance FLOAT
);

CREATE TABLE transactions(
    t_id INT PRIMARY KEY AUTO_INCREMENT,
    acc_no INT,
    type VARCHAR(20),
    amount FLOAT,
    date_time DATETIME DEFAULT CURRENT_TIMESTAMP
);