global sql_tb_right
sql_tb_right = """
    SELECT 
        table_name
    FROM 
        information_schema.tables
    WHERE 
        table_schema='public'
    AND 
        SUBSTRING(table_name from 17 for 3) = '""" + tb_ta_right + """' 
        AND
        RIGHT(table_name, 11) = '_usdt_right'
"""