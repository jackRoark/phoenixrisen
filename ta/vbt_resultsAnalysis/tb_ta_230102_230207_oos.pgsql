SELECT 
    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    -- this the walk forward of 220811_230102_inSample:			
    "tb_ta_230102_230207_oos"


     WHERE
"Column" = '(''quad_short_rrrr'', 3, 3, ''100JASMY'')' ORDER BY inDate


-- chart type: line
-- data direction: vertical
-- data type: point 