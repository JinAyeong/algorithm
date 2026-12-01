select
    *
from tips
group by day
having max(tip + total_bill) = tip + total_bill