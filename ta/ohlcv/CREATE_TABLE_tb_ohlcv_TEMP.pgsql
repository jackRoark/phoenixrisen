-- to compare with tb_ohlcv after finding 2-hour-discrepancy

CREATE TABLE tb_ohlcv_TEST(
    in_spacetime BIGINT           NOT NULL,
    vc_coin      varchar(20)              ,
    dp_open      DOUBLE PRECISION         ,
    dp_high      DOUBLE PRECISION         ,
    dp_low       DOUBLE PRECISION         ,
    dp_close     DOUBLE PRECISION         ,
    in_volume    INT                      ,
    CONSTRAINT cs_ohlcv_TEST UNIQUE (in_spacetime, vc_coin)
);
-- I didn't bother with SELECT create_hypertable(, CREATE INDEX for this temp

-- test it
SELECT *
FROM  tb_ohlcv_TEST

-- test conflict
INSERT INTO tb_ohlcv_TEST(
in_spacetime, vc_coin, 
dp_open, dp_high, dp_low, dp_close, 
in_volume
)VALUES(
    1234567489,
    'coin1',
    1.1,
    1.2,
    3.1,
    4.1,
    32111)
ON CONFLICT DO NOTHING
;