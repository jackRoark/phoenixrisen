from pathlib import Path
path_ordersCreating = Path(__file__).resolve().parents[1]
print(path_ordersCreating)
exec(open('gcf_aotp_test\includes\inc_pypg2_imp_con_cur.py').read())

f = open("D:\_\gitRepos\phoenixRisen\ordersCreating\elephant\sqlFile__DROP_TABLE_tb_aotp_all.pgsql")
pgsql_sqlFromFile = f.read()
f.close()

cursor.execute(pgsql_sqlFromFile)
# records = cursor.fetchall() 
# recordsm  = cursor.fetchmany()
# records0  = cursor.fetchone()
# print(records[0][0])
# print(records)
# cursor.close()
# connection.close()
print(cursor.rowcount)