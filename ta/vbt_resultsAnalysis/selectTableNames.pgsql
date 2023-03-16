-- see confirm_created_tables_combine.pgsql
SELECT table_name
  FROM information_schema.tables
 WHERE table_schema='public'
--    AND table_type='BASE TABLE'
 AND 
 (
 table_name LIKE '%tb_aps%'
--  table_name LIKE '%_inSample'
--  table_name LIKE '%_preLive%'

 OR
 table_name LIKE '%tb_ta%'
--  table_name LIKE '%_oos'
)
--  ORDER BY 
--     table_name


-- ALTER TABLE  tb_ta_220531_221022 
-- RENAME TO   "tb_ta_220531_221022_inSample"
