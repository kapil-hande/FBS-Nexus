CREATE TABLE Doctor(
    Doctor_ID INT PRIMARY KEY,
    Doctor_Name VARCHAR(50),
    Specialization VARCHAR(50),
    Phone VARCHAR(10),
    Email VARCHAR(50)
);

desc Doctor;

INSERT INTO Doctor VALUES
(1,'Dr. Sharma','Cardiologist','9874500001','sharma@gmail.com'),
(2,'Dr. Mehta','Orthopedic','9874500002','mehta@gmail.com'),
(3,'Dr. Patel','Neurologist','9874500003','patel@gmail.com'),
(4,'Dr. Joshi','Dermatologist','9874500004','joshi@gmail.com'),
(5,'Dr. Singh','ENT','9874500005','singh@gmail.com'),
(6,'Dr. Kulkarni','General Physician','9874500006','kulkarni@gmail.com'),
(7,'Dr. Rao','Pediatrician','9874500007','rao@gmail.com'),
(8,'Dr. Khan','Dentist','9874500008','khan@gmail.com'),
(9,'Dr. Verma','Gynecologist','9874500009','verma@gmail.com'),
(10,'Dr. Desai','Psychiatrist','9874500010','desai@gmail.com');

table Doctor;