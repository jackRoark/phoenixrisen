-- select now() as start;
SELECT * 
FROM 
    generate_series('2023-11-25 12:05'::timestamp,
                    '2024-02-01 23:55', '5 minutes'
    ) as dates 
WHERE
    dates NOT IN (
                    SELECT 
                        to_timestamp(in_spacetime)
                    FROM
                        tb_ohlcv_phemex_usdt
                    WHERE
                        in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2023-11-25 12:05:00.00-00')
                        AND 
                        in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP 
                            '2024-02-01 23:55:00.00-00')
                        AND 
                        vc_symbol IN (
-- 'BEAMUSDT',
-- 'KASUSDT',
-- 'PYTHUSDT',
'EGLDUSDT'
)
                )
ORDER BY 
    dates asc
        ;
-- select now() as end;