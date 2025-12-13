import os
import time
import csv
import statistics
from dotenv import load_dotenv
import mysql.connector

# Load DB credentials
load_dotenv(os.path.join(os.path.dirname(__file__), ".env"))

cfg = {
    "host": os.getenv("MYSQL_HOST"),
    "user": os.getenv("MYSQL_USER"),
    "password": os.getenv("MYSQL_PASSWORD"),
    "database": os.getenv("MYSQL_DATABASE"),
}

TABLES = [
    ("raw_data_1MB", "1"),
    ("raw_data_10MB", "10"),
    ("raw_data_100MB", "100")
]

QUERIES = {
    "Q1": "SELECT DISTINCT PersonName, BirthDate FROM {table};",
    "Q2": "SELECT DISTINCT PersonName, SchoolName, SchoolCampus FROM {table} WHERE StillWorking='yes';",
    "Q3": (
        "SELECT PersonName, JobTitle FROM {table} "
        "WHERE JobTitle='Assistant Professor' "
        "AND SchoolName='University of Massachusetts' "
        "AND SchoolCampus='Dartmouth' "
        "AND StillWorking='yes';"
    ),
    "Q4": (
        "SELECT SchoolCampus, COUNT(DISTINCT PersonID) "
        "FROM {table} "
        "WHERE EarningsYear=(SELECT MAX(EarningsYear) FROM {table}) "
        "AND StillWorking='yes' "
        "GROUP BY SchoolCampus;"
    ),
    "Q5": (
        "SELECT PersonID, PersonName, SUM(Earnings) "
        "FROM {table} "
        "GROUP BY PersonID, PersonName;"
    )
}

WARMUPS = 2
REPEATS = 7

def measure(cursor, sql):
    for _ in range(WARMUPS):
        cursor.execute(sql)
        cursor.fetchall()
    times = []
    for _ in range(REPEATS):
        start = time.perf_counter()
        cursor.execute(sql)
        cursor.fetchall()
        times.append(time.perf_counter() - start)
    return statistics.median(times), times

def main():
    conn = mysql.connector.connect(**cfg)
    cur = conn.cursor(buffered=True)

    results = []

    for table, size in TABLES:
        print(f"\n=== Running queries on {table} ({size}MB) ===")
        for qid, q in QUERIES.items():
            sql = q.format(table=table)
            median, samples = measure(cur, sql)
            print(f"{qid} → median: {median:.6f}s")
            results.append([
                table, size, qid, f"{median:.6f}",
                ";".join(f"{s:.6f}" for s in samples)
            ])

    cur.close()
    conn.close()

    os.makedirs("../results", exist_ok=True)
    out = "../results/raw_query_results.csv"

    with open(out, "w", newline="") as f:
        writer = csv.writer(f)
        writer.writerow(["table", "size_mb", "query", "median_seconds", "samples"])
        writer.writerows(results)

    print("\nSaved results to:", os.path.abspath(out))

if __name__ == "__main__":
    main()
