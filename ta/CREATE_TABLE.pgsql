/*creating CONSTRAINT, UNIQUE for upserting
import csv (COPY)
*/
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
docker cp "C:\temp\Export Closed PNL History (1).csv" cn-timescaleDB:/tmp/closedPNL_220910_103707.csv;
docker cp "C:\temp\Export Closed PNL History.csv"     cn-timescaleDB:/tmp/closedPNL_220910_103721.csv
--or
docker cp "C:\temp\Export Closed PNL History.csv"     cn-timescaleDB:/home/postgres/CSVs/closedPNL_220910_103707.csv;
docker cp "C:\temp\Export Closed PNL History (1).csv" cn-timescaleDB:/home/postgres/CSVs/closedPNL_220910_103721.csv

-- empty the temp table first
DELETE FROM tb_txsClosedPNL_TEMP;

-- \COPY company from './tutorial_sample_company.csv' DELIMITER ',' CSV HEADER;
\COPY tb_txsClosedPNL_TEMP from "home../closedPNL 220611-220708_174937.csv" DELIMITER ',' CSV HEADER;
\COPY tb_txsClosedPNL_TEMP from "home/postgres/CSVs/closedPNL_220910_103707.csv" DELIMITER ',' CSV HEADER;
\COPY tb_txsClosedPNL_TEMP from "home/postgres/CSVs/closedPNL_220910_103721.csv" DELIMITER ',' CSV HEADER;
\COPY tb_txsClosedPNL_TEMP from "CSVs/closedPNL_220910_103721.csv" DELIMITER ',' CSV HEADER;
-- fuck the above, just do the following whether one or more:
--vvvvvvvvvvvvvvvvvvvvv all csvs at the same time:
\COPY tb_txsClosedPNL_TEMP FROM PROGRAM 'awk FNR-1 /home/postgres/CSVs/closedPNL_220910*.csv | cat' DELIMITER ',' CSV;
--^^^^^^^^^^^^^^^^^^^^^
--check it: mostCurrentDate_live_and_temp.pgsql

INSERT INTO TABLE1 (id, col_1, col_2, col_3)
SELECT id, 'data1', 'data2', 'data3'
FROM TABLE2
WHERE col_a = 'something';

-- for tb_ohlcv-----------------------------------------------------------------
-- table already exists so ALTER
ALTER TABLE tb_ohlcv
ADD CONSTRAINT ct_spacetime_coin
UNIQUE (in_spacetime,vc_coin);

docker cp "C:\temp\sechs.txt" cn-timescaleDB:/home/postgres/CSVs/sechs_copied.txt
    Get-Content C:\pathToDumpFolder\Mydump.sql | docker exec -i containername psql -U username -v -d dbname 