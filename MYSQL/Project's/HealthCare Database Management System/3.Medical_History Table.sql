CREATE TABLE Medical_History(
    History_ID INT PRIMARY KEY,
    Patient_ID INT,
    Diagnosis VARCHAR(100),
    Allergy VARCHAR(100),
    Medication VARCHAR(100),
    Previous_Treatment VARCHAR(100),
    FOREIGN KEY(Patient_ID)
    REFERENCES Patient(Patient_ID)
);

desc Medical_History;

INSERT INTO Medical_History VALUES
(1,101,'Fever','Dust','Paracetamol','Rest'),
(2,102,'Diabetes','None','Insulin','Diet'),
(3,103,'Asthma','Pollen','Inhaler','Medication'),
(4,104,'Migraine','None','Painkiller','Therapy'),
(5,105,'Heart Disease','None','Aspirin','Surgery'),
(6,106,'Typhoid','Food','Antibiotics','Hospitalization'),
(7,107,'Skin Allergy','Dust','Cream','Medication'),
(8,108,'Cold','None','Cough Syrup','Rest'),
(9,109,'Fracture','None','Painkiller','Operation'),
(10,110,'Depression','None','Antidepressant','Counselling');

table Medical_History;