exec(open('ordersCreating\elephant\inc_pypg2_imp_con_cur.py').read())


sql_update_posOpen = '''
    UPDATE  
        tb_aotp_all_v2
    SET
        b_positionisopen = TRUE
    WHERE
        id = %s;
    COMMIT; 
'''
# wait, this would never be needed
sql_update_subAcct = '''
    UPDATE  
        tb_aotp_all_v2
    SET
        vc_sub_account = 'neunzhen'
    WHERE
        id = %s;
    COMMIT; 
'''

thisID = 3

cursor.execute(sql_update_subAcct, (thisID,))
# records = cursor.fetchall() 
# recordsm  = cursor.fetchmany()
# records0  = cursor.fetchone()d
# print(records[0][0])
# print(records)
# cursor.close()
# connection.close()
print(cursor.rowcount)