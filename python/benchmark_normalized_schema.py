import os
import time
import csv
import statistics
from dotenv import load_dotenv
import mysql.connector

# Load credentials
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

cfg = {
    "host": os.getenv("MYSQL_HOST"),
    "user": os.getenv("MYSQL_USER"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": os.getenv("MYSQL_DATABASE"),
}

# Normalized queries (WHERE-based joins, no JOIN keyword)
QUERIES = {
    "Q1": "SELECT DISTINCT PersonName, BirthDate FROM Person;",
    "Q2": (
        "SELECT DISTINCT p.PersonName, s.SchoolName, s.SchoolCampus "
        "FROM Person p, Employment e, School s "
        "WHERE p.PersonID = e.PersonID "
        "AND e.SchoolID = s.SchoolID "
        "AND e.StillWorking = 'yes';"
    ),
    "Q3": (
        "SELECT p.PersonName, j.JobTitle "
        "FROM Person p, Employment e, Job j, School s "
        "WHERE p.PersonID = e.PersonID "
        "AND e.JobID = j.JobID "
        "AND e.SchoolID = s.SchoolID "
        "AND j.JobTitle = 'Assistant Professor' "
        "AND s.SchoolName = 'University of Massachusetts' "
        "AND s.SchoolCampus = 'Dartmouth' "
        "AND e.StillWorking = 'yes';"
    ),
    "Q4": (
        "SELECT s.SchoolCampus, COUNT(DISTINCT p.PersonID) "
        "FROM Person p, Employment e, School s "
        "WHERE p.PersonID = e.PersonID "
        "AND e.SchoolID = s.SchoolID "
        "AND e.EarningsYear = (SELECT MAX(EarningsYear) FROM Employment) "
        "AND e.StillWorking = 'yes' "
        "GROUP BY s.SchoolCampus;"
    ),
    "Q5": (
    "SELECT p.PersonID, p.PersonName, e.total_earnings "
    "FROM Person p, "
    "(SELECT PersonID, SUM(Earnings) AS total_earnings "
    " FROM Employment "
    " GROUP BY PersonID) e "
    "WHERE p.PersonID = e.PersonID;"
)

}

WARMUPS = 2
REPEATS = 7

def measure(cur, sql):
    for _ in range(WARMUPS):
        cur.execute(sql)
        cur.fetchall()
    times = []
    for _ in range(REPEATS):
        start = time.perf_counter()
        cur.execute(sql)
        cur.fetchall()
        times.append(time.perf_counter() - start)
    return statistics.median(times), times

def main():
    conn = mysql.connector.connect(**cfg)
    cur = conn.cursor(buffered=True)

    results = []

    print("\n=== Running normalized queries ===")
    for qid, sql in QUERIES.items():
        median, samples = measure(cur, sql)
        print(f"{qid} → median: {median:.6f}s")
        results.append([
            qid,
            f"{median:.6f}",
            ";".join(f"{s:.6f}" for s in samples)
        ])

    cur.close()
    conn.close()

    os.makedirs("../results", exist_ok=True)
    out = "../results/normalized_query_results.csv"

    with open(out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["query", "median_seconds", "samples"])
        writer.writerows(results)

    print("\nSaved results to:", os.path.abspath(out))

if __name__ == "__main__":
    main()
