


DO $$
DECLARE myvar integer;
BEGIN
    SELECT 5 INTO myvar;

    DROP TABLE IF EXISTS tmp_table;
    CREATE TABLE tmp_table AS
    SELECT * FROM yourtable WHERE   id = myvar;
END $$;


WITH
    constant_1_str AS (VALUES ('Hello World')),
    constant_2_int AS (VALUES (100))
SELECT *
FROM some_table
WHERE table_column = (table constant_1_str)
LIMIT (table constant_2_int)



create or replace function sum_table(
    tid varchar
) returns '_eins' as $$
declare
    _out VARCHAR;
begin
    execute 'SELECT COUNT(*) FROM tb_txsClosedPNL_temp' || tid::varchar || ';' into _out;
    return _out;
end;
$$ language plpgsql;

SELECXT