/*
stuff done on cli
*/

--1-----------------------------------------------------------------------------
CREATE TABLE tb_ohlcv(
    in_spacetime BIGINT           NOT NULL,
    vc_coin      varchar(20)              ,
    dp_open      DOUBLE PRECISION         ,
    dp_high      DOUBLE PRECISION         ,
    dp_low       DOUBLE PRECISION         ,
    dp_close     DOUBLE PRECISION         ,
    in_volume    INT                      
);
--2-----------------------------------------------------------------------------
-------create_hypertable(relation  , time_column_name, chunk_time_interval => asfd    , if_not_exists => TRUE);
SELECT create_hypertable('tb_ohlcv', 'in_spacetime'  , chunk_time_interval => 86400000, if_not_exists => TRUE);
--3-----------------------------------------------------------------------------
CREATE INDEX ix_coin_spacetime  ON tb_ohlcv (vc_coin , in_spacetime DESC); 
--4-----------------------------------------------------------------------------
CREATE INDEX ix_close_spacetime ON tb_ohlcv (dp_close, in_spacetime DESC); 
--------------------------------------------------------------------------------
/*
ALTER TABLE tb_link RENAME COLUMN in_volum TO in_volume;
ALTER TABLE tb_link ALTER COLUMN in_spacetime TYPE bigint USING col_name::integer;
-- format output
to_timestamp(in_spacetime/1000)       ==> 2022-06-16 18:20:00+00
to_timestamp(in_spacetime/1000)::date ==> 2022-06-16
to_timestamp(in_spacetime/1000)::time ==> 18:15:00
*/
