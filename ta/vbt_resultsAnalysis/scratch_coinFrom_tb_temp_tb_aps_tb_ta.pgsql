-- get a space, a single quote, and .+ followed by usdt included in return
-- get a space, a single quote, and .+ followed by usdt excluded in return
-- SELECT 
--     substring(strat from ' ''(.+USDT)') , 
--     substring(strat from ' ''(.+)USDT') , 
--     strat 
-- FROM tb_temp_8_1_913_maxlast_wins LIMIT 10;
-- e

-- SELECT * FROM tb_temp_6_1_913_maxlast_wins;

-- SELECT * FROM tb_temp_7_1_913_maxlast_wins;

-- SELECT "sn_stratToUse" , 
--     -- "sn_atrMultiplierTP", "sn_atrMultiplierSL", 
--     vc_symbol, 
--     substring(vc_symbol from '(.+)USDT'), 
--     REPLACE(vc_symbol, 'USDT', '')
-- FROM tb_aps_230804_230923_usdt LIMIT 100

-- tags: regex, sub substring, pgsql sql string function fn fns

-- ex: ('m_180_long', 5, 1.5, '1INCHUSDT')
-- because I wanted to find 5 tp and 1.5 sl only in ta\tb_tradesAll_USDT.pgsql
SELECT
    substring("Column" from '''(.*)'','    ) strat,
    substring("Column" from ''',\s(5|10)')  tp, 
    substring("Column" from '5,\s(.*),')  sl,
    substring("Column" from ' ''(.+USDT)')   symbol
FROM
    "tb_ta_231202_240121_aroonHTs_v2" 
WHERE 1=1
    AND substring("Column" from ''',\s([0-9])')  <> '5' 
    
    -- substring("Column" from ''',\s([0-9])')  <> '1'
    -- substring("Column" from '''(.*)'','    ) <> 'm_180_long'
    -- substring("Column" from '5,\s(.*),')  <> '1.5'

LIMIT
    50
-- see also scratch_tb_aps_ta_count_distinct.pgsql    