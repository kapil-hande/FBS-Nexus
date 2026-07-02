CREATE TABLE Itinerary(
    itinerary_id INT PRIMARY KEY,
    passenger_id INT,
    flight_id INT,
    travel_date DATE,
    FOREIGN KEY(passenger_id)
    REFERENCES Passenger(passenger_id),
    FOREIGN KEY(flight_id)
    REFERENCES Flight(flight_id)
);

desc Itinerary;

INSERT INTO Itinerary VALUES
(1,1,1,'2026-06-21'),
(2,2,2,'2026-06-21'),
(3,3,3,'2026-06-21'),
(4,4,4,'2026-06-21'),
(5,5,5,'2026-06-21'),
(6,6,6,'2026-06-21'),
(7,7,7,'2026-06-21'),
(8,8,8,'2026-06-22'),
(9,9,9,'2026-06-22'),
(10,10,10,'2026-06-22');

table Itinerary;