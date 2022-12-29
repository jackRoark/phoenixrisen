-----------------------------------------------
-- don't forget the sub-acct suffix!
-----------------------------------------------

DROP TABLE tb_txsClosedPNL_TEMP;

CREATE TABLE tb_txsClosedPNL_TEMP_eins(
    ts_opened      TIMESTAMPTZ      , -- Opened Time (UTC)
    ts_closed      TIMESTAMPTZ      , -- Close Time (UTC)
    vc_symbol      varchar(50)      , -- Symbol
    dp_priceOpen   DOUBLE PRECISION , -- Open Price
    dp_priceClose  DOUBLE PRECISION , -- Close  Price 
    in_totalSize   text              , -- Total Size <-------------------------------------- this now includes text. ie: '29 Cont'
    dp_pnlClosed   text             , -- Closed PNL
    dp_feeTrading  text             , -- Trading fee paid
    dp_feeFunding  text             , -- Funding fee paid
    dp_pnlRealised text             , -- Realised PNL
    dp_ROI         text               -- ROI
);