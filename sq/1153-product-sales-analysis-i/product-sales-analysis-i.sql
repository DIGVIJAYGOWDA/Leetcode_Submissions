# Write your MySQL query statement below
Select pt.product_name as product_name,st.year as year,st.price as price from Sales st
left join Product pt on st.product_id = pt.product_id