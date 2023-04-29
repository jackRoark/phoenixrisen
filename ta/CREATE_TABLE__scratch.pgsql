/*
stuff done on cli
CREATE TABLE, hypertable, INDEX, etc, but see CREATE_TABLE.pgsql for UNIQUE
CONSTRAINT-->it's here now
*/
--1-----------------------------------------------------------------------------
CREATE TABLE tb_ohlcv_phemex_usdt(
    in_spacetime BIGINT           NOT NULL,
    in_interval  BIGINT                   ,
    dp_lastclose  DOUBLE PRECISION         ,

    dp_open      DOUBLE PRECISION         ,
    dp_high      DOUBLE PRECISION         ,
    dp_low       DOUBLE PRECISION         ,
    dp_close     DOUBLE PRECISION         ,
    dp_volume    DOUBLE PRECISION         ,

    dp_turnover  DOUBLE PRECISION         ,
    vc_symbol    varchar(20)              ,
    CONSTRAINT 
        cs_ohlcv_phemex_usdt
    UNIQUE 
        (in_spacetime, vc_symbol) 
);                  
--2-----------------------------------------------------------------------------
-------create_hypertable(relation  , time_column_name, chunk_time_interval => asfd    , if_not_exists => TRUE);
SELECT create_hypertable('tb_ohlcv_phemex_usdt', 'in_spacetime', chunk_time_interval => 86400000, if_not_exists => TRUE);
-- result was this one row: (5,public,tb_ohlcv_kucoinfutures,t)
--3-----------------------------------------------------------------------------
CREATE INDEX ix_symbol_spacetime__ohlcv_phemex_usdt  ON tb_ohlcv_phemex_usdt (vc_symbol , in_spacetime DESC); 
--4-----------------------------------------------------------------------------
CREATE INDEX ix_close_spacetime__ohlcv_phemex_usdt ON tb_ohlcv_phemex_usdt (dp_close, in_spacetime DESC); 
--------------------------------------------------------------------------------
/
ALTER TABLE tb_ohlcv_phemex_usdt RENAME COLUMN dp_lastopen TO dp_lastclose;
ALTER TABLE tb_link ALTER COLUMN in_spacetime TYPE bigint USING col_name::integer;
-- format output
to_timestamp(in_spacetime/1000)       ==> 2022-06-16 18:20:00+00
to_timestamp(in_spacetime/1000)::date ==> 2022-06-16
to_timestamp(in_spacetime/1000)::time ==> 18:15:00

D:/_/gitRepos/phoenixRisen/ta/scratch.sql

docker exec -it cn-timescaleDB psql -U postgres

-- You can run a sql command file against a running postgres container via the one liner
PS C:\WINDOWS\system32> 
Get-Content  (read the output) pipe (and pipeline it through) 
see PS> Get-Command cat
or PS C:\WINDOWS\system32>get-comment cat
cat D:/_/gitRepos/phoenixRisen/ta/scratch.sql | docker exec -i cn-timescaleDB psql -U postgres -d postgr
then go back
docker exec -it cn-timescaleDB psql -U postgres
*/


to_char(count(*), 'FM9,999,999')
select min(in_spacetime) minST, vc_coin, min(to_timestamp(in_spacetime/1000))  from tb_ohlcv_kucoinfutures group by vc_coin order by minST limit 150;











select oldest.<some_field> as old, 
       newest.<some_field> as new  
from
  (select <some_column> from <some_table>
    order by <some_field> limit 1)        as oldest,
  (select <some_column> from <some_table> 
    order by <some_field> desc limit 1)   as newest
;

select *, to_timestamp(in_spacetime/1000) from tb_link where dp_close > 18000
order by in_spacetime asC limit 1000999;
select

(
    SELECT 
        *, to_timestamp(in_spacetime/1000)
    FROM 
        tb_link
    WHERE 
        dp_close > 18000
    ORDER by 
        in_spacetime ASC
    LIMIT 3
) as oldest,

(
    SELECT 
        *, to_timestamp(in_spacetime/1000)
    FROM 
        tb_link
    WHERE 
        dp_close > 18000
    ORDER by 
        in_spacetime DESC
    LIMIT 3
) as newest
;

select oldest.in_spacetime, oldest.dp_close as old, 
       newest.in_spacetime, oldest.dp_close as new  
from
  (select in_spacetime, dp_close from tb_link
    order by in_spacetime limit 1)        as oldest,
  (select in_spacetime, dp_close from tb_link 
    order by in_spacetime desc limit 1)   as newest
;