SELECT LEFT("Entry Timestamp", 10) inDate ,ROUND("PnL"::DECIMAL, 2) pnl ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum FROM "tb_ta_220811_230102_inSample" WHERE
"Column" = '(''quad_short_rrrr'', 3, 3, ''100JASMY'')' ORDER BY inDate




