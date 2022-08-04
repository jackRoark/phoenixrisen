CREATE TABLE tb_link(
    in_spacetime INT              NOT NULL,
    dp_open      DOUBLE PRECISION NOT NULL,
    dp_high      DOUBLE PRECISION NOT NULL,
    dp_low       DOUBLE PRECISION NOT NULL,
    dp_close     DOUBLE PRECISION NOT NULL,
    in_volum    INT              NOT NULL
);
SELECT create_hypertable('tb_link','in_spacetime', chunk_time_interval => 86400000);
CREATE INDEX ix_symbol_time ON tb_kleintest (tx_symbol, ut_spacetime DESC); skipped
ALTER TABLE tb_link 
RENAME COLUMN in_volum TO in_volume;
ALTER TABLE tb_link ALTER COLUMN in_spacetime TYPE bigint USING col_name::integer;