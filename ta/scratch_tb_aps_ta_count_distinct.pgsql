
-- SELECT *
-- FROM tb_aps_230516_230705_usdt 
-- LIMIT 3;
-- SELECT *
-- FROM tb_ta_230516_230705_usdt WHERE "Column" = '(''trio_long_rgg'', 2, 8, ''1INCHUSDT'')'
-- LIMIT 3;
-- WHERE 
-- vc_symbol LIKE '%PEPE%' 
-- --     "PnL" = 2.021134819648765

-- --     select 149 /(149 +37)::decimal,  149 +37

-- -- SELECT "Column"
-- -- -- FROM tb_ta_230322_230511_usdt
-- -- FROM tb_ta_230401_230614_usdt 
-- -- WHERE substring("Column" from ' ''(.+USDT)') LIKE '%CVX%'

-- SELECT COUNT(DISTINCT vc_symbol)                              FROM tb_aps_230516_230705_usdt;
-- SELECT COUNT(DISTINCT vc_symbol)                              FROM tb_aps_230526_230715_usdt;
-- SELECT COUNT(DISTINCT vc_symbol)                              FROM tb_aps_230605_230725_usdt;
-- SELECT COUNT(DISTINCT vc_symbol)                              FROM tb_aps_230615_230804_usdt;
-- SELECT COUNT(DISTINCT vc_symbol)                              FROM tb_aps_230625_230814_usdt;
-- SELECT COUNT(DISTINCT substring("Column" from ' ''(.+USDT)')) FROM  tb_ta_230516_230705_usdt;
-- SELECT COUNT(DISTINCT substring("Column" from ' ''(.+USDT)')) FROM  tb_ta_230526_230715_usdt;
-- SELECT COUNT(DISTINCT substring("Column" from ' ''(.+USDT)')) FROM  tb_ta_230605_230725_usdt;
-- SELECT COUNT(DISTINCT substring("Column" from ' ''(.+USDT)')) FROM  tb_ta_230615_230804_usdt;
-- SELECT COUNT(DISTINCT substring("Column" from ' ''(.+USDT)')) FROM  tb_ta_230625_230814_usdt;

-- WHERE
--     substring("Column" from ' ''(.+USDT)') NOT IN 
--     (
--     SELECT
--         DISTINCT substring("Column" from ' ''(.+USDT)')
--     FROM
--         tb_ta_230401_230614_usdt
--     )

-- SELECT
--     DISTINCT substring("Column" from ' ''(.+USDT)') 
-- FROM
--     tb_ta_230509_230628_usdt
-- WHERE
--     substring("Column" from ' ''(.+USDT)') NOT IN 
--     (
--     SELECT
--         DISTINCT substring("Column" from ' ''(.+USDT)')
--     FROM
--         tb_ta_230322_230511_usdt
--     )
--     SELECT COUNT(*) tb_ta_230509_230628_usdt FROM tb_ta_230509_230628_usdt;--501005 --157
--     SELECT COUNT(*) tb_ta_230519_230716_usdt FROM tb_ta_230519_230716_usdt;--608588
--     SELECT COUNT(*) tb_ta_230322_230511_usdt FROM tb_ta_230322_230511_usdt;--461035 --141
--     SELECT COUNT(*) tb_ta_230401_230529_usdt FROM tb_ta_230401_230529_usdt;--516947
--     SELECT COUNT(*) tb_ta_230625_230814_usdt FROM tb_ta_230201_230501_usdt;--582789



-- 05	16	07	05
-- 05	26	07	15
-- 06	05	07	25
-- 06	15	08	04
-- 06	25	08	14

-- SELECT COUNT(*) FROM tb_aps_230516_230705_usdt;
-- SELECT COUNT(*) FROM tb_aps_230526_230715_usdt;
-- SELECT COUNT(*) FROM tb_aps_230605_230725_usdt;
-- SELECT COUNT(*) FROM tb_aps_230615_230804_usdt;
-- SELECT COUNT(*) FROM tb_aps_230625_230814_usdt;

--  SELECT COUNT(*) FROM tb_ta_230516_230705_usdt;
--  SELECT COUNT(*) FROM tb_ta_230526_230715_usdt;
--  SELECT COUNT(*) FROM tb_ta_230605_230725_usdt;
--  SELECT COUNT(*) FROM tb_ta_230615_230804_usdt;
--  SELECT COUNT(*) FROM tb_ta_230625_230814_usdt;

-- SELECT COUNT(*) as tb_temp_6_1_628_maxlast_wins FROM tb_temp_6_1_628_maxlast_wins;--1114
-- SELECT COUNT(*) as tb_temp_6_1_628_maxlast_wins FROM tb_temp_6_1_628_maxlast_wins WHERE ;--1114
-- SELECT COUNT(*) as tb_temp_6_1_501_maxlast_wins FROM tb_temp_6_1_501_maxlast_wins;--653
-- SELECT COUNT(*) as tb_temp_6_1_705_maxlast_wins FROM tb_temp_6_1_705_maxlast_wins;--1048
-- SELECT COUNT(*) as tb_temp_6_1_715_maxlast_wins FROM tb_temp_6_1_715_maxlast_wins;--1019
-- SELECT COUNT(*) as tb_temp_6_1_804_maxlast_wins FROM tb_temp_6_1_804_maxlast_wins;--923
-- ;
-- SELECT COUNT(*) as tb_temp_7_1_628_maxlast_wins FROM tb_temp_7_1_628_maxlast_wins;--;--707
-- SELECT COUNT(*) as tb_temp_7_1_705_maxlast_wins FROM tb_temp_7_1_705_maxlast_wins;--;--663
-- SELECT COUNT(*) as tb_temp_7_1_501_maxlast_wins FROM tb_temp_7_1_501_maxlast_wins;--447
-- SELECT COUNT(*) as tb_temp_7_1_715_maxlast_wins FROM tb_temp_7_1_715_maxlast_wins;--674 
-- ;
-- SELECT COUNT(*) as tb_temp_8_1_628_maxlast_either_wins FROM tb_temp_8_1_628_maxlast_either_wins;--397
-- SELECT COUNT(*) as tb_temp_8_1_501_maxlast_wins FROM tb_temp_8_1_501_maxlast_wins;--239
-- SELECT COUNT(*) as tb_temp_8_1_610_maxlast_wins FROM tb_temp_8_1_610_maxlast_wins;--
-- SELECT COUNT(*) as tb_temp_8_1_511_maxlast_wins FROM tb_temp_8_1_511_maxlast_wins;--
-- SELECT COUNT(*) as tb_temp_8_1_705_maxlast_wins FROM tb_temp_8_1_705_maxlast_wins;--
-- SELECT COUNT(*) as tb_temp_8_1_715_maxlast_wins FROM tb_temp_8_1_715_maxlast_wins;--
-- SELECT COUNT(*) as tb_temp_8_1_725_maxlast_wins FROM tb_temp_8_1_725_maxlast_wins;--
-- SELECT COUNT(*) as tb_temp_8_1_804_maxlast_wins FROM tb_temp_8_1_804_maxlast_wins;--

-- SELECT COUNT(*) as tb_temp_9_1_705_maxlast_wins FROM tb_temp_9_1_705_maxlast_wins;--
-- SELECT COUNT(*) as tb_temp_9_1_715_maxlast_wins FROM tb_temp_9_1_715_maxlast_wins;--
-- SELECT COUNT(*) as tb_temp_9_1_725_maxlast_wins FROM tb_temp_9_1_725_maxlast_wins;--
-- SELECT COUNT(*) as tb_temp_9_1_705_maxlast_wins FROM tb_temp_6_1_814_maxlast_wins;
-- SELECT COUNT(*) as tb_temp_9_1_715_maxlast_wins FROM tb_temp_7_1_814_maxlast_wins;
-- SELECT COUNT(*) as tb_temp_9_1_725_maxlast_wins FROM tb_temp_8_1_814_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_501_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_610_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_511_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_628_maxlast_either_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_705_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_715_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_725_maxlast_wins;

-- SELECT COUNT(DISTINCT coin) FROM tb_temp_5_1_804_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_6_1_804_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_7_1_804_maxlast_wins;
-- SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_804_maxlast_wins;

SELECT COUNT(DISTINCT coin) FROM tb_temp_5_1_501_maxlast_wins;
SELECT COUNT(DISTINCT coin) FROM tb_temp_6_1_814_maxlast_wins;
SELECT COUNT(DISTINCT coin) FROM tb_temp_7_1_814_maxlast_wins;
SELECT COUNT(DISTINCT coin) FROM tb_temp_8_1_814_maxlast_wins;

SELECT 
    coin, COUNT(coin) AS NumOccurrences
FROM
tb_temp_7_1_725_maxlast_wins
-- tb_temp_8_1_725_maxlast_wins
-- tb_temp_9_1_725_maxlast_wins

    -- tb_temp_5_1_804_maxlast_wins        tb_628
    -- tb_temp_6_1_804_maxlast_wins        tb_628
    -- tb_temp_7_1_804_maxlast_wins        tb_628
    -- tb_temp_8_1_804_maxlast_wins        tb_628

    -- tb_temp_5_1_814_maxlast_wins        tb_628
    -- tb_temp_6_1_814_maxlast_wins        tb_628
    -- tb_temp_7_1_814_maxlast_wins        tb_628
    -- tb_temp_8_1_814_maxlast_wins        tb_628

LEFT JOIN
    tb_aps_230615_230804_usdt tbaps
    -- tb_aps_230625_230814_usdt tbaps
ON --match the 4 parts of the strat
    substring(tb_628.strat from ''',\s([0-9])')  = tbaps."sn_atrMultiplierTP"::text
AND
    substring(tb_628.strat from '([0-9]), ''')   = tbaps."sn_atrMultiplierSL"::text
AND
    substring(tb_628.strat from '''(.*)'','    ) = tbaps."sn_stratToUse"
AND
    substring(tb_628.strat from ' ''(.+USDT)')   = tbaps."vc_symbol"
WHERE
    1=1 
    -- AND  tbaps."sn_atrMultiplierTP" >= 3 
    -- AND  tbaps."sn_atrMultiplierSL" <= 6
    -- AND "Total Trades" >= 11
        AND SUBSTRING(tbaps."sn_stratToUse" , 1, 9) = 'quad_long' 
    -- AND SUBSTRING(tbaps."sn_stratToUse" , 1, 10) = 'quad_short' 
GROUP BY 
    coin
ORDER BY
    NumOccurrences DESC;

select * from tb_aps_230201_230501_usdt
WHERE 
vc_symbol = 'RENUSDT' AND
 "sn_stratToUse" = 'quad_short_rrrr' 
 
 and
"sn_atrMultiplierTP"	= '2' and "sn_atrMultiplierSL" = '2'
limit 10

select DISTINCT "Total Return [%]" from tb_aps_230201_230501_usdt
WHERE 
vc_symbol = 'RENUSDT'