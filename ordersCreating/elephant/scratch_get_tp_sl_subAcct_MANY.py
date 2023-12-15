# exec(open('ordersCreating\elephant\inc_pypg2_imp_con_cur.py').read())
from pathlib import Path
# we're in ordersCreating\elephant\ now so go up to orderscreating...
path_ordersCreating = Path(__file__).resolve().parents[1]
# ...then down to gcf_aotp_test\includes, etc
exec(open(path_ordersCreating / 'gcf_aotp_test\includes\inc_pypg2_imp_con_cur.py').read())

sql_get_tp_sl_subAcct = '''
    SELECT 
        tp, sl, vc_sub_account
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
    --LIMIT
    --    1
'''

# thisID = 3
thisCoin  = 'SSV'
thisStrat = 'quad_short_rrrr'

cursor.execute(sql_get_tp_sl_subAcct, (thisCoin, thisStrat))
records_tp_sl_subAcct = cursor.fetchall() 
# recordsm  = cursor.fetchmany()
# records0  = cursor.fetchone()d
# print(records[0][0])
# print(records)
# cursor.close()
# connection.close()
records_rowcount = cursor.rowcount
print('records_rowcount:::'     , records_rowcount)
print('records_tp_sl_subAcct:::', records_tp_sl_subAcct)
print()

if records_rowcount > 0:
    for record in records_tp_sl_subAcct:
        print(f'tp::{record[0]} sl::{record[1]} sub-acct::{record[2]}')
else:
    print(f'"{thisCoin}" with "{thisStrat}" returned nothing')
    print('quit will happen next line')
    quit()