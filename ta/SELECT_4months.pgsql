--from SELECT.pgsql
SELECT 
    *
FROM
    tb_ohlcv 
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        -- '2022-05-30 09:15:00.00-00') * 1000
        '2022-09-07 09:20:00.00-00') * 1000
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-09-30 07:20:00.00-00') * 1000--check groupDate.pgsql
-- AND
--     vc_coin IN(
--         SELECT vc_coin
--         FROM "tb_allParamsStats"
--         WHERE "Total Return [%]" > 0
--     )

ORDER BY
    in_spacetime desc
;
