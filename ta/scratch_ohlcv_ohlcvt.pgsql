SELECT 

    to_timestamp(in_spacetime/1000),
        *
FROM
    tb_ohlcv -- !!!
ORDER BY 
    in_spacetime DESC
LIMIT 4;

SELECT 

    to_timestamp(in_spacetime),
        *
FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-12-02 00:00:00.00-00')
ORDER BY 
    in_spacetime DESC
LIMIT 4;

--  tb_ta_230201_230309_usdt and tb_aps_230201_230309_usdt 
;
--  SELECT 
--     *
-- FROM
--     tb_ta_230201_230309_usdt 
-- LIMIT 200;

SELECT 
    DISTINCT vc_symbol
FROM
    tb_aps_230201_230309_usdt
ORDER BY
    vc_symbol
LIMIT
    3;
---------------- old usd
--  SELECT 
--     *
-- FROM
--     tb_ta_220913_221109
-- LIMIT 200;

SELECT 
    *--DISTINCT vc_coin
FROM
    tb_aps_220913_221109
ORDER BY
    vc_coin
LIMIT
    3;
-----------**-----------
SELECT 
    DISTINCT vc_symbol
FROM
    tb_aps_230201_230309_usdt
ORDER BY
    vc_symbol;

SELECT 
    DISTINCT vc_symbol
FROM
    tb_aps_230407_230520_usdt
ORDER BY
    vc_symbol;

SELECT 
    DISTINCT vc_symbol
FROM
    tb_aps_230201_230501_usdt
ORDER BY
    vc_symbol;
----*****------------------------------------
SELECT 
    DISTINCT vc_symbol
FROM
    tb_aps_230201_230309_usdt
ORDER BY
    vc_symbol;
SELECT 
    min("Start") as ts_min,
    max("End") as ts_max
FROM
    tb_aps_230201_230501_usdt;
SELECT 
    min("Start") as ts_min,
    max("End") as ts_max
FROM
    tb_aps_230407_230520_usdt
;
see also D:\_\gitRepos\phoenixRisen\ta\vbt_resultsAnalysis\scratch_checkTables_ta_aps_max_min.pgsql

SELECT column_name, data_type 
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_aps_230301_230524_usdt'    