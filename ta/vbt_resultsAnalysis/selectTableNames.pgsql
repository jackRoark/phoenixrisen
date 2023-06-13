-- see confirm_created_tables_combine.pgsql
SELECT table_name
  FROM information_schema.tables
 WHERE table_schema='public'
--    AND table_type='BASE TABLE'
 AND 
 (
 table_name LIKE '%tb_aps_%usdt'
--  table_name LIKE '%_inSample'
--  table_name LIKE '%_preLive%'

 OR
 table_name LIKE '%tb_ta_%usdt'
--  table_name LIKE '%_oos'
)
 ORDER BY 
    table_name

;
ALTER TABLE  tb_ta_230407_230520_usdt 
RENAME TO   "tb_ta_230301_230524_usdt"
;
ALTER TABLE  tb_aps_230407_230520_usdt 
RENAME TO   "tb_aps_230301_230524_usdt"
