-- starting date for update
-- delete incomplete day and make that the start date
-- I found which date near the end still had 129 results
SELECT 
    to_timestamp(in_spacetime/1000),
    *
FROM
    tb_ohlcv 
WHERE
	in_spacetime > EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-08-08 18:55:00.00-00') * 1000
ORDER BY
    in_spacetime ASC
LIMIT 200 

;


-- DELETE FROM --safetyIsOn
--     tb_ohlcv WHERE
-- 	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
--         '2022-08-08 19:00:00.00-00') * 1000