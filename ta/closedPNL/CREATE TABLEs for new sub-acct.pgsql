-- CREATE TABLE tb_txsClosedPNL_TEMP_[sub-acct].pgsql
-- put new sub-acct name here........^^^^^^^^^^

wait!

see CREATE TABLE tb_txsClosedPNL_TEMP.pgsql and INSERT INTO tb_ SELECT.pgsql  for adjusting tables for sub-accts other than eins

-- step1 =======================================================================
CREATE TABLE tb_txsClosedPNL_TEMP_eins(
-- ...............................^^^^
    ts_opened      TIMESTAMPTZ      , -- Opened Time (UTC)
    ts_closed      TIMESTAMPTZ      , -- Close Time (UTC)
    vc_symbol      varchar(50)      , -- Symbol
    dp_priceOpen   DOUBLE PRECISION , -- Open Price
    dp_priceClose  DOUBLE PRECISION , -- Close  Price 
    in_totalSize   INT              , -- Total Size
    dp_pnlClosed   text             , -- Closed PNL
    dp_feeTrading  text             , -- Trading fee paid
    dp_feeFunding  text             , -- Funding fee paid
    dp_pnlRealised text             , -- Realised PNL
    dp_ROI         text               -- ROI
);


-- step2 =======================================================================
CREATE TABLE tb_txsClosedPNL_eins(
-- ..........................^^^^
    ts_opened      TIMESTAMPTZ      , -- Opened Time (UTC)
    ts_closed      TIMESTAMPTZ      , -- Close Time (UTC)
    vc_symbol      varchar(25)      , -- Symbol
    dp_priceOpen   DOUBLE PRECISION , -- Open Price
    dp_priceClose  DOUBLE PRECISION , -- Close  Price 
    in_totalSize   INT              , -- Total Size
    dp_pnlClosed   DOUBLE PRECISION , -- Closed PNL
    dp_feeTrading  DOUBLE PRECISION , -- Trading fee paid
    dp_feeFunding  DOUBLE PRECISION , -- Funding fee paid
    dp_pnlRealised DOUBLE PRECISION , -- Realised PNL
    dp_ROI         DOUBLE PRECISION , -- ROI
    CONSTRAINT cs_eins 
-- ...............^^^^
    UNIQUE (ts_opened, vc_symbol) 
);