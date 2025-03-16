-- see confirm_created_tables_combine.pgsql
SELECT table_name
  FROM information_schema.tables
 WHERE table_schema='public'
--    AND table_type='BASE TABLE'
-- and table_name LIKE '%_v2%'
 AND 
 (
-- table_name LIKE '%tb_aps_%usdt'
-- table_name LIKE '%_inSample'
-- table_name LIKE '%_preLive%'

--  OR
--  table_name LIKE '%tb_ta_%usdt'
--  table_name LIKE '%tb_ta_%usdt%'
--  table_name LIKE '%_oos'
--  OR
--  table_name LIKE 'tb_temp%_maxlast%wins'
--  table_name LIKE 'tb_aotp_%'
--  OR
--  table_name LIKE '%right%'
--  table_name LIKE 'tb_ta_%_usdt_right'
--  table_name LIKE 'tb_temp_5_1%'
--  table_name LIKE '%_1_628_maxlast%wins%'

-- tb_ta
-- SUBSTRING(table_name from 17 for 3) = '814' AND
-- RIGHT(table_name, 4) = 'usdt'

-- tb_aps (one extra char)
-- SUBSTRING(table_name from 18 for 3) = '814' AND
-- RIGHT(table_name, 4) = 'usdt'

-- tb_ta_right
-- SUBSTRING(table_name from 17 for 3) = '804' AND
-- RIGHT(table_name, 11) = '_usdt_right'
-- table_name LIKE '%tb_aps_%usdt'
table_name LIKE '%230913_231102_aroon%'

)
 ORDER BY 
    table_name
;
--vvvvvvvvvvvvvvvvvvvvvvvvvvvvv tb_aps
SELECT table_name FROM information_schema.tables WHERE table_schema='public'
 AND 
 (
  table_name LIKE '%tb_aps_%usdt'
  AND
  table_name NOT IN ('tb_aps_230201_230309_usdt', 'tb_aps_230302_230414_usdt', 'tb_aps_230401_230529_usdt',
                      'tb_aps_230401_230614_usdt','tb_aps_230429_230618_usdt', 'tb_aps_230524_23624_usdt')
  AND
  table_name NOT LIKE 'tb_aps_230519_2307%_usdt'
)
 ORDER BY table_name;
--vvvvvvvvvvvvvvvvvvvvvvvvvvvvv tb_ta_right
SELECT table_name FROM information_schema.tables WHERE table_schema='public'
 AND table_name LIKE '%tb_ta_%usdt_right'
 ORDER BY table_name;
--^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
DROP TABLE
"tb_aps_tb_ta_230923_231112_aroonHTs"

 ALTER TABLE  "tb_ta_tb_ta_230923_231112_aroonHTs"
 RENAME TO    "tb_ta_230923_231112_aroonHTs";
--  ALTER TABLE  tb_temp_9_1_628_maxlast_either_wins
--  RENAME TO     tb_temp_9_1_628_maxlast_wins;
--  ALTER TABLE tb_temp_8_1_628_maxlast_either_wins
--  RENAME TO    tb_temp_8_1_628_maxlast_wins;
-- -- {"command":"ALTER","rowCount":null,"oid":null,"rows":[],"fields":[],"_types":{"_types":{"arrayParser":{},"builtins":{"BOOL":16,"BYTEA":17,"CHAR":18,"INT8":20,"INT2":21,"INT4":23,"REGPROC":24,"TEXT":25,"OID":26,"TID":27,"XID":28,"CID":29,"JSON":114,"XML":142,"PG_NODE_TREE":194,"SMGR":210,"PATH":602,"POLYGON":604,"CIDR":650,"FLOAT4":700,"FLOAT8":701,"ABSTIME":702,"RELTIME":703,"TINTERVAL":704,"CIRCLE":718,"MACADDR8":774,"MONEY":790,"MACADDR":829,"INET":869,"ACLITEM":1033,"BPCHAR":1042,"VARCHAR":1043,"DATE":1082,"TIME":1083,"TIMESTAMP":1114,"TIMESTAMPTZ":1184,"INTERVAL":1186,"TIMETZ":1266,"BIT":1560,"VARBIT":1562,"NUMERIC":1700,"REFCURSOR":1790,"REGPROCEDURE":2202,"REGOPER":2203,"REGOPERATOR":2204,"REGCLASS":2205,"REGTYPE":2206,"UUID":2950,"TXID_SNAPSHOT":2970,"PG_LSN":3220,"PG_NDISTINCT":3361,"PG_DEPENDENCIES":3402,"TSVECTOR":3614,"TSQUERY":3615,"GTSVECTOR":3642,"REGCONFIG":3734,"REGDICTIONARY":3769,"JSONB":3802,"REGNAMESPACE":4089,"REGROLE":4096}},"text":{},"binary":{}},"RowCtor":null,"rowAsArray":true}

-- ;
-- ALTER TABLE  tb_aps_230411_23610_usdt 
-- RENAME TO    tb_aps_230411_230610_usdt;
ALTER TABLE "tb_aps_231102_231219_aroonHTs_v2" RENAME TO "tb_aps_231102_231219_aroonHTs_v2__wrongShorts";
ALTER TABLE "tb_aps_231112_240101_aroonHTs_v2" RENAME TO "tb_aps_231112_240101_aroonHTs_v2__wrongShorts";
ALTER TABLE "tb_aps_231122_240111_aroonHTs_v2" RENAME TO "tb_aps_231122_240111_aroonHTs_v2__wrongShorts";
ALTER TABLE "tb_aps_231202_240118_aroonHTs_v2" RENAME TO "tb_aps_231202_240118_aroonHTs_v2__wrongShorts";
ALTER TABLE "tb_ta_231102_231219_aroonHTs_v2" RENAME TO "tb_ta_231102_231219_aroonHTs_v2__wrongShorts";
ALTER TABLE "tb_ta_231112_240101_aroonHTs_v2" RENAME TO "tb_ta_231112_240101_aroonHTs_v2__wrongShorts";
ALTER TABLE "tb_ta_231122_240111_aroonHTs_v2" RENAME TO "tb_ta_231122_240111_aroonHTs_v2__wrongShorts";
ALTER TABLE "tb_ta_231202_240118_aroonHTs_v2" RENAME TO "tb_ta_231202_240118_aroonHTs_v2__wrongShorts";

-- select * 
-- from information_schema.tables 
-- ORDER BY table_name DESC

-- where table_schema = 
--   ( select distinct 'pg_temp_'
--     from pg_stat_activity 
--   )

--   select nspname from pg_namespace where oid  =  pg_my_temp_schema();
SELECT table_name
  FROM information_schema.tables
 WHERE table_schema='public'
--    AND table_type='BASE TABLE'
 AND 
table_name LIKE 'tb_%_aroon'

SELECT min("Entry Timestamp"), max("Entry Timestamp")  FROM tb_ta_230715_230903_aroon;
SELECT min("Entry Timestamp"), max("Entry Timestamp")  FROM tb_ta_230725_230913_aroon;
SELECT min("Entry Timestamp"), max("Entry Timestamp")  FROM tb_ta_230804_230923_aroon;
SELECT min("Entry Timestamp"), max("Entry Timestamp")  FROM tb_ta_230814_231003_aroon;
SELECT min("Entry Timestamp"), max("Entry Timestamp")  FROM tb_ta_230824_231013_aroon;
SELECT min("Entry Timestamp"), max("Entry Timestamp")  FROM tb_ta_230903_231023_aroon;
SELECT min("Entry Timestamp"), max("Entry Timestamp")  FROM tb_ta_230913_231102_aroon;
SELECT min("Entry Timestamp"), max("Entry Timestamp")  FROM "tb_ta_230913_231102_aroonHTs";

SELECT min("Start"), max("End")     FROM tb_aps_230913_231102_aroon;
SELECT min("Start"), max("End")     FROM tb_aps_230725_230913_aroon;
SELECT min("Start"), max("End")     FROM tb_aps_230804_230923_aroon;
SELECT min("Start"), max("End")     FROM tb_aps_230814_231003_aroon;
SELECT min("Start"), max("End")     FROM tb_aps_230824_231013_aroon;
SELECT min("Start"), max("End")     FROM tb_aps_230903_231023_aroon;
SELECT min("Start"), max("End")     FROM tb_aps_230913_231102_aroon;
SELECT min("Start"), max("End")     FROM "tb_aps_230913_231102_aroonHTs";


SELECT COUNT(*) as tb_ta_230715  FROM tb_ta_230715_230903_aroon;
SELECT COUNT(*) as tb_ta_230725  FROM tb_ta_230725_230913_aroon;
SELECT COUNT(*) as tb_ta_230804  FROM tb_ta_230804_230923_aroon;
SELECT COUNT(*) as tb_ta_230814  FROM tb_ta_230814_231003_aroon;
SELECT COUNT(*) as tb_ta_230824  FROM tb_ta_230824_231013_aroon;
SELECT COUNT(*) as tb_ta_230903  FROM tb_ta_230903_231023_aroon;
SELECT COUNT(*) as tb_ta_230913  FROM tb_ta_230913_231102_aroon;
SELECT  COUNT(*) as tb_aps_230715 FROM tb_aps_230715_230903_aroon;
SELECT  COUNT(*) as tb_aps_230725 FROM tb_aps_230725_230913_aroon;
SELECT  COUNT(*) as tb_aps_230804 FROM tb_aps_230804_230923_aroon;
SELECT  COUNT(*) as tb_aps_230814 FROM tb_aps_230814_231003_aroon;
SELECT  COUNT(*) as tb_aps_230824 FROM tb_aps_230824_231013_aroon;
SELECT  COUNT(*) as tb_aps_230903 FROM tb_aps_230903_231023_aroon;
SELECT  COUNT(*) as tb_aps_230913 FROM tb_aps_230913_231102_aroon;
SELECT  COUNT(*) as tb_aps_230913 FROM "tb_aps_230913_231102_aroonHTs";
SELECT  COUNT(*) as tb_aps_230913 FROM "tb_aps_231102_231219_aroonHTs_v2";
SELECT  "sn_stratToUse" , "sn_atrMultiplierTP" , "sn_atrMultiplierSL" ,   "vc_symbol"  
   ,   "Start"    ,         "End"         , "Period"  , "Start Value" ,     "End Value"      ,  "Total Return [%]"  FROM "tb_aps_231102_231219_aroonHTs_v2" LIMIT 200;
