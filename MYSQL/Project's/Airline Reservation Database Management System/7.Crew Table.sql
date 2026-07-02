CREATE TABLE Crew(
    crew_id INT PRIMARY KEY,
    crew_name VARCHAR(50),
    designation VARCHAR(30),
    phone VARCHAR(10) 
);

desc Crew;

INSERT INTO Crew VALUES
(1,'Rajesh Kumar','Pilot','9876500001'),
(2,'Suresh Patil','Co-Pilot','9876500002'),
(3,'Priya Sharma','Air Hostess','9876500003'),
(4,'Anita Singh','Air Hostess','9876500004'),
(5,'Ravi Gupta','Pilot','9876500005'),
(6,'Neha Jain','Air Hostess','9876500006'),
(7,'Karan Mehta','Co-Pilot','9876500007'),
(8,'Pooja Verma','Air Hostess','9876500008'),
(9,'Vikas Patil','Pilot','9876500009'),
(10,'Sneha Rao','Air Hostess','9876500010');

table Crew;