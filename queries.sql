-- 1. Total Records
SELECT COUNT(*) FROM fact_nav;

-- 2. Average NAV
SELECT AVG(nav) FROM fact_nav;

-- 3. Maximum NAV
SELECT MAX(nav) FROM fact_nav;

-- 4. Minimum NAV
SELECT MIN(nav) FROM fact_nav;

-- 5. NAV by AMFI Code
SELECT amfi_code, AVG(nav)
FROM fact_nav
GROUP BY amfi_code;

-- 6. Latest NAV Date
SELECT MAX(date) FROM fact_nav;

-- 7. Record Count by Fund
SELECT amfi_code, COUNT(*)
FROM fact_nav
GROUP BY amfi_code;

-- 8. Top 5 NAV Values
SELECT *
FROM fact_nav
ORDER BY nav DESC
LIMIT 5;

-- 9. Bottom 5 NAV Values
SELECT *
FROM fact_nav
ORDER BY nav ASC
LIMIT 5;

-- 10. Distinct Funds
SELECT COUNT(DISTINCT amfi_code)
FROM fact_nav;