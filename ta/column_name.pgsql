SELECT column_name
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_aps_231202_240121_aroonHTs_v2'
; 
SELECT column_name
FROM information_schema.columns 
WHERE table_schema = 'public'
AND table_name   = 'tb_ta_231202_240121_aroonHTs_v2'
; 
-- SELECT * FROM tb_temp_6_1_628_maxlast   WHERE substring(tb_temp_6_1_628_maxlast.strat       from ' ''(.+)USDT') = 'WOO' LIMIT 200;
-- SELECT * FROM tb_temp_7_1               WHERE substring(tb_temp_7_1.strat                   from ' ''(.+)USDT') = 'WOO' LIMIT 200;
-- SELECT * FROM tb_aps_230509_230628_usdt WHERE substring(tb_aps_230509_230628_usdt.vc_symbol from '(.+)USDT')    = 'WOO'  ORDER BY "sn_stratToUse" LIMIT 400;

SELECT * FROM "tb_aps_231202_240121_aroonHTs_v2" LIMIT 200;
SELECT * FROM "tb_ta_231202_240121_aroonHTs_v2" LIMIT 7;
SELECT DISTINCT "vc_symbol" FROM "tb_aps_231202_240121_aroonHTs_v2" LIMIT 7;


SELECT * FROM "tb_aps_231202_240121_aroonHTs_v2" ORDER BY "sn_stratToUse",	"vc_symbol", "sn_atrMultiplierTP",	"sn_atrMultiplierSL"  LIMIT 200;