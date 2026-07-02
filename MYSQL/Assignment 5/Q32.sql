-- 32) Books having highest price in their category.

SELECT *
FROM Book B1
WHERE Price=
(
SELECT MAX(Price)
FROM Book B2
WHERE B1.Category=B2.Category
);