
CREATE OR REPLACE TABLE
`project-5e449c4f-8f77-431c-b28.data_engineering_pipeline.transactions_production`
AS

SELECT
    transaction_id,
    customer_id,
    product,
    quantity,
    unit_price,
    transaction_date,
    status,
    country,
    total_amount

FROM
`project-5e449c4f-8f77-431c-b28.data_engineering_pipeline.transactions_staging`

WHERE
    status = 'completed';
