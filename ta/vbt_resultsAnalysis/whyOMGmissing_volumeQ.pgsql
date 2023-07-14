
SELECT 
    to_timestamp(min(in_spacetime)),
    to_char(avg(dp_volume)*6*24*30, '99,999,999.'),
    to_char(avg(dp_turnover)*6*24*30, '99,999,999.')
FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-02-01 00:00:00.00-00')
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-03-01 23:55:00.00-00')
AND
    vc_symbol = 'OMGUSDT'
GROUP BY
    vc_symbol
LIMIT
    40;
SELECT 
    to_timestamp(min(in_spacetime)),
    to_char(avg(dp_volume)*6*24*30, '99,999,999.'),
    to_char(avg(dp_turnover)*6*24*30, '99,999,999.')
FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-03-01 00:00:00.00-00')
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-04-01 23:55:00.00-00')
AND
    vc_symbol = 'OMGUSDT'
GROUP BY
    vc_symbol
LIMIT
    40;
SELECT 
    to_timestamp(min(in_spacetime)),
    to_char(avg(dp_volume)*6*24*30, '99,999,999.'),
    to_char(avg(dp_turnover)*6*24*30, '99,999,999.')
FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-04-01 00:00:00.00-00')
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-05-01 23:55:00.00-00')
AND
    vc_symbol = 'OMGUSDT'
GROUP BY
    vc_symbol
LIMIT
    40;
SELECT 
    to_timestamp(min(in_spacetime)),
    to_char(avg(dp_volume)*6*24*30, '99,999,999.'),
    to_char(avg(dp_turnover)*6*24*30, '99,999,999.')
FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-05-01 00:00:00.00-00')
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-06-01 23:55:00.00-00')
AND
    vc_symbol = 'OMGUSDT'
GROUP BY
    vc_symbol
LIMIT
    40;
SELECT 
    to_timestamp(min(in_spacetime)),
    to_char(avg(dp_volume)*6*24*30, '99,999,999.'),
    to_char(avg(dp_turnover)*6*24*30, '99,999,999.')
FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-06-01 00:00:00.00-00')
AND 
	in_spacetime <= EXTRACT(EPOCH FROM TIMESTAMP '2023-07-01 23:55:00.00-00')
AND
    vc_symbol = 'OMGUSDT'
GROUP BY
    vc_symbol
LIMIT
    40;

but then again it would've only been excluded if I had run SELECT_topCoinsUSDT.pgsql
at the time...iow, if I ran vectorbt at time of low turnover for this coin 