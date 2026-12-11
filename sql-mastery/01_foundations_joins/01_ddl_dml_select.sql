/* ============================================================================
   Repository : github.com/rakesh-eng-dev/data-engineering-dsa-sprint
   File       : sql-mastery/01_foundations_joins/01_ddl_dml_select.sql
   Dialect    : Microsoft SQL Server (T-SQL)
   Topics     : DDL (CREATE, ALTER, DROP), DML (INSERT, UPDATE, DELETE),
                DQL (SELECT, WHERE, GROUP BY, HAVING, DISTINCT, ORDER BY, TOP),
                and Logical Query Execution Order
   ============================================================================ */

-- ============================================================================
-- STEP 0: IDEMPOTENT DATABASE & SANDBOX SETUP (DDL + DML)
-- ============================================================================

IF DB_ID('de_sql_sprint') IS NULL
BEGIN
    CREATE DATABASE de_sql_sprint;
END;
GO

USE de_sql_sprint;
GO

-- Drop existing tables in dependency-safe order so the script is re-runnable
DROP TABLE IF EXISTS silver_orders_clean;
DROP TABLE IF EXISTS bronze_orders_raw;
GO

-- 1. Bronze Landing Table: Permissive schema for raw at-least-once webhook events
CREATE TABLE bronze_orders_raw (
    ingest_id     INT IDENTITY(1,1) PRIMARY KEY,
    order_id      VARCHAR(20)   NOT NULL,
    customer_id   VARCHAR(20)   NULL,
    region        VARCHAR(20)   NOT NULL,
    order_status  VARCHAR(20)   NOT NULL,
    order_amount  DECIMAL(10,2) NOT NULL,
    order_date    DATE          NOT NULL,
    loaded_date   DATE          NOT NULL DEFAULT '2026-12-11'
);

-- 2. Silver Curated Table: Strict business keys and data quality constraints
CREATE TABLE silver_orders_clean (
    order_id      VARCHAR(20)   PRIMARY KEY,
    customer_id   VARCHAR(20)   NOT NULL,
    region        VARCHAR(20)   NOT NULL,
    order_status  VARCHAR(20)   NOT NULL,
    order_amount  DECIMAL(10,2) NOT NULL CHECK (order_amount > 0),
    order_date    DATE          NOT NULL,
    loaded_date   DATE          NOT NULL DEFAULT '2026-12-11'
);
GO

-- 3. Seed 12 raw ingestion events (includes duplicates, NULLs, QA records, and bad amounts)
INSERT INTO bronze_orders_raw (order_id, customer_id, region, order_status, order_amount, order_date)
VALUES
    ('ORD-1001', 'CUST-01', 'US-WEST',    'DELIVERED', 180.00, '2026-12-01'),
    ('ORD-1002', 'CUST-02', 'US-EAST',    'DELIVERED',  95.50, '2026-12-01'),
    ('ORD-1002', 'CUST-02', 'US-EAST',    'DELIVERED',  95.50, '2026-12-01'), -- Duplicate webhook retry
    ('ORD-1003', 'CUST-03', 'US-WEST',    'SHIPPED',   220.00, '2026-12-02'),
    ('ORD-1004', NULL,      'EU-CENTRAL', 'DELIVERED', 140.00, '2026-12-02'), -- Corrupt: NULL customer_id
    ('TEST-901', 'CUST-99', 'US-EAST',    'DELIVERED', 500.00, '2026-12-02'), -- Synthetic QA test order
    ('ORD-1005', 'CUST-01', 'US-WEST',    'CANCELLED',  75.00, '2026-12-03'), -- Valid cancelled order
    ('ORD-1006', 'CUST-04', 'EU-CENTRAL', 'DELIVERED', -25.00, '2026-12-03'), -- Corrupt: negative amount
    ('ORD-1007', 'CUST-04', 'EU-CENTRAL', 'DELIVERED', 310.00, '2026-12-04'),
    ('ORD-1008', 'CUST-05', 'US-EAST',    'FAILED',    120.00, '2026-12-04'), -- Failed payment event
    ('ORD-1009', 'CUST-02', 'US-EAST',    'DELIVERED', 190.00, '2026-12-05'),
    ('ORD-1010', 'CUST-06', 'APAC-SOUTH', 'PENDING',    60.00, '2026-12-05');
GO


-- ============================================================================
-- TASK 1: BRONZE-TO-SILVER STAGING LOAD (INSERT INTO ... SELECT + WHERE + DISTINCT)
-- Logical Execution Order: FROM -> WHERE -> SELECT -> DISTINCT -> INSERT
-- Note: Omit surrogate key ingest_id so DISTINCT deduplicates on business columns.
-- ============================================================================

INSERT INTO silver_orders_clean (
    order_id,
    customer_id,
    region,
    order_status,
    order_amount,
    order_date
)
SELECT DISTINCT
    order_id,
    customer_id,
    region,
    order_status,
    order_amount,
    order_date
FROM bronze_orders_raw
WHERE customer_id IS NOT NULL       -- Drop ORD-1004 (missing foreign key)
  AND order_id NOT LIKE 'TEST-%'    -- Drop TEST-901 (synthetic QA record)
  AND order_amount > 0              -- Drop ORD-1006 (satisfies Silver CHECK constraint)
  AND order_status <> 'FAILED';     -- Drop ORD-1008 (failed payment attempt)
GO

-- Verify: 7 valid, unique rows loaded into Silver
SELECT
    order_id,
    customer_id,
    region,
    order_status,
    order_amount,
    order_date,
    loaded_date
FROM silver_orders_clean
ORDER BY order_id ASC;
GO


-- ============================================================================
-- TASK 2: SCHEMA EVOLUTION (ALTER TABLE) & SAFE BACKFILL (UPDATE)
-- Note: Adding a NOT NULL column to a populated table requires a DEFAULT value,
--       and a GO batch separator commits metadata before the UPDATE compiles.
-- ============================================================================

ALTER TABLE silver_orders_clean
ADD priority_tier VARCHAR(15) NOT NULL DEFAULT 'STANDARD';
GO

UPDATE silver_orders_clean
SET priority_tier = 'VIP'
WHERE order_amount >= 200.00
  AND order_status <> 'CANCELLED';
GO

-- Verify: ORD-1007 (310.00) and ORD-1003 (220.00) marked as VIP
SELECT
    order_id,
    customer_id,
    order_status,
    order_amount,
    priority_tier
FROM silver_orders_clean
ORDER BY order_amount DESC;
GO


-- ============================================================================
-- TASK 3: REGIONAL AGGREGATION & FILTERING (WHERE vs. HAVING)
-- Logical Execution Order: FROM -> WHERE -> GROUP BY -> HAVING -> SELECT -> ORDER BY
-- Note: WHERE filters rows pre-aggregation; HAVING filters groups post-aggregation.
-- ============================================================================

SELECT
    region,
    COUNT(*)          AS total_orders,
    SUM(order_amount) AS total_revenue,
    MAX(order_amount) AS max_order_amount
FROM silver_orders_clean
WHERE order_status <> 'CANCELLED'
GROUP BY region
HAVING COUNT(*) >= 2
   AND SUM(order_amount) > 250.00
ORDER BY total_revenue DESC;
GO


-- ============================================================================
-- TASK 4: TOP-N UNIQUE ENTITIES & LOGICAL EXECUTION ORDER (GROUP BY + TOP)
-- Logical Execution Order: FROM -> WHERE -> GROUP BY -> SELECT -> ORDER BY -> TOP
-- Note: ANSI SQL / PostgreSQL / Snowflake equivalent uses LIMIT 2 at the end.
-- ============================================================================

SELECT TOP 2
    customer_id,
    MAX(order_amount) AS highest_order_amount
FROM silver_orders_clean
WHERE order_status = 'DELIVERED'
GROUP BY customer_id
ORDER BY highest_order_amount DESC;
GO


-- ============================================================================
-- TASK 5: SAFE STAGING CLEANUP (DELETE) & SCHEMA PRUNING (DROP COLUMN)
-- Note: Use OR in DELETE so any row matching at least one corruption rule is purged.
-- ============================================================================

DELETE FROM bronze_orders_raw
WHERE customer_id IS NULL
   OR order_id LIKE 'TEST-%'
   OR order_amount <= 0;
GO

ALTER TABLE bronze_orders_raw
ADD debug_notes VARCHAR(50) NULL;
GO

ALTER TABLE bronze_orders_raw
DROP COLUMN debug_notes;
GO

-- Verify: 9 valid + audit-trail rows remain in Bronze
SELECT
    ingest_id,
    order_id,
    customer_id,
    order_status,
    order_amount
FROM bronze_orders_raw
ORDER BY ingest_id ASC;
GO
