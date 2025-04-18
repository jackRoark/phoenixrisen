#inc for connection was already included above
# from ordersCreating\elephant\scratch_update.py

sql_update_posOpen = '''
    UPDATE  
        tb_aotp_all_v2
    SET
        b_positionisopen = true
    WHERE
        id = %s;
    COMMIT; 
'''

cursor.execute(sql_update_posOpen, (thisID,))

messages = messages + f'cursor.rowcount::{cursor.rowcount} on id:::{thisID}<BR>\n'
