SELECT 
    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    tb_ta_220913_230123
WHERE   
    --trio_short_rrr	2.00	8.10	LTC	88.6	35	34.77	6.37
    -- quad_short_grrr	7.00	7.10	CHZ	85.7	14	57.15
    "Column" = '(''quad_short_grrr'', 7, 7.1, ''CHZ'')'
ORDER BY 
    inDate