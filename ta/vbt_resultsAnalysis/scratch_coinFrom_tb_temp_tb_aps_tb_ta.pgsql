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
    --after a single quote, grab everything until another single quote that's
    --followed by a comma. (if you don't include the last comma, it'll be greedy
    -- and take everything up to the last single quote)
    substring("Column" from '''(.*)'','     ) strat,
    -- after a single quote, a comma, a space, grab either the 5 or the 10
    substring("Column" from ''',\s(5|10)'   )  tp, 
    -- + will return one or more of the preceding
    substring("Column" from ''',\s(\d+)'   )  tp, 
    -- after comma, space, a 5 or a 10, comma space, grab everything until the next
    -- comma
    substring("Column" from ''', .*,\s(.*),'     )  sl,
    -- anything between a digit, comma, space and a comma
    substring("Column" from '\d,\s(.*),'     )  sl,
    substring("Column" from ' ''(.+USDT)'   )   symbol,
    substring("Column" from ' ''(.+)USDT'   )   coin,
    "Column"
FROM
    "tb_ta_231102_231219_aroonHTs"
    -- "tb_ta_231202_240121_aroonHTs_v2" 
    -- "tb_ta_231202_240118_aroonHTs_v2__wrongShorts"
WHERE 1=1
    -- AND substring("Column" from ''',\s([0-9])')  <> '5' 
    -- substring("Column" from ''',\s([0-9])')  <> '1'
    -- substring("Column" from '''(.*)'','    ) <> 'm_180_long'
    -- substring("Column" from '5,\s(.*),')  <> '1.5'
ORDER BY
    substring("Column" from ' ''(.+USDT)'   )
LIMIT
    5000
-- see also scratch_tb_aps_ta_count_distinct.pgsql    