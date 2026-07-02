CREATE TABLE Booking(
    booking_id INT PRIMARY KEY,
    booking_date DATE,
    seat_no VARCHAR(10),
    booking_status VARCHAR(20),
    passenger_id INT,
    flight_id INT,
    FOREIGN KEY(passenger_id)
    REFERENCES Passenger(passenger_id),
    FOREIGN KEY(flight_id)
    REFERENCES Flight(flight_id)
);

desc Booking;

INSERT INTO Booking VALUES
(1,'2026-06-20','A1','Confirmed',1,1),
(2,'2026-06-20','B2','Confirmed',2,2),
(3,'2026-06-20','C3','Pending',3,3),
(4,'2026-06-20','D4','Confirmed',4,4),
(5,'2026-06-20','E5','Cancelled',5,5),
(6,'2026-06-20','F6','Confirmed',6,6),
(7,'2026-06-20','G7','Confirmed',7,7),
(8,'2026-06-20','H8','Pending',8,8),
(9,'2026-06-20','I9','Confirmed',9,9),
(10,'2026-06-20','J10','Confirmed',10,10);

table Booking;