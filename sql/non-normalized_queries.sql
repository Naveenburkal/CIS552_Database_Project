USE CIS552_Naveen_DBProject;

-- Q1
SELECT DISTINCT PersonName, BirthDate
FROM raw_data_1MB;

-- Q2
SELECT DISTINCT PersonName, SchoolName, SchoolCampus
FROM raw_data_1MB
WHERE StillWorking = 'yes';

-- Q3
SELECT PersonName, JobTitle
FROM raw_data_1MB
WHERE JobTitle = 'Assistant Professor'
  AND SchoolName = 'University of Massachusetts'
  AND SchoolCampus = 'Dartmouth'
  AND StillWorking = 'yes';

-- Q4
SELECT SchoolCampus, COUNT(DISTINCT PersonID)
FROM raw_data_1MB
WHERE EarningsYear = (
    SELECT MAX(EarningsYear) FROM raw_data_1MB
)
AND StillWorking = 'yes'
GROUP BY SchoolCampus;

-- Q5
SELECT PersonID, PersonName, SUM(Earnings)
FROM raw_data_1MB
GROUP BY PersonID, PersonName;
