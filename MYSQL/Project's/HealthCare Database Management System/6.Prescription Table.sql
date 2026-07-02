CREATE TABLE Prescription(
    Prescription_ID INT PRIMARY KEY,
    Patient_ID INT,
    Doctor_ID INT,
    Medicine_Name VARCHAR(50),
    Dosage VARCHAR(30),
    Instructions VARCHAR(100),
    FOREIGN KEY(Patient_ID)
    REFERENCES Patient(Patient_ID),
    FOREIGN KEY(Doctor_ID)
    REFERENCES Doctor(Doctor_ID)
);

desc Prescription;

INSERT INTO Prescription VALUES
(1,101,1,'Paracetamol','500mg','Twice a day'),
(2,102,2,'Insulin','10 Units','Before meal'),
(3,103,3,'Inhaler','2 Puffs','Daily'),
(4,104,4,'Painkiller','250mg','After meal'),
(5,105,5,'Aspirin','75mg','Daily'),
(6,106,6,'Antibiotic','500mg','Twice daily'),
(7,107,7,'Skin Cream','Apply','Night'),
(8,108,8,'Cough Syrup','10ml','Three times'),
(9,109,9,'Painkiller','500mg','Twice daily'),
(10,110,10,'Antidepressant','20mg','Daily');

table Prescription;
