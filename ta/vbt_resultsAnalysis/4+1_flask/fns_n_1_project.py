# \commonToAll\inc_pypg2_imp_con_cur_postgres.py
from pathlib import Path
# db conn
exec(open(Path(__file__).resolve().parent.parent.parent.parent / 'commonToAll\dbConnCredentials\inc_pypg2_imp_con_cur_postgres.py').read())

def fn_get4tableNames(windowNumber, n_1):
    # windowNumber = '628'
    # n_1          = '6'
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
            print("windowNumber:::", windowNumber, "The language doesn't matter, what matters is solving problems.")
    # get tb_ta`````````````````````````````````````````````````````````````````````
    exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_ta.pgsql').read())
    cursor.execute(sql_tb_ta)
    records__sql_tb_ta = cursor.fetchall()
    # print(records__sql_tb_ta)
    tb_ta = records__sql_tb_ta[0][0]
    # print(tb_ta)
    # get tb_aps````````````````````````````````````````````````````````````````````
    exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_aps.pgsql').read())
    cursor.execute(sql_tb_aps)
    records__sql_tb_aps = cursor.fetchall()
    tb_aps = records__sql_tb_aps[0][0]
    # print(tb_aps)
    # get tb_ta_right````````````````````````````````````````````````````````````````````
    exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_right.pgsql').read())
    cursor.execute(sql_tb_right)
    records__sql_tb_right = cursor.fetchall()
    tb_ta_right = records__sql_tb_right[0][0]
    # print(tb_ta_right)

    # get tb_temp```````````````````````````````````````````````````````````````````
    tb_temp = 'tb_temp_' + str(n_1) + '_1_' + windowNumber + '_maxlast_wins'
    #endregion
    dict_tableNames = {
        'tb_ta' : tb_ta,
        'tb_aps' : tb_aps,
        'tb_ta_right' : tb_ta_right,
        'tb_temp' : tb_temp
    }
    return dict_tableNames    

def fn_quad_trio_pnl(windowName, n_1):
    tableNames4 = fn_get4tableNames(windowName, n_1)
    quad_long_gggg   = 548.77
    quad_long_rggg   = 548.77
    quad_short_grrr   = 548.77
    quad_short_rrrr   = 548.77
    trio_long_ggg   = 548.77
    trio_long_rgg   = 548.77
    trio_short_grr   = 548.77
    trio_short_rrr   = 548.77
    dict_quadTrioPnl = {
        'quad_long_gggg' : quad_long_gggg,
        'quad_long_rggg' : quad_long_rggg,
        'quad_short_grrr' : quad_short_grrr,
        'quad_short_rrrr' : quad_short_rrrr,
        'trio_long_ggg' : trio_long_ggg,
        'trio_long_rgg' : trio_long_rgg,
        'trio_short_grr' : trio_short_grr,
        'trio_short_rrr' : trio_short_rrr
    }
    return dict_quadTrioPnl
