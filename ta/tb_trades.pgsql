SELECT "index", 
    "Entry Trade Id",
    "Column",
    ROUND("Size"::DECIMAL, 2)"Size",
    "Entry Timestamp",
    ROUND("Avg Entry Price"::DECIMAL, 2)"Avg Entry Price",
    ROUND("Entry Fees"::DECIMAL, 2)"Entry Fees",
    "Exit Timestamp",
    ROUND("Avg Exit Price"::DECIMAL, 2)"Avg Exit Price",
    ROUND("Exit Fees"::DECIMAL, 2)"Exit Fees",
    ROUND("PnL"::DECIMAL, 2)"PnL",
    ceiling("Return"*10000)"Return",
    CASE WHEN "Return" > 0 THEN '$$$$$$$$$$$$$$$$$$$$$$$' END,
    "Direction",
    "Status",
    "Position Id"
FROM tb_trades
WHERE
    "Entry Timestamp" < '2022-09-01 02:05:00'	
    OR
    "Entry Trade Id" = 809
-- ORDER BY

--  DESC
-- LIMIT 140
/*
    SELECT column_name--, data_type
  FROM information_schema.columns
 WHERE table_schema = 'public'
   AND table_name   = 'tb_trades'
     ; 
SELECT sum("Return")
-- SELECT avg("Size")
FROM tb_trades
*/