SELECT 
    ROUND(      MIN("Total Trades"                       )::DECIMAL, 1) as tt_min,
    mode()      WITHIN GROUP (ORDER BY "Total Trades")                  as mode,
    ROUND(      AVG("Total Trades"                      )::DECIMAL, 0)  as avg,
    ROUND(     (( mode()      WITHIN GROUP (ORDER BY "Total Trades")+MAX("Total Trades"))/2)::DECIMAL, 0) as "avgmodmax",
    ROUND(     (AVG("Total Trades")+MAX("Total Trades"))/2::DECIMAL, 0) as "avgavgmax",
    ROUND(      MAX("Total Trades"                       )::DECIMAL, 0) as max
FROM 
    "tb_aps_230509_230628_usdt"
WHERE
    Left("sn_stratToUse", 5) = 'quad_'