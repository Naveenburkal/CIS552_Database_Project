import mysql.connector
from dotenv import load_dotenv
import os

# Load database credentials
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

conn = mysql.connector.connect(
    host=os.getenv("MYSQL_HOST"),
    user=os.getenv("MYSQL_USER"),
    password=os.getenv("MYSQL_PASSWORD"),
    database=os.getenv("MYSQL_DATABASE")
)

cur = conn.cursor(buffered=True)

print("Starting normalization...")

# Insert unique persons
cur.execute("""
INSERT IGNORE INTO Person (PersonID, PersonName, BirthDate)
SELECT DISTINCT PersonID, PersonName, BirthDate
FROM raw_data_100MB;
""")

# Insert unique schools
cur.execute("""
INSERT IGNORE INTO School (SchoolName, SchoolCampus)
SELECT DISTINCT SchoolName, SchoolCampus
FROM raw_data_100MB;
""")

# Insert unique jobs
cur.execute("""
INSERT IGNORE INTO Job (JobTitle)
SELECT DISTINCT JobTitle
FROM raw_data_100MB;
""")

# Insert employment records
cur.execute("""
INSERT INTO Employment (PersonID, JobID, SchoolID, EarningsYear, Earnings, StillWorking)
SELECT
    r.PersonID,
    j.JobID,
    s.SchoolID,
    r.EarningsYear,
    r.Earnings,
    r.StillWorking
FROM raw_data_100MB r
JOIN Job j ON r.JobTitle = j.JobTitle
JOIN School s ON r.SchoolName = s.SchoolName
   AND r.SchoolCampus = s.SchoolCampus;
""")

conn.commit()
cur.close()
conn.close()

print("Normalization and data loading completed successfully.")
