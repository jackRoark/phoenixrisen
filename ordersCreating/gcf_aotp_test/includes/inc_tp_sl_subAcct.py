from pathlib import Path
exec(open(Path(__file__).resolve().parent / 'inc_pypg2_imp_con_cur.py').read())

sql_get_tp_sl_subAcct = '''
    SELECT 
        tp, sl, vc_sub_account, id
    FROM 
        tb_aotp_all_v2
    WHERE 
        coin = %s
    AND
        strattouse = %s
    AND 
        b_positionisopen = false
    ORDER BY
        id
    LIMIT
        1
'''

cursor.execute(sql_get_tp_sl_subAcct, (thisCoin, thisStrat))
records_tp_sl_subAcct = cursor.fetchall()
records_rowcount      = cursor.rowcount

global thisTP     
global thisSL     
global thisSubAcct
global thisID

if records_rowcount > 0:
    thisTP      = int(records_tp_sl_subAcct[0][0])
    thisSL      = int(records_tp_sl_subAcct[0][1])
    thisSubAcct = records_tp_sl_subAcct[0][2]
    thisID      = records_tp_sl_subAcct[0][3]
else:
    thisTP      = 'noneAvailable'
    thisSL      = 'noneAvailable'
    thisSubAcct = 'noneAvailable'
    # print(f'"{thisCoin}" with "{thisStrat}" returned nothing')
    # print('quit will happen next line')
    # quit()
