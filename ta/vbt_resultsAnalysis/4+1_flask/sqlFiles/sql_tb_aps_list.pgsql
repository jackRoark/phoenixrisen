global sql_tb_aps_list
sql_tb_aps_list = """
    SELECT 
        table_name
    FROM 
        information_schema.tables
    WHERE 
        table_schema='public'
    AND 
        table_name LIKE '%tb_aps_%usdt'
    AND
        table_name NOT IN ('tb_aps_230201_230309_usdt', 'tb_aps_230302_230414_usdt', 
                        'tb_aps_230401_230529_usdt', 'tb_aps_230401_230614_usdt',
                        'tb_aps_230429_230618_usdt', 'tb_aps_230524_23624_usdt')
    AND
        table_name NOT LIKE 'tb_aps_230519_2307%_usdt'
    ORDER BY 
        table_name
"""
