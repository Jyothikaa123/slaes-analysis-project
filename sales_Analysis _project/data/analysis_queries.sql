SELECT * FROM sales;
SELECT *
FROM sales
WHERE amount > 10000;
SELECT *
FROM sales
ORDER BY amount DESC;
SELECT *
from sales 
order by amount desc 
limit 3;
select customers.name,
products.product_name,
sales.amount
from sales
inner join customers
 on sales.customer_id =customers.customer_id
 inner join products 
 on sales.product_id=products.product_id;
 select customers.name,
 sales.amount
 from customers
 left join sales
 on customers.customer_id=sales.customer_id;
 select sum(amount) as Total_sales
 from sales;
 select avg(amount) as Average_sales 
 from sales;
 select count(*) as Total_orders
 from sales;
 select customer_id,
 sum(amount) as Total_sales
 from sales
 group by customer_id;
 select product_id,
 sum(amount) as Total_sales
 from sales
 group by product_id;
 select customer_id,
 sum(amount) as total_sales
 from sales
 group by customer_id
 having sum(amount)>50000;
 select sale_id,amount,
 case 
 when amount>30000 then 'high'
 when amount>10000 then 'medium'
 else 'low'
 end as sales_category
 from sales;
 select max (amount) as Second_highest_amount
 from sales
 where amount<(
 select max(amount)
 from sales
 );
 WITH city_sales as (
 select 
 customers.city,
 sum(amount) as total_sales
 from sales
 inner join customers
 on sales.customer_id=customers.customer_id
 group by customers.city
 )
 select*
 from city_sales
 order by total_sales desc;
 
 select products.product_name,
 sum(sales.amount) as revenue,
 rank() over (
 order by sum(sales.amount) desc
 )as ranking 
 from sales
 inner join products 
 on  sales.product_id=products.product_id
 group  by products.product_name;
 
 select
 product_id,
 amount,
 dense_rank() over(order by amount desc
 ) as rank_value
 from sales;
 select 
 sale_id,
 amount,
 row_number() over(order by amount desc) as desc_amount
 from sales;
 
 select 
 products.product_name,
 sum(sales.amount) as total_amount
 from sales
 inner join products 
 on sales.product_id=products.product_id
 group by products.product_name 
 order by sum(amount) desc
 limit 1;
 select customers.city,
 sum(amount) as total_sales
 from sales
 inner join customers
 on sales.customer_id=customers.customer_id
 group by customers.city
 order by total_sales desc;
 
 select 
 month(sale_date) as month_number,
 sum(amount) as total_sales 
 from sales
 group by month(sale_date)
 order by month_number;
 
 select 
 customer_id,
 count(*) as total_customers
 from sales 
 group by customer_id
 having count(*) >1;
 
 select products.category,
 sum(sales.amount) as total_sales
 from sales
 inner join products 
 on sales.product_id=products.product_id
 group by products.category 
 order by total_sales desc;
 
 select 
 customers.name,
 sum(sales.amount) as total_spent
 from sales
 inner join customers
 on sales.customer_id=customers.customer_id
 group by customers.name
 order by total_spent desc
 limit 1;
 
 