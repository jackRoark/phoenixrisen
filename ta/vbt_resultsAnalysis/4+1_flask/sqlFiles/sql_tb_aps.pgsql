global sql_tb_aps
sql_tb_aps = """
    SELECT 
        table_name
    FROM 
        information_schema.tables
    WHERE 
        table_schema='public'
    AND 
        SUBSTRING(table_name from 18 for 3) = '""" + windowNumber + """' 
        AND
        RIGHT(table_name, 4) = 'usdt'
"""