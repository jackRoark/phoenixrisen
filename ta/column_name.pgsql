SELECT column_name
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_ta_230519_230708_usdt'
; 
SELECT column_name
FROM information_schema.columns 
WHERE table_schema = 'public'
AND table_name   = 'tb_aps_230519_230708_usdt'
; 
-- SELECT * FROM tb_temp_6_1_628_maxlast   WHERE substring(tb_temp_6_1_628_maxlast.strat       from ' ''(.+)USDT') = 'WOO' LIMIT 200;
-- SELECT * FROM tb_temp_7_1               WHERE substring(tb_temp_7_1.strat                   from ' ''(.+)USDT') = 'WOO' LIMIT 200;
-- SELECT * FROM tb_aps_230509_230628_usdt WHERE substring(tb_aps_230509_230628_usdt.vc_symbol from '(.+)USDT')    = 'WOO'  ORDER BY "sn_stratToUse" LIMIT 400;

SELECT * FROM "tb_aps_231013_231202_aroonHTs" LIMIT 2;
SELECT * FROM "tb_ta_231013_231202_aroonHTs" LIMIT 7;