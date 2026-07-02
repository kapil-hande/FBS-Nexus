CREATE TABLE Passenger(
    passenger_id INT PRIMARY KEY,
    first_name VARCHAR(30),
    last_name VARCHAR(30),
    gender VARCHAR(10),
    age INT ,
    phone VARCHAR(15),
    email VARCHAR(50),
    seat_preference VARCHAR(20)
);

desc Passenger;

INSERT INTO Passenger VALUES
(1,'Rahul','Sharma','Male',28,'9876543210','rahul@gmail.com','Window'),
(2,'Priya','Patil','Female',25,'9876543211','priya@gmail.com','Aisle'),
(3,'Amit','Verma','Male',30,'9876543212','amit@gmail.com','Window'),
(4,'Neha','Joshi','Female',26,'9876543213','neha@gmail.com','Middle'),
(5,'Rohan','Kulkarni','Male',35,'9876543214','rohan@gmail.com','Window'),
(6,'Sneha','Deshmukh','Female',29,'9876543215','sneha@gmail.com','Aisle'),
(7,'Akash','Pawar','Male',24,'9876543216','akash@gmail.com','Window'),
(8,'Pooja','Jadhav','Female',31,'9876543217','pooja@gmail.com','Middle'),
(9,'Kiran','Patel','Male',27,'9876543218','kiran@gmail.com','Aisle'),
(10,'Anjali','Singh','Female',23,'9876543219','anjali@gmail.com','Window');

table Passenger;