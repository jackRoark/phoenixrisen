-- Create a nonclustered index with or without a unique constraint
-- Or create a clustered index on table '[TableName]' in schema '[dbo]' in database '[DatabaseName]'
CREATE /*UNIQUE or CLUSTERED*/ INDEX IX_IndexName ON [DatabaseName].[dbo].[TableName] ([ColumnName1] DESC) /*Change sort order as needed*/
GO

CREATE INDEX ix_coin_spacetime  ON tb_ohlcv (vc_coin , in_spacetime DESC) switchIsOn; 

CREATE INDEX ix_close_spacetime__ohlcv_phemex_usdt ON tb_ohlcv_phemex_usdt (dp_close, in_spacetime DESC) switchIsOn; 

CREATE INDEX ix_symbol_spacetime__ohlcv_phemex_usdt  ON tb_ohlcv_phemex_usdt (vc_symbol , in_spacetime DESC) switchIsOn; 

create -- Create a nonclustered index with or without a unique constraint
-- Or create a clustered index on table '[tb_ta_230804_230824_usdt_right]' in schema '[public]' in database '[postgres]'
CREATE INDEX IX_pnl_824right ON [postgres].[public].[tb_ta_230804_230824_usdt_right] (["PnL"] DESC) /*Change sort order as needed*/
GO



SELECT COUNT(*) FROM tb_ta_230804_230824_usdt_right

-- from over a minute to under a second! !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!
-- see https://docs.timescale.com/use-timescale/latest/schema-management/about-indexing/
CREATE INDEX 
    ix_column_pnl_entryTimestamp__824right 
    ON 
    tb_ta_230804_230824_usdt_right (
            "Column",
            "PnL", 
            "Entry Timestamp" ASC
    ); 
-- !!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!!


SELECT
        "PnL"
    FROM 
        tb_ta_230804_230824_usdt_right
    WHERE 
        "Column" = '(''trio_long_rgg'', 2, 8, ''AAVEUSDT'')'
    , 
        "Entry Timestamp" > '2023-08-05 14:10:00'
    ORDER BY                   -- this is
        "Entry Timestamp" asc  -- what gets you     
    LIMIT                      -- the NEXT trade's
        1                      -- pnl


DROP INDEX ix_pnl_entrytimestamp__824right, ix_pnl__824right

CREATE INDEX ix_column_pnl_entryTimestamp__824right ON tb_ta_230804_230824_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 

CREATE INDEX ix_column_pnl_entryTimestamp__524right ON tb_ta_230301_230524_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__529right ON tb_ta_230401_230529_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__716right ON tb_ta_230519_230716_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__624right ON tb_ta_230524_230624_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__715right ON tb_ta_230625_230715_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__725right ON tb_ta_230705_230725_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__804right ON tb_ta_230715_230804_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__814right ON tb_ta_230725_230814_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); --824 is up there
-- tb_ta_230804_230824_usdt_right
-- 9/24/23 5:43A Sunday
CREATE INDEX ix_column_pnl_entryTimestamp__903right  ON tb_ta_230814_230903_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__913right  ON tb_ta_230824_230913_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__923right  ON tb_ta_230903_230923_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
CREATE INDEX ix_column_pnl_entryTimestamp__1003right ON tb_ta_230913_231003_usdt_right ( "Column", "PnL", "Entry Timestamp" ASC ); 
