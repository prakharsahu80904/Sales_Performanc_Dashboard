CREATE TABLE SALES_DATA (
    order_id NUMBER(10) PRIMARY KEY,
    order_date DATE,
    customer_id NUMBER(10),
    product_category VARCHAR2(50),
    region VARCHAR2(30),
    quantity NUMBER(10),
    unit_price NUMBER(10,2),
    discount NUMBER(5,2),
    payment_method VARCHAR2(30),
    delivery_days NUMBER(5),
    customer_rating NUMBER(3,1),
    revenue NUMBER(12,2)
);