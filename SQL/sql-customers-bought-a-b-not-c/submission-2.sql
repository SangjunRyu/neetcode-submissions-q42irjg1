select c.customer_id, c.customer_name
from customers c
where not exists
(
    select 1 from orders o
    where o.customer_id = c.customer_id
    and product_name = 'C'
)
and exists
(
    select 1 from orders o
    where o.customer_id = c.customer_id
    and product_name = 'A'
)
and exists
(
    select 1 from orders o
    where o.customer_id = c.customer_id
    and product_name = 'B'
)
order by customer_name