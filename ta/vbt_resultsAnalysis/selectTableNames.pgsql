-- see confirm_created_tables_combine.pgsql
SELECT table_name
  FROM information_schema.tables
 WHERE table_schema='public'
--    AND table_type='BASE TABLE'
 AND 
 table_name LIKE '%tb_aps%'
 OR
 table_name LIKE '%tb_ta%'

 ORDER BY 
    table_name
 LIMIT 100;

