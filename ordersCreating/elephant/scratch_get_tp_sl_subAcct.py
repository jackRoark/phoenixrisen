exec(open('ordersCreating\elephant\inc_pypg2_imp_con_cur.py').read())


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
    LIMIT
        1
'''

# thisID = 3
thisCoin  = 'asdf'
thisStrat = 'trio_short_rrr'

cursor.execute(sql_get_tp_sl_subAcct, (thisCoin, thisStrat))
records_tp_sl_subAcct = cursor.fetchall() 
# recordsm  = cursor.fetchmany()
# records0  = cursor.fetchone()d
# print(records[0][0])
# print(records)
# cursor.close()
# connection.close()
records_rowcount = cursor.rowcount
print(records_rowcount)
print(records_tp_sl_subAcct)


if records_rowcount > 0:
    thisTP      = records_tp_sl_subAcct[0][0]
    thisSL      = records_tp_sl_subAcct[0][1]
    thisSubAcct = records_tp_sl_subAcct[0][2]
    print(f'thisTP     :::{thisTP     }')
    print(f'thisSL     :::{thisSL     }')
    print(f'thisSubAcct:::{thisSubAcct}')
else:
    print(f'"{thisCoin}" with "{thisStrat}" returned nothing')
    print('quit will happen next line')
    quit()