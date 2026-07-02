-- 20) Find maximum, minimum, total and average penalty.

SELECT MAX(Penalty_Amount),
       MIN(Penalty_Amount),
       SUM(Penalty_Amount),
       AVG(Penalty_Amount)
FROM Member;