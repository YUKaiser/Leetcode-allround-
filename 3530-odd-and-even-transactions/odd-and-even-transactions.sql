# Write your MySQL query statement below
SELECT 
    o.transaction_date,
    IFNULL(o.odd, 0) AS odd_sum,
    IFNULL(e.even, 0) AS even_sum
FROM (SELECT transaction_date, SUM(amount) AS odd FROM transactions WHERE amount % 2 != 0 GROUP BY transaction_date) AS o
LEFT JOIN (SELECT transaction_date, SUM(amount) AS even FROM transactions WHERE amount % 2 = 0 GROUP BY transaction_date) AS e
    ON o.transaction_date = e.transaction_date

UNION

SELECT 
    e.transaction_date,
    IFNULL(o.odd, 0) AS odd_sum,
    IFNULL(e.even, 0) AS even_sum
FROM (SELECT transaction_date, SUM(amount) AS odd FROM transactions WHERE amount % 2 != 0 GROUP BY transaction_date) AS o
RIGHT JOIN (SELECT transaction_date, SUM(amount) AS even FROM transactions WHERE amount % 2 = 0 GROUP BY transaction_date) AS e
    ON o.transaction_date = e.transaction_date

ORDER BY transaction_date;


#select transaction_date,
#sum(case when amount%2!=0 then amount else 0 end) as odd_sum,
#sum(case when amount%2=0 then amount else 0 end) as even_sum
#from transactions
#group by transaction_date
#order by transaction_date
