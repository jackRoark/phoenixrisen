-- not sure if I'm going to use this
-- see winnerCommonalities.pgsql.sql
SELECT 
    "Total Trades" TT, 
    COUNT("Total Trades") as numocc
FROM
-- tb_aps_230201_230309_usdt
-- tb_aps_230201_230501_usdt
tb_aps_230301_230524_usdt
-- tb_aps_230302_230414_usdt
-- tb_aps_230322_230511_usdt
-- tb_aps_230401_230529_usdt
-- tb_aps_230401_230614_usdt
-- tb_aps_230411_23610_usdt
-- tb_aps_230429_230618_usdt
-- tb_aps_230509_230628_usdt
-- tb_aps_230519_230701_usdt
-- tb_aps_230519_230708_usdt
-- tb_aps_230519_230716_usdt
-- tb_aps_230524_23624_usdt
GROUP BY
    "Total Trades"
ORDER BY
    tt, 
    numocc DESC

SELECT
    "sn_stratToUse" AS stratToUse,
    COUNT("sn_stratToUse") as numocc
FROM
-- tb_aps_230201_230309_usdt
-- tb_aps_230201_230501_usdt
tb_aps_230301_230524_usdt
-- tb_aps_230302_230414_usdt
-- tb_aps_230322_230511_usdt
-- tb_aps_230401_230529_usdt
-- tb_aps_230401_230614_usdt
-- tb_aps_230411_23610_usdt
-- tb_aps_230429_230618_usdt
-- tb_aps_230509_230628_usdt
-- tb_aps_230519_230701_usdt
-- tb_aps_230519_230708_usdt
-- tb_aps_230519_230716_usdt
-- tb_aps_230524_23624_usdt
GROUP BY
    "sn_stratToUse"
ORDER BY
    stratToUse, 
    numocc DESC