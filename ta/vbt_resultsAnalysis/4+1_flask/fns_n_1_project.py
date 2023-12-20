# \commonToAll\inc_pypg2_imp_con_cur_postgres.py
from pathlib import Path
# db conn
# exec(open(Path(__file__).resolve().parent.parent.parent.parent / 'commonToAll\dbConnCredentials\inc_pypg2_imp_con_cur_postgres.py').read())
import pandas as pd
import time

def fn_connectionCursor():
    import psycopg2
    # global connection
    connection = psycopg2.connect(
        user     = 'postgres',
        password = 'p7432ttP',
        host     = '127.0.0.1',
        port     = '5432',
        database = 'postgres'
    )
    # global cursor
    cursor = connection.cursor()
    # print(f'connection from fn_connectionCursor:::{connection}')
    # print(f'cursor     from fn_connectionCursor:::{cursor}')
    return cursor

def fn_get4tableNames(windowNumber, n_1):
    # windowNumber = '628'
    # n_1          = '6'
    #region: get the 4 tablevars
    match windowNumber: #python 3.10+
        case '501': tb_ta_right = '0524'
        case '511': tb_ta_right = '0529'
        case '610': tb_ta_right = '0624'
        case '628': tb_ta_right = '0716'
        case '705': tb_ta_right = '0715'
        case '715': tb_ta_right = '0725'
        case '725': tb_ta_right = '0804'
        case '804': tb_ta_right = '0814'
        case '814': tb_ta_right = '0824'
        case '824': tb_ta_right = '0903'
        case '903': tb_ta_right = '0913'
        case '913': tb_ta_right = '0923'
        case '923': tb_ta_right = '1003'
        case _:
            print("windowNumber:::", windowNumber, "The language doesn't matter, what matters is solving problems.")
    # get tb_ta`````````````````````````````````````````````````````````````````````
    exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_ta.pgsql').read())
    # print('start$$$$$$$$$$$$$$$$$$$')
    cursor = fn_connectionCursor()
    # print(f'connection from fn_get4tableNames+PRE:::{connection}')
    # print(f'cursor from fn_get4tableNames+PRE:::{cursor}')
    try:
        # print(f'connection from fn_get4tableNames_TRY:::{connection}')
        test = cursor.execute(sql_tb_ta)
        # print(f'cursor from fn_get4tableNames_TRY:::{cursor}')
    except Exception as e:
        print(f'e:::{str(e)}')
        # print(f'connection from fn_get4tableNames_CATCH:::{connection}')
        print(f'cursor from fn_get4tableNames_CATCH:::{cursor}')
        fn_connectionCursor().execute(sql_tb_ta)
        print(f'cursor from fn_get4tableNames_CATCH2222:::{cursor}')

    records__sql_tb_ta = cursor.fetchall()
    # print(records__sql_tb_ta)
    tb_ta = records__sql_tb_ta[0][0]
    # print(tb_ta)
    # get tb_aps````````````````````````````````````````````````````````````````````
    exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_aps.pgsql').read())
    cursor.execute(sql_tb_aps)
    records__sql_tb_aps = cursor.fetchall()
    tb_aps = records__sql_tb_aps[0][0]
    # print(f'tb_ta_right:::::{tb_ta_right}')
    # get tb_ta_right````````````````````````````````````````````````````````````````````
    exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_right.pgsql').read())
    # print(f'sql_tb_right:::{sql_tb_right}')
    cursor.execute(sql_tb_right)
    records__sql_tb_right = cursor.fetchall()
    # print('records__sql_tb_right:::', records__sql_tb_right)
    tb_ta_right = records__sql_tb_right[0][0]
    # print('tb_ta_right:::', tb_ta_right)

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

def fn_quadTrioPnl(windowName, n_1):
    tableNames4 = fn_get4tableNames(windowName, n_1)
    tb_ta_right = tableNames4['tb_ta_right']
    tb_temp     = tableNames4['tb_temp']
    tb_aps      = tableNames4['tb_aps']

    # get tb_ta`````````````````````````````````````````````````````````````````````
    exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_quadTrioPnl.pgsql').read())
    cursor.execute(sql_quadTrioPnl)
    records__sql_quadTrioPnl = cursor.fetchall()
    
    # assuming query results are in this order (stratToUse ASC)
    quad_long_gggg__sumPnl = records__sql_quadTrioPnl[0][1] if records__sql_quadTrioPnl[0][1] is not None else 0 
    quad_long_rggg__sumPnl = records__sql_quadTrioPnl[1][1] if records__sql_quadTrioPnl[1][1] is not None else 0 
    quad_short_grrr_sumPnl = records__sql_quadTrioPnl[2][1] if records__sql_quadTrioPnl[2][1] is not None else 0 
    quad_short_rrrr_sumPnl = records__sql_quadTrioPnl[3][1] if records__sql_quadTrioPnl[3][1] is not None else 0 
    trio_long_ggg___sumPnl = records__sql_quadTrioPnl[4][1] if records__sql_quadTrioPnl[4][1] is not None else 0 
    trio_long_rgg___sumPnl = records__sql_quadTrioPnl[5][1] if records__sql_quadTrioPnl[5][1] is not None else 0 
    trio_short_grr__sumPnl = records__sql_quadTrioPnl[6][1] if records__sql_quadTrioPnl[6][1] is not None else 0 
    if len(records__sql_quadTrioPnl) == 8:
        trio_short_rrr__sumPnl = records__sql_quadTrioPnl[7][1] if records__sql_quadTrioPnl[7][1] is not None else 0 
    else:
        trio_short_rrr__sumPnl = 0

    quad_long_gggg__numOcc = records__sql_quadTrioPnl[0][2]
    quad_long_rggg__numOcc = records__sql_quadTrioPnl[1][2]
    quad_short_grrr_numOcc = records__sql_quadTrioPnl[2][2]
    quad_short_rrrr_numOcc = records__sql_quadTrioPnl[3][2]
    trio_long_ggg___numOcc = records__sql_quadTrioPnl[4][2]
    trio_long_rgg___numOcc = records__sql_quadTrioPnl[5][2]
    trio_short_grr__numOcc = records__sql_quadTrioPnl[6][2]
    if len(records__sql_quadTrioPnl) == 8:
        trio_short_rrr__numOcc = records__sql_quadTrioPnl[7][2]
    else:
        trio_short_rrr__numOcc = 0
    
    quad_long_gggg__each  = quad_long_gggg__sumPnl / quad_long_gggg__numOcc if None not in (quad_long_gggg__sumPnl, quad_long_gggg__numOcc) else 0
    quad_long_rggg__each  = quad_long_rggg__sumPnl / quad_long_rggg__numOcc if None not in (quad_long_rggg__sumPnl, quad_long_rggg__numOcc) else 0
    quad_short_grrr_each  = quad_short_grrr_sumPnl / quad_short_grrr_numOcc if None not in (quad_short_grrr_sumPnl, quad_short_grrr_numOcc) else 0
    quad_short_rrrr_each  = quad_short_rrrr_sumPnl / quad_short_rrrr_numOcc if None not in (quad_short_rrrr_sumPnl, quad_short_rrrr_numOcc) else 0

    trio_long_ggg___each  = trio_long_ggg___sumPnl / trio_long_ggg___numOcc if None not in (trio_long_ggg___sumPnl, trio_long_ggg___numOcc) else 0
    trio_long_rgg___each  = trio_long_rgg___sumPnl / trio_long_rgg___numOcc if None not in (trio_long_rgg___sumPnl, trio_long_rgg___numOcc) else 0
    trio_short_grr__each  = trio_short_grr__sumPnl / trio_short_grr__numOcc if None not in (trio_short_grr__sumPnl, trio_short_grr__numOcc) else 0

    if trio_short_rrr__numOcc != 0:
        trio_short_rrr__each  = trio_short_rrr__sumPnl / trio_short_rrr__numOcc if None not in (trio_short_rrr__sumPnl, trio_short_rrr__numOcc) else 0
    else:
        trio_short_rrr__each = 0
  
    dict_quadTrioPnl = {
        'quad_long_gggg__sumPnl' : quad_long_gggg__sumPnl,
        'quad_long_rggg__sumPnl' : quad_long_rggg__sumPnl,
        'quad_short_grrr_sumPnl' : quad_short_grrr_sumPnl,
        'quad_short_rrrr_sumPnl' : quad_short_rrrr_sumPnl,
        'trio_long_ggg___sumPnl' : trio_long_ggg___sumPnl,
        'trio_long_rgg___sumPnl' : trio_long_rgg___sumPnl,
        'trio_short_grr__sumPnl' : trio_short_grr__sumPnl,
        'trio_short_rrr__sumPnl' : trio_short_rrr__sumPnl,

        'quad_long_gggg__numOcc' : quad_long_gggg__numOcc,
        'quad_long_rggg__numOcc' : quad_long_rggg__numOcc,
        'quad_short_grrr_numOcc' : quad_short_grrr_numOcc,
        'quad_short_rrrr_numOcc' : quad_short_rrrr_numOcc,
        'trio_long_ggg___numOcc' : trio_long_ggg___numOcc,
        'trio_long_rgg___numOcc' : trio_long_rgg___numOcc,
        'trio_short_grr__numOcc' : trio_short_grr__numOcc,
        'trio_short_rrr__numOcc' : trio_short_rrr__numOcc,

        'quad_long_gggg__each' : quad_long_gggg__each,
        'quad_long_rggg__each' : quad_long_rggg__each,
        'quad_short_grrr_each' : quad_short_grrr_each,
        'quad_short_rrrr_each' : quad_short_rrrr_each,
        'trio_long_ggg___each' : trio_long_ggg___each,
        'trio_long_rgg___each' : trio_long_rgg___each,
        'trio_short_grr__each' : trio_short_grr__each,
        'trio_short_rrr__each' : trio_short_rrr__each
    }
    
    for key, value in dict_quadTrioPnl.items():
        if key[-6:] == 'sumPnl' or key[-4:] == 'each':
            dict_quadTrioPnl[key] = round(value, 2)

    return dict_quadTrioPnl

    # {{dict_quadTrioPnl['quad_long_gggg__sumPnl']}}
    # {{dict_quadTrioPnl['quad_long_rggg__sumPnl']}}
    # {{dict_quadTrioPnl['quad_short_grrr_sumPnl']}}
    # {{dict_quadTrioPnl['quad_short_rrrr_sumPnl']}}
    # {{dict_quadTrioPnl['trio_long_ggg___sumPnl']}}
    # {{dict_quadTrioPnl['trio_long_rgg___sumPnl']}}
    # {{dict_quadTrioPnl['trio_short_grr__sumPnl']}}
    # {{dict_quadTrioPnl['trio_short_rrr__sumPnl']}}

    # {{dict_quadTrioPnl['quad_long_gggg__numOcc']}}
    # {{dict_quadTrioPnl['quad_long_rggg__numOcc']}}
    # {{dict_quadTrioPnl['quad_short_grrr_numOcc']}}
    # {{dict_quadTrioPnl['quad_short_rrrr_numOcc']}}
    # {{dict_quadTrioPnl['trio_long_ggg___numOcc']}}
    # {{dict_quadTrioPnl['trio_long_rgg___numOcc']}}
    # {{dict_quadTrioPnl['trio_short_grr__numOcc']}}
    # {{dict_quadTrioPnl['trio_short_rrr__numOcc']}}

def fn_paramsWinnersVsLosers(windowName, n_1, 
                             wr=[], rt=-50, pf=0, 
                             tp=[], sl=[], ttGTE=0, ttE=0, 
                             tl=-6, wl=2, 
                             stratGroup=[], coinCountGTE=0, 
                             whichOne=74, whichColumn=32, 
                             coins=[]):
    
    print( f'fn_paramsWinnersVsLosers !%!%!%!%!%!%!%!%!%, '
           f'windowName={windowName}, n_1={n_1}, '
           f'wr={wr}, rt={rt}, pf={0}, '
           f'tp={tp}, sl={sl}, ttGTE={ttGTE}, ttE={ttE}, '
           f'tl={tl}, wl={wl}, '
           f'stratGroup={stratGroup}, coinCountGTE={coinCountGTE}, '
           f'whichOne={whichOne}, whichColumn={whichColumn}, '
           f'coins={coins}) '
 )
    tableNames4 = fn_get4tableNames(windowName, n_1)
    tb_ta_right = tableNames4['tb_ta_right']
    tb_temp     = tableNames4['tb_temp']
    tb_aps      = tableNames4['tb_aps']

    # str_winrate_GTE = str(wr)
    str_return_GTE  = str(rt)
    str_pf_GTE      = str(pf)    
    # str_TP_GTE      = str(tp) see below
    # str_SL_LTE      = str(sl) see below
    str_tt_GTE      = str(ttGTE)
    # str_tt_E        = str(ttE) see below
    str_tl_GTE      = str(tl)
    str_coinCount_GTE = str(coinCountGTE)
    
    # return winners, losers or both; default is both---------------------------
    if wl == 1:
        str_winnersOrLosers = 'WHERE pnl_716 > 0' # winners
    elif wl == 0:
        str_winnersOrLosers = 'WHERE pnl_716 < 0' # losers
    elif wl == 2:
        str_winnersOrLosers = '--wl is both'
    else:
        str_winnersOrLosers = 'error 230913_1694' # error
   
    # define a SINGLE tt OR list------------------------------------------------ now I think it should always be a list, even with one only
    if ttE == 0 or len(ttE) == 0:        
        str_tt_E = '--tt is any or see tt_GTE'
    elif isinstance(ttE, int):
        str_tt_E = f'AND "Total Trades" = {ttE}'
    elif isinstance(ttE, list):
        str_tt_E = ''
        for i, tt in enumerate(ttE):
            if i != 0:
                str_tt_E = str_tt_E + 'OR'
            str_tt_E = str_tt_E + f' "Total Trades" = {tt} '
            # print(str_tt_E)
        str_tt_E = f'AND ({str_tt_E})'
    # same for tp---------------------------------------------------------------
    if tp == 0 or len(tp) == 0:        
        str_tp_E = '--tp is any'
    elif isinstance(tp, int):
        str_tp_E = f'AND tbaps."sn_atrMultiplierTP" = {tp}'
    elif isinstance(tp, list):
        str_tp_E = ''
        for i, tp in enumerate(tp):
            if i != 0:
                str_tp_E = str_tp_E + 'OR'
            str_tp_E = str_tp_E + f' tbaps."sn_atrMultiplierTP" = {tp} '
        str_tp_E = f'AND ({str_tp_E})'
    # and sl--------------------------------------------------------------------
    if sl == 0 or len(sl) == 0:        
        str_sl_E = '--sl is any'
    elif isinstance(sl, int):
        str_sl_E = f'AND tbaps."sn_atrMultiplierSL" = {sl}'
    elif isinstance(sl, list):
        str_sl_E = ''
        for i, sl in enumerate(sl):
            if i != 0:
                str_sl_E = str_sl_E + 'OR'
            str_sl_E = str_sl_E + f' tbaps."sn_atrMultiplierSL" = {sl} '
        str_sl_E = f'AND ({str_sl_E})'
    # wr, just list should exist from now on------------------------------------
    if len(wr) == 0:        
        str_wr_sql = '--wr is any (empty list)'
    else:
        str_wr_sql = ''
        for i, wr in enumerate(wr):
            if i != 0:
                str_wr_sql = str_wr_sql + 'OR'
            str_wr_sql = str_wr_sql + f' ROUND(tbaps."Win Rate [%]"::DECIMAL , 1) = {wr} '
        str_wr_sql = f'AND ({str_wr_sql})'

    # stratGroup is now list----------------------------------------------------
    if len(stratGroup) == 0:        
        str_stratGroup_sql = '--stratGroup is any (empty list)'
    else:
        str_stratGroup_sql = ''
        for i, stratGroup in enumerate(stratGroup):
            if i != 0:
                str_stratGroup_sql = str_stratGroup_sql + 'OR'
            str_stratGroup_sql = str_stratGroup_sql + f' tbaps."sn_stratToUse" = \'{stratGroup}\' '
        str_stratGroup_sql = f'AND ({str_stratGroup_sql})'
    
    # coins list
    if len(coins) == 0:
        str_coins = '--coin list is any (emply list)'
    else:
        str_coins = ''
        for i, coin in enumerate(coins):
            if i != 0:
                str_coins = str_coins + 'OR'
            str_coins = str_coins + f' tbaps."vc_symbol" = \'{coin}USDT\' '
        str_coins = f'AND ({str_coins})'
        



    # only get top count coins and pnl_sum--------------------------------------       
    # 0 means we don't do coinCount, we can use 1 to mean we do coinCount, but with all coins
    if coinCountGTE == 0:
        exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_paramsWinnersVsLosers.pgsql').read())
        # print(f'%%% sql_paramsWinnersVsLosers was sent: coinCountGTE:::{coinCountGTE} stratGroup:::{coinCountGTE}')
    else:
        exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_paramsMostPrevalentCoins.pgsql').read())
        # print(f'### sql_paramsMostPrevalentCoins was sent: coinCountGTE:::{coinCountGTE} stratGroup:::{coinCountGTE}')

    # print(sql_paramsWinnersVsLosers)

    # for debug ----------------------------------------------------------------
    # t0 = time.perf_counter()
    cursor = fn_connectionCursor()
    cursor.execute(sql_paramsWinnersVsLosers)
    # t1 = time.perf_counter()
    # print(f'''seconds::{t1-t0:.3f}, windowName::{windowName}, n_1::{n_1}, wr={wr}, rt=-{rt}, pf={pf}, tp={tp}, sl={sl}, ttGTE={ttGTE}, ttE={ttE}, tl={tl}, wl={wl}, stratGroup={stratGroup}, coinCountGTE={coinCountGTE} whichOne={whichOne}, whichColumn={whichColumn}''')  

    records__sql_paramsWinnersVsLosers = cursor.fetchall()

    # df_queryResults = pd.DataFrame(records__sql_paramsWinnersVsLosers) 
    
    return records__sql_paramsWinnersVsLosers
    # return sql_paramsWinnersVsLosers
    # return df_queryResults

def fn_windowsNames_from_tb_aps_list(str_col):
    exec(open(Path(__file__).resolve().parent / 'sqlFiles\sql_tb_aps_list.pgsql').read())
    cursor = fn_connectionCursor()
    cursor.execute(sql_tb_aps_list)    
    records__sql_tb_aps_list = cursor.fetchall()
    
    # create list of tuples
    list_tb_aps = []
    n_1s = range(5, 9, 1)
    thisTuple = ()
    # create list of tuples
    for tb_aps in records__sql_tb_aps_list:        
        for n_1 in n_1s:
            thisTuple = ('window_n1', str_col, tb_aps[0][-8:-5], str(n_1))
            list_tb_aps.append(thisTuple)
    return list_tb_aps

   ## # create list of tuples
   ## for tb_aps in records__sql_tb_aps_list:        
   ##     for n_1 in n_1s:
   ##         listnewItems = {'whichOne': 'tttt', 'whichColumn': '1', 'windowName':tb_aps[0][-8:-5], 'n_1': str(n_1)}
   ##         list_tb_aps.append(listnewItems)
   ## return list_tb_aps

def fn_formatMoney(amount):
    amountFormatted = f'{"$" if amount > 0 else "-$"}{abs(amount):,.3f}'
    return amountFormatted








# # test the function
# import time
# t0 = time.perf_counter()
# print(fn_get4tableNames('923', 5))
# t1 = time.perf_counter()
# print(t1-t0, "seconds")    
