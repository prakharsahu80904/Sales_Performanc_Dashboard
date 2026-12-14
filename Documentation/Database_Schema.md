# Database Schema – Sales Performance Dashboard

## Database Table: SALES_DATA

The project uses one main table named SALES_DATA.

| Column Name | Data Type | Description |
|---|---|---|
| order_id | NUMBER | Unique order ID |
| order_date | DATE | Order date |
| customer_id | NUMBER | Customer ID |
| product_category | VARCHAR2 | Product category |
| region | VARCHAR2 | Sales region |
| quantity | NUMBER | Quantity sold |
| unit_price | NUMBER | Price per unit |
| discount | NUMBER | Discount |
| payment_method | VARCHAR2 | Payment method |
| delivery_days | NUMBER | Delivery time |
| customer_rating | NUMBER | Customer rating |
| revenue | NUMBER | Total sales revenue |

## Schema Structure

SALES_DATA
- order_id
- order_date
- customer_id
- product_category
- region
- quantity
- unit_price
- discount
- payment_method
- delivery_days
- customer_rating
- revenue

## Conclusion

The SALES_DATA table stores all 5000 retail sales records and is used for sales analysis through Oracle SQL and Power BI.