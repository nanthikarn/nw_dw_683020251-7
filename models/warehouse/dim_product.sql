select distinct
    row_number() over (order by products.product_id) as product_key,
    products.product_id,
    products.supplier_id,
    coalesce(suppliers.supplier_company, 'N/A') as supplier_company,
    products.product_code,
    products.product_name,
    products.description,
    products.standard_cost,
    products.list_price,
    products.reorder_level,
    products.target_level,
    products.quantity_per_unit,
    products.discontinued,
    products.minimum_reorder_quantity,
    products.category,
    products.attachments
from {{ ref('stg_products') }} as products
left join {{ ref('stg_suppliers') }} as suppliers
    on products.supplier_id = suppliers.supplier_id