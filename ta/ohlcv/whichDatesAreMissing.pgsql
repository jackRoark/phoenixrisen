-- select now() as start;
SELECT * 
FROM 
    generate_series('2024-03-16 12:05'::timestamp,
                    '2024-05-03 23:55', '5 minutes'
    ) as dates 
WHERE
    dates NOT IN (
                    SELECT 
                        to_timestamp(in_spacetime)
                    FROM
                        tb_ohlcv_phemex_usdt
                    WHERE
                        in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2024-03-16 12:05:00.00-00')
                        AND 
                        in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2024-05-03 23:55:00.00-00')
                        AND 
                        vc_symbol = 'API3USDT'
                )

ORDER BY 
    dates asc
        ;
-- select now() as end; 2024-04-26 22:20:00 2024-03-26 06:40:00