CREATE TABLE Payment(
    payment_id INT PRIMARY KEY,
    booking_id INT,
    amount DECIMAL(10,2),
    payment_method VARCHAR(20),
    payment_status VARCHAR(20),
    FOREIGN KEY(booking_id)
    REFERENCES Booking(booking_id)
);

desc Payment;

INSERT INTO Payment VALUES
(1,1,5500,'UPI','Paid'),
(2,2,6500,'Credit Card','Paid'),
(3,3,4800,'Debit Card','Pending'),
(4,4,7000,'UPI','Paid'),
(5,5,5200,'Net Banking','Failed'),
(6,6,4300,'UPI','Paid'),
(7,7,6200,'Credit Card','Paid'),
(8,8,7500,'Debit Card','Pending'),
(9,9,5800,'UPI','Paid'),
(10,10,6900,'Net Banking','Paid');

table Payment;