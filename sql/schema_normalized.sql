USE CIS552_Naveen_DBProject;

-- Person table
CREATE TABLE Person (
    PersonID INT PRIMARY KEY,
    PersonName VARCHAR(255),
    BirthDate DATE
);

-- School table
CREATE TABLE School (
    SchoolID INT AUTO_INCREMENT PRIMARY KEY,
    SchoolName VARCHAR(255),
    SchoolCampus VARCHAR(255)
);

-- Job table
CREATE TABLE Job (
    JobID INT AUTO_INCREMENT PRIMARY KEY,
    JobTitle VARCHAR(255)
);

-- Employment table
CREATE TABLE Employment (
    EmploymentID INT AUTO_INCREMENT PRIMARY KEY,
    PersonID INT,
    JobID INT,
    SchoolID INT,
    EarningsYear INT,
    Earnings DECIMAL(10,2),
    StillWorking VARCHAR(10),
    FOREIGN KEY (PersonID) REFERENCES Person(PersonID),
    FOREIGN KEY (JobID) REFERENCES Job(JobID),
    FOREIGN KEY (SchoolID) REFERENCES School(SchoolID)
);
