SELECT 
    min("Entry Timestamp") ts
    ,
    -- -- max("Entry Timestamp"), 
    "Column"
FROM tb_ta_220531_221022
GROUP BY 
    "Column"
ORDER BY ts
LIMIT 10