select
    Prices.product_id,
    ifnull(round(sum(Prices.price * UnitsSold.units) / sum(UnitsSold.units), 2), 0)
    as average_price
from Prices
left join UnitsSold
    on (UnitsSold.purchase_date between Prices.start_date and Prices.end_date)
    and Prices.product_id = UnitsSold.product_id
group by Prices.product_id
order by product_id;