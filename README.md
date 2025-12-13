# CIS 552 – Database Normalization & Performance Analysis
## Overview
This project analyzes the performance impact of database normalization by comparing
non-normalized CSV-based tables with a fully normalized relational schema in MySQL.
## Results Summary
- Normalization significantly improves performance for selective and aggregation-heavy queries (Q3–Q5)
- Non-normalized tables perform better for scan-heavy queries (Q1–Q2)
- Indexing greatly improves normalized query performance
## Tools Used
- MySQL 8.x
- Python 3.14
- pandas
- matplotlib
