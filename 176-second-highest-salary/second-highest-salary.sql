# Write your MySQL query statement below
select max( salary )as SecondHighestSalary from (
Select salary ,
 dense_Rank() over(order by Salary DESC)as rnk from Employee) as t where rnk=2;