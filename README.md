$readmeContent = @'
# Data Engineering & Python DSA Sprint

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-T--SQL%20%7C%20PostgreSQL-336791?logo=postgresql&logoColor=white)](https://www.microsoft.com/en-us/sql-server)
[![LeetCode](https://img.shields.io/badge/LeetCode-rakeshbdev-FFA116?logo=leetcode&logoColor=black)](https://leetcode.com/u/rakeshbdev/)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-rakeshbdev-0A66C2?logo=linkedin&logoColor=white)](https://www.linkedin.com/in/rakeshbdev/)
[![Sprint](https://img.shields.io/badge/Sprint-Dec%2011%20--%20Dec%2030%2C%202026-16A34A)](#20-day-sprint-log)

A disciplined 20-day daily engineering repository (**Dec 11 – Dec 30, 2026**) combining **Advanced SQL**, **Python Data Engineering (`pde`)**, and **Data Structures & Algorithms in Python**. Every module maps directly to production data engineering patterns—defensive ingestion, schema validation, window-function analytics, query optimization, and algorithmic problem solving.

## Connect

- **GitHub:** [github.com/rakesh-eng-dev](https://github.com/rakesh-eng-dev)
- **LinkedIn:** [linkedin.com/in/rakeshbdev](https://www.linkedin.com/in/rakeshbdev/)
- **LeetCode:** [leetcode.com/u/rakeshbdev](https://leetcode.com/u/rakeshbdev/)
- **Email:** [rakeshbabu.eng@gmail.com](mailto:rakeshbabu.eng@gmail.com)

---

## Repository Architecture

```text
data-engineering-dsa-sprint/
├── README.md
├── .gitignore
├── sql-mastery/                        # Track 1: 30-Hour Advanced SQL Mastery (T-SQL)
│   ├── 01_foundations_joins/           # SELECT, DDL/DML, Filtering, Inner/Outer/Anti-Joins, Set Ops
│   ├── 02_functions_aggregations/      # String/Numeric/Date functions, NULL handling, CASE, GROUP BY
│   ├── 03_window_functions_ctes/       # ROW_NUMBER, RANK, LAG/LEAD, Subqueries, CTEs, Views, CTAS
│   ├── 04_performance_tuning/          # Stored Procedures, Indexes, Execution Plans, Partitions
│   └── 05_sql_projects/                # Medallion Data Warehouse (Bronze/Silver/Gold), EDA & Analytics
├── python-pde-sprint/                  # Track 2: 20-Day Python DE Sprint (5 Med-Hard tasks/day)
│   ├── day_01.py                       # Decimal ledgers, CDC dedup, JSON flattening & DLQ gates
│   └── ...                             # Progressive drills: streaming, APIs, regex, CDC & SCD Type 2
└── python-dsa/                         # Track 3: Python DSA & LeetCode Solutions
    ├── 01_hashing/                     # Frequency maps, set lookups & custom ordering
    ├── 02_sorting/                     # Multi-key sorting, intervals & N log N patterns
    └── 03_strings/                     # Sliding window, anagrams & parsing logic
