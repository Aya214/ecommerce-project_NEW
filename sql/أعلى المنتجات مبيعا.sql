SELECT

    p.product_name,

    SUM(f.quantity) AS total_quantity

FROM dw.fact_orders f

JOIN dw.dim_products p
ON f.product_id = p.product_id

GROUP BY p.product_name

ORDER BY total_quantity DESC

LIMIT 10;