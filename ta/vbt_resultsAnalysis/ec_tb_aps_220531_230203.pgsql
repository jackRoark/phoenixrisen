-- renaming from ec_tb_aps_220531_230203.pgsql to tb_ta_220531_221022_inSample
SELECT 
    "Entry Timestamp"        inDate
    ,ROUND("PnL"::DECIMAL, 2)            pnl
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    "tb_ta_220531_221022_inSample"
WHERE   
    --trio_short_rrr	2.00	8.10	LTC	88.6	35	34.77	6.37
    -- quad_short_grrr	7.00	7.10	CHZ	85.7	14	57.15
    --trio_short_grr	6.00	5.00	AXS	70.8	70.4	24	27	50.45	59.25	3.02	2.83
    -- trio_short_rrr	4.00	7.00	CRV	80.8
    "Column" = '(''trio_short_grr'', 5, 5, ''MTL'')'

ORDER BY 
    inDate 

-- chart type: line
-- data direction: vertical
-- data type: point