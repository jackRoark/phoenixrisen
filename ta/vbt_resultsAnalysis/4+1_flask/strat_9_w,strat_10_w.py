# this is now fn_get4tableNames


# \commonToAll\inc_pypg2_imp_con_cur_postgres.py
from pathlib import Path

# db conn
exec(open(Path(__file__).resolve().parent.parent.parent.parent / 'commonToAll\dbConnCredentials\inc_pypg2_imp_con_cur_postgres.py').read())

windowNumber = '725'
n_1          = '7'
#region: get the 4 tablevars

match windowNumber:
    case '501': tb_ta_right = '524'
    case '511': tb_ta_right = '529'
    case '610': tb_ta_right = '624'
    case '628': tb_ta_right = '716'
    case '705': tb_ta_right = '715'
    case '715': tb_ta_right = '725'
    case '725': tb_ta_right = '804'
    case '804': tb_ta_right = '814'
    case '814': tb_ta_right = '824'
    case '824': tb_ta_right = '903'
    case _:
        print("The language doesn't matter, what matters is solving problems.")

# get tb_ta`````````````````````````````````````````````````````````````````````
exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_ta.pgsql').read())
cursor.execute(sql_tb_ta)
records__sql_tb_ta = cursor.fetchall()
tb_ta = records__sql_tb_ta[0][0]

# get tb_aps````````````````````````````````````````````````````````````````````
exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_aps.pgsql').read())
cursor.execute(sql_tb_aps)
records__sql_tb_aps = cursor.fetchall()
tb_aps = records__sql_tb_aps[0][0]

# get tb_ta_right````````````````````````````````````````````````````````````````````
exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_right.pgsql').read())
cursor.execute(sql_tb_right)
records__sql_tb_right = cursor.fetchall()
tb_ta_right = records__sql_tb_right[0][0]

# get tb_temp```````````````````````````````````````````````````````````````````
tb_temp = 'tb_temp_' + n_1 + '_1_' + windowNumber + '_maxlast_wins'
#endregion

print("windowNumber", windowNumber)
print("(tb_ta)", tb_ta)
print("(tb_aps)", tb_aps)
print("(tb_ta_right)", tb_ta_right)
print("(tb_temp)", tb_temp)

