CREATE TABLE Fare(
    fare_id INT PRIMARY KEY,
    flight_id INT,
    class_type VARCHAR(20),
    price DECIMAL(10,2),
    FOREIGN KEY(flight_id)
    REFERENCES Flight(flight_id)
);

desc Fare;

INSERT INTO Fare VALUES
(1,1,'Economy',5500),
(2,2,'Business',8500),
(3,3,'Economy',4800),
(4,4,'First Class',12000),
(5,5,'Economy',5200),
(6,6,'Business',9000),
(7,7,'Economy',6200),
(8,8,'First Class',13000),
(9,9,'Business',9500),
(10,10,'Economy',6900);

table Fare;