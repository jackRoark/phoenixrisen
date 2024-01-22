-- WITH cte_ AS (
--     SELECT DISTINCT vc_symbol
--     FROM "tb_aps_231202_240118_aroonHTs_v2__wrongShorts"
-- )

-- SELECT DISTINCT
--     -- to_timestamp(in_spacetime),
--     --     *
--     tb_ohlcv_phemex_usdt.vc_symbol
-- FROM
--     tb_ohlcv_phemex_usdt
-- OUTER JOIN
--     cte_
-- ON
--     tb_ohlcv_phemex_usdt.vc_symbol = cte_.vc_symbol
-- WHERE
-- 	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-12-02 00:00:00.00-00')

SELECT DISTINCT
    -- to_timestamp(in_spacetime),
    --     *
    vc_symbol
FROM
    tb_ohlcv_phemex_usdt
WHERE
	in_spacetime >= EXTRACT(EPOCH FROM TIMESTAMP '2023-12-02 00:00:00.00-00')

AND NOT EXISTS(
    SELECT  1
    FROM "tb_aps_231202_240121_aroonHTs_v2"
    WHERE tb_ohlcv_phemex_usdt.vc_symbol = vc_symbol
)

-- ORDER BY 
--     in_spacetime DESC
-- LIMIT 4;

-- what trying to see if the coins that were excluded from SELECT_topCoinsUSDT.pgsql, 
-- and thus not included in tb_aps.., actually looked bad on the chart. I'm not 
-- sure I'm seeing anything..maybe a little less volatility