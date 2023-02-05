-- 2022-09-13T00:00:00+00:00	2023-01-25T13:55:00+00:00

SELECT * 
FROM 
    generate_series('2022-09-13 00:00'::timestamp,
                    '2023-02-03 23:55', '5 minutes'
    ) as dates 
WHERE
    dates NOT IN (
                    SELECT 
                        to_timestamp(in_spacetime/1000)
                    FROM
                        tb_ohlcv 
                    WHERE
                        in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2022-09-13 00:00:00.00-00') * 1000
                        AND 
                        in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2023-02-03 23:55:00.00-00') * 1000
                        AND 
                        vc_coin = '1000LEVER'
                )   
ORDER BY 
    dates asc
        ;