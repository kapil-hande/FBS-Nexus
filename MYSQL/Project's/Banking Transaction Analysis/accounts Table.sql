create table accounts(
account_id int primary key,
customer_id int,
account_type varchar(30),
branch_name varchar(100),
opening_balance decimal(12,2),
foreign key (customer_id) references customers(customer_id)
);