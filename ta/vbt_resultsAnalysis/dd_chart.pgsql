SELECT 
    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    tb_ta_220913_230123
WHERE   
    --trio_short_rrr	2.00	8.10	LTC	88.6	35	34.77	6.37
    "Column" = '(''trio_long_ggg'', 5, 6.1, ''FTM'')'
ORDER BY 
    inDate