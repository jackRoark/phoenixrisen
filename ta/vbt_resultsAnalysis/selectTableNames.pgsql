SELECT table_name
  FROM information_schema.tables
 WHERE table_schema='public'
--    AND table_type='BASE TABLE'
 AND 
 table_name LIKE '%tb_aps%'
 OR
 table_name LIKE '%tb_ta%'

-- SELECT * from tb_aps_220913_230123 limit 5
SELECT * from tb_ta_220913_230123 limit 5

-- DROP TABLE tb_aps_220913_230123

SELECT 

    LEFT("Entry Timestamp", 10)         inDate
    ,ROUND(SUM("PnL") OVER (ORDER BY "Exit Timestamp")::decimal, 2) as pnl_Cum
FROM 
    tb_ta_220913_230123
WHERE 
    -- quad_short_rrrr	2.00	7.10	KAVA	96.0	25	27.68
    "Column" = '(''trio_short_grr'', 8, 3.1, ''AXS'')'
ORDER BY 
    inDate