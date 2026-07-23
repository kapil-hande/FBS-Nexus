create table transactions(
transaction_id int primary key,
account_id int,
transaction_date timestamp,
transaction_type varchar(20),
amount decimal(12,2),
foreign key(account_id) references accounts(account_id)
);