with CTE as

    SELECT         
        to_timestamp(in_spacetime/1000),
        in_spacetime,
        -- lag(to_timestamp(in_spacetime/1000),1)  OVER (ORDER BY in_spacetime ASC) AS previous_spacetime,
        lag(in_spacetime, 1)  OVER (ORDER BY in_spacetime ASC) AS previous_spacetime,
        vc_coin,
        dp_open

    FROM   
        tb_ohlcv_test
    WHERE
        vc_coin = 'inj'
        AND
        -- ts_opened > '2022-07-29'
        in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
        '2022-05-30 09:15:00.00-00') * 1000
    ORDER BY
        vc_coin, in_spacetime asc
    LIMIT 5    

SELECT
FROM cte_
WHERE 
    previous_spacetime <> in_spacetime