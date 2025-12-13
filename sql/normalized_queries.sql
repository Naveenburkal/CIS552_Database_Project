-- =========================================================
-- Normalized Queries
-- Database: CIS552_Naveen_DBProject
-- Tables: Person, Employment, Job, School
-- =========================================================

USE CIS552_Naveen_DBProject;

-- Q1: Unique persons and birth dates
SELECT DISTINCT PersonName, BirthDate
FROM Person;

-- Q2: Active employees and their school details
SELECT DISTINCT p.PersonName, s.SchoolName, s.SchoolCampus
FROM Person p, Employment e, School s
WHERE p.PersonID = e.PersonID
  AND e.SchoolID = s.SchoolID
  AND e.StillWorking = 'yes';

-- Q3: Assistant Professors at UMass Dartmouth
SELECT p.PersonName, j.JobTitle
FROM Person p, Employment e, Job j, School s
WHERE p.PersonID = e.PersonID
  AND e.JobID = j.JobID
  AND e.SchoolID = s.SchoolID
  AND j.JobTitle = 'Assistant Professor'
  AND s.SchoolName = 'University of Massachusetts'
  AND s.SchoolCampus = 'Dartmouth'
  AND e.StillWorking = 'yes';

-- Q4: Count of active employees per campus for latest year
SELECT s.SchoolCampus, COUNT(DISTINCT p.PersonID) AS num_people
FROM Person p, Employment e, School s
WHERE p.PersonID = e.PersonID
  AND e.SchoolID = s.SchoolID
  AND e.EarningsYear = (
      SELECT MAX(EarningsYear) FROM Employment
  )
  AND e.StillWorking = 'yes'
GROUP BY s.SchoolCampus;

-- Q5: Total earnings per person (optimized aggregation-first)
SELECT p.PersonID, p.PersonName, e.total_earnings
FROM Person p,
     (SELECT PersonID, SUM(Earnings) AS total_earnings
      FROM Employment
      GROUP BY PersonID) e
WHERE p.PersonID = e.PersonID;
