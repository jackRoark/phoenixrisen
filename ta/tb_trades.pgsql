SELECT "index", 
    ROUND("Entry Trade Id"::DECIMAL, 2),
    "Column",
    ROUND("Size"::DECIMAL, 2),
    "Entry Timestamp",
    ROUND("Avg Entry Price"::DECIMAL, 2),
    ROUND("Entry Fees"::DECIMAL, 2),
    "Exit Timestamp",
    ROUND("Avg Exit Price"::DECIMAL, 2),
    ROUND("Exit Fees"::DECIMAL, 2),
    ROUND("PnL"::DECIMAL, 2),
    ROUND("Return"::DECIMAL, 2),
    "Direction",
    "Status",
    "Position Id"
FROM tb_trades
-- ORDER BY

--  DESC
LIMIT 140
/*
    SELECT column_name--, data_type
  FROM information_schema.columns
 WHERE table_schema = 'public'
   AND table_name   = 'tb_trades'
     ; 
*/
