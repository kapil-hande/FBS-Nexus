CREATE TABLE Flight(
    flight_id INT PRIMARY KEY,
    flight_no VARCHAR(20),
    source_airport INT,
    destination_airport INT,
    departure_time DATETIME,
    arrival_time DATETIME,
    aircraft_id INT,
    FOREIGN KEY(source_airport)
    REFERENCES Airport(airport_id),
    FOREIGN KEY(destination_airport)
    REFERENCES Airport(airport_id),
    FOREIGN KEY(aircraft_id)
    REFERENCES Aircraft(aircraft_id)
);

desc Flight;

INSERT INTO Flight VALUES
(1,'AI101',1,2,'2026-06-21 08:00:00','2026-06-21 10:00:00',1),
(2,'AI102',2,3,'2026-06-21 09:00:00','2026-06-21 11:30:00',2),
(3,'AI103',3,4,'2026-06-21 12:00:00','2026-06-21 14:00:00',3),
(4,'AI104',4,5,'2026-06-21 13:00:00','2026-06-21 15:30:00',4),
(5,'AI105',5,6,'2026-06-21 16:00:00','2026-06-21 17:30:00',5),
(6,'AI106',6,7,'2026-06-21 18:00:00','2026-06-21 19:30:00',6),
(7,'AI107',7,8,'2026-06-21 20:00:00','2026-06-21 22:00:00',7),
(8,'AI108',8,9,'2026-06-22 08:00:00','2026-06-22 10:00:00',8),
(9,'AI109',9,10,'2026-06-22 12:00:00','2026-06-22 14:00:00',9),
(10,'AI110',10,1,'2026-06-22 16:00:00','2026-06-22 18:00:00',10);

table Flight;

