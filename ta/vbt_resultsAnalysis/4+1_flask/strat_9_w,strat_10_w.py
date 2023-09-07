# \commonToAll\inc_pypg2_imp_con_cur_postgres.py
from pathlib import Path

exec(open(Path(__file__).resolve().parent.parent.parent.parent / 'commonToAll\dbConnCredentials\inc_pypg2_imp_con_cur_postgres.py').read())

windowNumber = '814'
n_1          = '5'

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

# get tb_temp```````````````````````````````````````````````````````````````````
tb_temp = 'tb_temp_' + n_1 + '_1_' + windowNumber + '_maxlast_wins'


