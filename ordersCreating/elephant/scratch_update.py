from pathlib import Path
pathOfInclude = Path(__file__).resolve().parent.parent / 'gcf_aotp_test\includes\inc_pypg2_imp_con_cur.py'
exec(open(pathOfInclude).read())

sql_update_posOpen = '''
    UPDATE  
        tb_aotp_all_v2
    SET
        b_positionisopen = true
    WHERE
        id = %s;
    COMMIT; 
'''
# wait, this would never be needed #for updating by hand
sql_update_subAcct = '''
    UPDATE  
        tb_aotp_all_v2
    SET
        vc_sub_account = 'five'
    WHERE
        id = %s;
    COMMIT; 
'''

thisID = 21	#for updating by hand

cursor.execute(sql_update_posOpen, (thisID,))
# records = cursor.fetchall() 
# recordsm  = cursor.fetchmany()
# records0  = cursor.fetchone()d
# print(records[0][0])
# print(records)
# cursor.close()
# connection.close()
print(cursor.rowcount)

# from pathlib import Path

# print('Path(__file__)::::::::::::::::::::::::::::::::::', Path(__file__))
# print('Path(__file__).resolve()::::::::::::::::::::::::', Path(__file__).resolve())
# print('Path(__file__).resolve().parent:::::::::::::::::', Path(__file__).resolve().parent)
# print('Path(__file__).resolve().parent.parent.:::::::::', Path(__file__).resolve().parent.parent)
# print('Path(__file__).resolve().parent.parent.parent:::', Path(__file__).resolve().parent.parent.parent)

# script_dir_parent           = Path(__file__).resolve().parent
# script_dir_grandparent      = Path(__file__).resolve().parent.parent
# script_dir_greatGrandparent = Path(__file__).resolve().parent.parent.parent
# file_path = script_dir_parent / 'action.py'
# file_path2 = script_dir_grandparent / 'reason.py'
# print('file_path1', file_path)
# print('file_path2', file_path2)

