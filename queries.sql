SELECT state, SUM(transactions) AS metric FROM payments GROUP BY state ORDER BY metric DESC;

SELECT state, AVG(transactions) AS metric FROM payments GROUP BY state ORDER BY metric DESC;

SELECT state, COUNT(*) AS metric FROM payments GROUP BY state ORDER BY metric DESC;

SELECT year, SUM(transactions) AS metric FROM payments GROUP BY year ORDER BY metric DESC;

SELECT year, AVG(transactions) AS metric FROM payments GROUP BY year ORDER BY metric DESC;

SELECT year, COUNT(*) AS metric FROM payments GROUP BY year ORDER BY metric DESC;

SELECT quarter, SUM(transactions) AS metric FROM payments GROUP BY quarter ORDER BY metric DESC;

SELECT quarter, AVG(transactions) AS metric FROM payments GROUP BY quarter ORDER BY metric DESC;

SELECT quarter, COUNT(*) AS metric FROM payments GROUP BY quarter ORDER BY metric DESC;

SELECT category, SUM(transactions) AS metric FROM payments GROUP BY category ORDER BY metric DESC;

SELECT category, AVG(transactions) AS metric FROM payments GROUP BY category ORDER BY metric DESC;

SELECT category, COUNT(*) AS metric FROM payments GROUP BY category ORDER BY metric DESC;

SELECT period, SUM(transactions) AS metric FROM payments GROUP BY period ORDER BY metric DESC;

SELECT period, AVG(transactions) AS metric FROM payments GROUP BY period ORDER BY metric DESC;

SELECT period, COUNT(*) AS metric FROM payments GROUP BY period ORDER BY metric DESC;

SELECT state, year, SUM(transactions) AS metric FROM payments GROUP BY state, year ORDER BY metric DESC;

SELECT state, year, AVG(transactions) AS metric FROM payments GROUP BY state, year ORDER BY metric DESC;

SELECT state, year, COUNT(*) AS metric FROM payments GROUP BY state, year ORDER BY metric DESC;

SELECT state, category, SUM(transactions) AS metric FROM payments GROUP BY state, category ORDER BY metric DESC;

SELECT state, category, AVG(transactions) AS metric FROM payments GROUP BY state, category ORDER BY metric DESC;

SELECT state, category, COUNT(*) AS metric FROM payments GROUP BY state, category ORDER BY metric DESC;

SELECT year, category, SUM(transactions) AS metric FROM payments GROUP BY year, category ORDER BY metric DESC;

SELECT year, category, AVG(transactions) AS metric FROM payments GROUP BY year, category ORDER BY metric DESC;

SELECT year, category, COUNT(*) AS metric FROM payments GROUP BY year, category ORDER BY metric DESC;

SELECT state, SUM(amount) AS reported_value FROM payments GROUP BY state ORDER BY reported_value DESC;
