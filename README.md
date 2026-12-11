# Data Engineering & Python DSA Sprint

[![Python](https://img.shields.io/badge/Python-3.11%2B-3776AB?logo=python&logoColor=white)](https://www.python.org/)
[![SQL](https://img.shields.io/badge/SQL-PostgreSQL%20%7C%20T--SQL-336791?logo=postgresql&logoColor=white)](https://www.postgresql.org/)
[![LeetCode](https://img.shields.io/badge/LeetCode-rakeshbdev-FFA116?logo=leetcode&logoColor=black)](https://leetcode.com/u/rakeshbdev/)
[![Sprint](https://img.shields.io/badge/Sprint-20%20Days%20(Dec%2011--30%2C%202026)-16A34A)](#20-day-sprint-log)

A disciplined 20-day daily engineering repository (**Dec 11 – Dec 30, 2026**) combining **Advanced SQL**, **Python Data Engineering (`pde`)**, and **Data Structures & Algorithms in Python**. Every folder maps directly to production data engineering patterns—defensive ingestion, schema validation, window-function analytics, query optimization, and algorithmic problem solving.

## Connect

- **GitHub:** [github.com/rakesh-eng-dev](https://github.com/rakesh-eng-dev)
- **LinkedIn:** [linkedin.com/in/rakeshbdev](https://www.linkedin.com/in/rakeshbdev/)
- **LeetCode:** [leetcode.com/u/rakeshbdev](https://leetcode.com/u/rakeshbdev/)
- **Email:** rakeshbabu.eng@gmail.com

---

## Repository Architecture

```text
data-engineering-dsa-sprint/
├── README.md
├── .gitignore
├── sql-mastery/                        # Track 1: 30-Hour Advanced SQL Mastery
│   ├── 01_foundations_joins/           # SELECT, DDL/DML, Filtering, Inner/Outer/Anti-Joins, Set Ops
│   ├── 02_functions_aggregations/      # String/Numeric/Date functions, NULL handling, CASE, GROUP BY
│   ├── 03_window_functions_ctes/       # ROW_NUMBER, RANK, LAG/LEAD, Subqueries, CTEs, Views, CTAS
│   ├── 04_performance_tuning/          # Stored Procedures, Indexes, Execution Plans, Partitions
│   └── 05_sql_projects/                # Medallion Data Warehouse (Bronze/Silver/Gold), EDA & Analytics
├── python-pde-sprint/                  # Track 2: 21-Day Python Data Engineering Sprint (10 tasks/day)
│   ├── day_01.py                       # String/numeric normalization, O(1) set/dict dedup & validation
│   └── ...                             # Progressive drills: streaming, APIs, regex, CDC & SCD Type 2
└── python-dsa/                         # Track 3: Python DSA & LeetCode Solutions
    ├── 01_hashing/                     # Frequency maps, set lookups & custom ordering
    ├── 02_sorting/                     # Multi-key sorting, intervals & N log N patterns
    └── 03_strings/                     # Sliding window, anagrams & parsing logic
```

---

## Core Engineering Tracks

### 1. Advanced SQL Mastery (`sql-mastery/`)
Structured around a 30-hour end-to-end SQL curriculum covering:
- **Querying & Joins:** Multi-table joins, anti-joins (`LEFT JOIN ... WHERE right.id IS NULL`), and set operations (`UNION ALL`, `EXCEPT`).
- **Analytical SQL:** `ROW_NUMBER()`, `DENSE_RANK()`, running totals (`ROWS BETWEEN`), `LAG()`/`LEAD()` period deltas, and recursive CTEs.
- **Performance & Warehousing:** Clustered/non-clustered indexes, `EXPLAIN` execution plan tuning, table partitioning, and a full **Bronze / Silver / Gold** SQL Data Warehouse build.

### 2. Python Data Engineering (`python-pde-sprint/`)
Daily 10-task coding sets (**5 patterns × 2 tasks**) focused on real-world pipeline logic:
- **Phase 1 (Days 1–7):** Defensive string/currency/weight parsing, $O(1)$ `set`/`dict` deduplication, nested JSON flattening, hash/anti-joins, and `validate → transform → load` modularity.
- **Phase 2 (Days 8–14):** Memory-safe `yield` generators, `csv.DictReader` / `.jsonl` streaming, structured `logging`, custom exceptions, regex extraction, paginated REST APIs with exponential retry backoff, and `pytest`.
- **Phase 3 (Days 15–21):** High-watermark incremental loads, CDC event replay, SCD Type 2 historical versioning, pure-Python window functions, `ThreadPoolExecutor` concurrency, and billing reconciliation.

### 3. Data Structures & Algorithms in Python (`python-dsa/`)
Priority-driven problem solving (**High → Medium → Low** across 25 core topics) focused on Python standard-library idioms (`dict`, `set`, `Counter`, `defaultdict`, `deque`, `heapq`, `bisect`) with documented time and space complexity.

---

## 20-Day Sprint Log

| Day | Date | SQL Mastery (`sql-mastery/`) | Python DE (`python-pde-sprint/`) | Python DSA (`python-dsa/`) | Status |
| :---: | :---: | :--- | :--- | :--- | :---: |
| **01** | Dec 11 | `01_ddl_dml_select.sql` — Setup, `SELECT`, DDL & DML | `day_01.py` — Normalization, casting, `set`/`dict` & validation | `01_hashing/` — Frequency & lookup drills | In Progress |
| **02** | Dec 12 | `02_filtering_basic_joins.sql` — `WHERE` & Basic Joins | `day_02.py` — Slicing, `match-case`, comprehensions, `zip()`, `sorted()` | `01_hashing/` — Two Sum & Group Anagrams | Planned |
| **03** | Dec 13 | `03_advanced_joins_set_ops.sql` — Anti-joins & Set Ops | `day_03.py` — `Counter`, `defaultdict`, `any`/`all`, quarantine routing | `02_sorting/` — Custom comparators & intervals | Planned |
| **04** | Dec 14 | `01_string_numeric_dates.sql` — String, Numeric & Date fns | `day_04.py` — 2-level JSON flattening, set diffs & `deepcopy` | `02_sorting/` — Merge & partition patterns | Planned |
| **05** | Dec 15 | `02_dates_null_handling.sql` — `COALESCE`, `NULLIF` & Dates | `day_05.py` — Deep JSON flattening, hash-joins & orchestrators | `03_strings/` — Sliding window & anagrams | Planned |
| **06** | Dec 16 | `01_case_agg_window_basics.sql` — `CASE`, `GROUP BY` & Windows | `day_06.py` — ISO timestamps, `Decimal` rounding & anti-joins | `03_strings/` — Substring & palindrome drills | Planned |
| **07** | Dec 17 | `02_window_aggregates.sql` — `PARTITION BY` & Frame clauses | `day_07.py` — Phase 1 Checkpoint (Mixed ETL pipeline drills) | Linked List & Stack fundamentals | Planned |
| **08** | Dec 18 | `03_window_ranking_value.sql` — `ROW_NUMBER`, `RANK`, `LAG`/`LEAD` | `day_08.py` — `pathlib`, `csv.DictReader`, `yield` & `logging` | Stack & Monotonic Stack | Planned |
| **09** | Dec 19 | `04_subqueries.sql` — Correlated & Non-correlated Subqueries | `day_09.py` — `.jsonl` streaming, chunking & custom exceptions | Binary Search & `bisect` | Planned |
| **10** | Dec 20 | `05_ctes.sql` — Multi-step & Recursive CTEs | `day_10.py` — Regex extraction, `@dataclass` & retry decorators | Trees — DFS & BFS traversals | Planned |
| **11** | Dec 21 | `06_views_ctas_temp_tables.sql` — Views, CTAS & Temp Tables | `day_11.py` — Paginated REST APIs, `429` backoff & cursors | Trees — LCA & BST validation | Planned |
| **12** | Dec 22 | `01_procedures_indexes_p1.sql` — Procedures, Triggers & Indexes | `day_12.py` — `pytest` suites, `os.getenv` & parameterized SQL | Heaps (`heapq`) — Top-K & K-way merge | Planned |
| **13** | Dec 23 | `02_indexes_execution_plans.sql` — Covering Indexes & `EXPLAIN` | `day_13.py` — `heapq` streams, `deque` windows & `bisect` slabs | Graphs — Adjacency lists, BFS & DFS | Planned |
| **14** | Dec 24 | `03_partitions_performance_tips.sql` — Partitions & Tuning | `day_14.py` — Phase 2 Checkpoint (Generators, APIs & `pytest`) | Graphs — Topological sort & components | Planned |
| **15** | Dec 25 | `04_ai_sql_drills.sql` — AI-assisted SQL & timed drills | `day_15.py` — High-watermarks, idempotency & MD5 surrogate keys | Dynamic Programming — 1D memoization | Planned |
| **16** | Dec 26 | `dwh_01_bronze.sql` — DWH Architecture & Bronze Ingestion | `day_16.py` — CDC replay & SCD Type 2 historical diffing | Dynamic Programming — 2D tabulation | Planned |
| **17** | Dec 27 | `dwh_02_silver.sql` — Silver Cleansing & Standardization | `day_17.py` — Pure-Python `ROW_NUMBER`, `LAG` & sessionization | Greedy & Intervals | Planned |
| **18** | Dec 28 | `dwh_03_gold.sql` — Gold Star Schema & Business Views | `day_18.py` — `ThreadPoolExecutor` & `ProcessPoolExecutor` | Backtracking essentials | Planned |
| **19** | Dec 29 | `eda_project.sql` — Exploratory Data Analysis Project | `day_19.py` — Logistics invoice vs. manifest reconciliation | Mixed High-Priority revision | Planned |
| **20** | Dec 30 | `advanced_analytics.sql` — Advanced Analytical SQL Project | `day_20.py` — Schema evolution, circuit breakers & mini-DAG | Timed mock coding set | Planned |

---

## Running Code Locally

```bash
# Clone the repository
git clone [https://github.com/rakesh-eng-dev/data-engineering-dsa-sprint.git](https://github.com/rakesh-eng-dev/data-engineering-dsa-sprint.git)
cd data-engineering-dsa-sprint

# Create and activate a virtual environment
python -m venv .venv
# Windows PowerShell:
.\.venv\Scripts\Activate.ps1

# Run any daily Python Data Engineering drill with built-in assertions
python python-pde-sprint/day_01.py
```
