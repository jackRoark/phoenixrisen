SELECT 
    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    -- this the walk forward of 220811_230102_inSample:			
    "tb_ta_230102_230207_oos"
WHERE   
    --trio_short_rrr	2.00	8.10	LTC	88.6	35	34.77	6.37W
    -- quad_short_grrr	7.00	7.10	CHZ	85.7	14	57.15
    --trio_short_grr	6.00	5.00	AXS	70.8	70.4	24	27	50.45	59.25	3.02	2.83
    -- trio_short_rrr	4.00	7.00	CRV	80.8
    -- "Column" = '(''quad_long_gggg'', 2, 8, ''AXS'')'
    -- "Column" = '(''quad_short_grrr'', 3, 7, ''ETC'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 5, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 7, ''FIL'')'
    -- "Column" = '(''quad_short_rrrr'', 2, 7, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 3, 4, ''KAVA'')'
    -- "Column" = '(''quad_short_rrrr'', 8, 8, ''COMP'')'
    -- "Column" = '(''quad_short_rrrr'', 4, 6, ''COMP'')'
    -- "Column" = '(''trio_short_rrr'', 2, 7, ''ZEC'')'
    -- "Column" = '(''trio_short_rrr'', 2, 6, ''CRV'')'
    -- "Column" = '(''trio_short_rrr'', 5, 5, ''AUDIO'')'
    "Column" = '(''trio_short_rrr'', 2, 7, ''EOS'')'

ORDER BY 
    inDate 

-- chart type: line
-- data direction: vertical
-- data type: point 