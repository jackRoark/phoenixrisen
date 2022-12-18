SELECT     
    to_timestamp(min(in_spacetime)/1000) as dateFirstBar, --<----------------------------------the min is in here
    vc_coin
FROM
    tb_ohlcv 
GROUP BY
    vc_coin
-- HAVING
-- 	min(in_spacetime) > EXTRACT(EPOCH FROM TIMESTAMP 
--         '2021-01-02 18:55:00.00-00') * 1000
ORDER BY
    dateFirstBar DESC
LIMIT 500 