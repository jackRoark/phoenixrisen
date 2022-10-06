SELECT *
FROM tb_orders
WHERE 
    -- index >= 793*2 --the index from tb_trades
    "Timestamp" >= '2022-09-06 02:05:00'
 
    /*
    SELECT column_name--, data_type
  FROM information_schema.columns
 WHERE table_schema = 'public'
   AND table_name   = 'tb_orders'
   */