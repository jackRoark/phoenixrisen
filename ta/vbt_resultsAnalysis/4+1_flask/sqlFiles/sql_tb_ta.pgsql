global sql_tb_ta
sql_tb_ta = """
    SELECT 
        table_name
    FROM 
        information_schema.tables
    WHERE 
        table_schema='public'
    AND 
        SUBSTRING(table_name from 17 for 3) = '""" + windowNumber + """' 
        AND
        RIGHT(table_name, 4) = 'usdt'
"""