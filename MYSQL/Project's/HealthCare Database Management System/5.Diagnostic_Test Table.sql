CREATE TABLE Diagnostic_Test(
    Test_ID INT PRIMARY KEY,
    Patient_ID INT,
    Test_Name VARCHAR(50),
    Test_Result VARCHAR(100),
    Test_Date DATE,
    FOREIGN KEY(Patient_ID)
    REFERENCES Patient(Patient_ID)
);

desc Diagnostic_Test;

INSERT INTO Diagnostic_Test VALUES
(1,101,'Blood Test','Normal','2026-06-01'),
(2,102,'Sugar Test','High','2026-06-02'),
(3,103,'X-Ray','Normal','2026-06-03'),
(4,104,'MRI','Normal','2026-06-04'),
(5,105,'ECG','Abnormal','2026-06-05'),
(6,106,'Blood Test','Positive','2026-06-06'),
(7,107,'Skin Test','Positive','2026-06-07'),
(8,108,'COVID Test','Negative','2026-06-08'),
(9,109,'CT Scan','Normal','2026-06-09'),
(10,110,'Psychological Test','Moderate','2026-06-10');

table Diagnostic_Test;