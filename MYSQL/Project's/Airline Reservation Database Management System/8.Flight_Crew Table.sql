CREATE TABLE Flight_Crew(
    flight_id INT,
    crew_id INT,
    PRIMARY KEY(flight_id, crew_id),
    FOREIGN KEY(flight_id)
    REFERENCES Flight(flight_id),
    FOREIGN KEY(crew_id)
    REFERENCES Crew(crew_id)
);

desc Flight_Crew;

INSERT INTO Flight_Crew VALUES
(1,1),
(1,3),
(2,2),
(2,4),
(3,5),
(4,6),
(5,7),
(6,8),
(7,9),
(8,10);

table Flight_Crew;

