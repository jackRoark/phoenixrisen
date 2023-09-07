sql_testSelectAll = """
    SELECT 
        COUNT(*) AS including_nulls 
    FROM 
        """ + tb_temp + """
"""