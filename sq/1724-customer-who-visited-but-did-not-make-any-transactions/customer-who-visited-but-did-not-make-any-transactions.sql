#   Whenever we are using aggregate functions  the columns before function will be used in group by

select v.customer_id, count(v.visit_id) as count_no_trans
from visits v
left join Transactions t
on t.visit_id=v.visit_id
where t.transaction_id is null
group by v.customer_id
