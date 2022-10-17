select *
-- index
-- Entry Trade Id
-- Column
-- Size
-- Entry Timestamp
-- Avg Entry Price
-- Entry Fees
-- Exit Timestamp
-- Avg Exit Price
-- Exit Fees
-- PnL
-- Return
-- Direction
-- Status
-- Position Id

from tb_trades
order by "Return" DESC
/*
SELECT column_name, data_type
FROM information_schema.columns
WHERE table_schema = 'public'
AND table_name   = 'tb_trades'
*/