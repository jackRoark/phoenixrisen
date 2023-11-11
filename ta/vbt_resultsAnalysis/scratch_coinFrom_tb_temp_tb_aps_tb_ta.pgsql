-- get a space, a single quote, and .+ followed by usdt included in return
-- get a space, a single quote, and .+ followed by usdt excluded in return
SELECT 
    substring(strat from ' ''(.+USDT)') , 
    substring(strat from ' ''(.+)USDT') , 
    strat 
FROM tb_temp_8_1_913_maxlast_wins;
-- e

-- SELECT * FROM tb_temp_6_1_913_maxlast_wins;

-- SELECT * FROM tb_temp_7_1_913_maxlast_wins;

SELECT "sn_stratToUse" , "sn_atrMultiplierTP", "sn_atrMultiplierSL", 
    vc_symbol, 
    substring(vc_symbol from '(.+)USDT'), 
    REPLACE(vc_symbol, 'USDT', '')
FROM tb_aps_230804_230923_usdt LIMIT 100