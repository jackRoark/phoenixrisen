alter tb_ohlcv, tb_txsClosedPNL_TEMP, 

CREATE TABLE tb_txsClosedPNL(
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
    UNIQUE (ts_opened, vc_symbol)----------->next time name it like this: CONSTRAINT cs_test UNIQUE (ts_opened, vc_symbol) 
);

/*
tb_txsClosedPNL
tb_txsOrderHistory
tb_txsTradeHistory
*/

CREATE TABLE tb_txsClosedPNL_TEMP(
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


-- first docker (copy over to docker)
docker cp "C:/temp/closedPNL 220611-220708_174937.csv" cn-timescaleDB:/closedPNL_test.csv
-- \COPY company from './tutorial_sample_company.csv' DELIMITER ',' CSV HEADER;
\COPY tb_txsClosedPNL_TEMP from "home../closedPNL 220611-220708_174937.csv" DELIMITER ',' CSV HEADER;

INSERT INTO TABLE1 (id, col_1, col_2, col_3)
SELECT id, 'data1', 'data2', 'data3'
FROM TABLE2
WHERE col_a = 'something';

-- for tb_ohlcv-----------------------------------------------------------------
-- table already exists so ALTER
ALTER TABLE tb_ohlcv
ADD CONSTRAINT ct_spacetime_coin
UNIQUE (in_spacetime,vc_coin);

    