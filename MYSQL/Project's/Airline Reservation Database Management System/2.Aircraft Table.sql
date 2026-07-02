CREATE TABLE Aircraft(
    aircraft_id INT PRIMARY KEY,
    registration_no VARCHAR(20),
    model VARCHAR(50),
    capacity INT 
);

desc Aircraft;

INSERT INTO Aircraft VALUES
(1,'VT001','Airbus A320',180),
(2,'VT002','Boeing 737',190),
(3,'VT003','Airbus A321',220),
(4,'VT004','Boeing 777',300),
(5,'VT005','Airbus A330',280),
(6,'VT006','Boeing 787',260),
(7,'VT007','ATR 72',70),
(8,'VT008','Airbus A350',350),
(9,'VT009','Boeing 747',400),
(10,'VT010','Embraer 190',100);

table Aircraft;