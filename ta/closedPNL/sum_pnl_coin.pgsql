SELECT 
    vc_symbol, 
    ROUND(SUM(dp_pnlrealised)::DECIMAL,2) as pnl_sum,
    COUNT(dp_pnlrealised),
    ROUND((SUM(dp_pnlrealised)/COUNT(dp_pnlrealised))::DECIMAL,2) as pnl_avg
-- FROM tb_txsClosedPNL WHERE ts_opened > '2022-10-27'
FROM tb_txsClosedPNL WHERE ts_opened > '2022-10-15' and ts_opened < '2022-10-27'
GROUP BY
    vc_symbol
ORDER BY
     pnl_avg DESC
;
SELECT * FROM tb_txsClosedPNL WHERE vc_symbol = 'DYDXUSD' and ts_opened > '2022-10-15' and ts_opened < '2022-10-27' and dp_pnlrealised > 0;
SELECT * FROM tb_txsClosedPNL WHERE vc_symbol = 'DYDXUSD' and ts_opened > '2022-10-15' and ts_opened < '2022-10-27' and dp_pnlrealised < 0;

SELECT 
    ROUND(SUM(dp_pnlrealised)::DECIMAL,2) as pnl_sum_inNoBadCoins,
    COUNT(dp_pnlrealised),
    ROUND((SUM(dp_pnlrealised)/COUNT(dp_pnlrealised))::DECIMAL,2) as pnl_avg
-- FROM tb_txsClosedPNL WHERE ts_opened > '2022-10-26'
FROM tb_txsClosedPNL WHERE ts_opened > '2022-10-15' and ts_opened < '2022-10-27'

AND dp_pnlrealised > 0