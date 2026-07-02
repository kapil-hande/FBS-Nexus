CREATE TABLE Procedure_Surgery(
    Procedure_ID INT PRIMARY KEY,
    Patient_ID INT,
    Procedure_Name VARCHAR(100),
    Procedure_Date DATE,
    Remarks VARCHAR(100),
    FOREIGN KEY(Patient_ID)
    REFERENCES Patient(Patient_ID)
);

desc Procedure_Surgery;

INSERT INTO Procedure_Surgery VALUES
(1,101,'Appendix Surgery','2026-06-01','Successful'),
(2,102,'Knee Surgery','2026-06-02','Successful'),
(3,103,'Asthma Treatment','2026-06-03','Completed'),
(4,104,'Migraine Therapy','2026-06-04','Completed'),
(5,105,'Heart Surgery','2026-06-05','Successful'),
(6,106,'Typhoid Treatment','2026-06-06','Completed'),
(7,107,'Skin Treatment','2026-06-07','Completed'),
(8,108,'ENT Procedure','2026-06-08','Successful'),
(9,109,'Bone Surgery','2026-06-09','Successful'),
(10,110,'Counselling Session','2026-06-10','Completed');

table Procedure_Surgery;
