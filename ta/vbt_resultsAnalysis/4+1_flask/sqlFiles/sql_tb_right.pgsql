global sql_tb_right
sql_tb_right = """
    SELECT 
        table_name
    FROM 
        information_schema.tables
    WHERE 
        table_schema='public'
    AND 
        SUBSTRING(table_name from 16 for 4) = '""" + tb_ta_right + """' 
    AND 
        LEFT(table_name, 6) = 'tb_ta_'
    AND 
        RIGHT(table_name, 11) = '_usdt_right'
"""