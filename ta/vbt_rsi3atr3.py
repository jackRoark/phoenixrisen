''' from vbt_rsi3atr3.py

'''
import vectorbt as vbt
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 1002)
pd.set_option('display.width', 1003)
pd.set_option('display.max_colwidth', 150)
import numpy as np
import datetime, time
import talib 
import config_ta
from numba import njit, jit
print("waiting...")
timeStart = datetime.datetime.utcnow()
print("start", timeStart, flush=True)
# ohlcv data -1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-
f = open("ta/SELECT.pgsql")         #dev ------------
# f = open("ta/SELECT_4months.pgsql") #prod -----------
psSql_select = f.read()
f.close()
sql                   = psSql_select
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
df_ohlcv  = pd.read_sql_query(sql, connection_SQLAlchemy, index_col='in_spacetime')#, parse_dates='ms'
df_ohlcv.index = pd.to_datetime(df_ohlcv.index, unit='ms')
# ohlcv 5m 0000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
df_ohlcv_close5m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_high5m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_high']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
df_ohlcv_low5m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_low']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
# the function 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
def fn_rsi3atr3(close, rsiWindow, rsiBoundary, atrMultiplier):    
    # rsi ======================================================================
    # rsiWindow
    RSI_indic = vbt.IndicatorFactory.from_talib('RSI')
    rsi_indicResults = RSI_indic.run(close, rsiWindow)
    # rsiBoundary
    rsiBoundaryBull = (rsi_indicResults.real <=        rsiBoundary ).to_numpy()
    rsiBoundaryBear = (rsi_indicResults.real >= (100 - rsiBoundary)).to_numpy()        
    # atr ======================================================================
    ATR_indic = vbt.IndicatorFactory.from_talib('ATR')
    atr_indicResults = ATR_indic.run(
                    high=df_ohlcv_high5m,
                    low=df_ohlcv_low5m,
                    close=close,
                    timeperiod=14)
    atr = atr_indicResults.real
    bandUpper = (close + atr * atrMultiplier).to_numpy()
    bandLower = (close - atr * atrMultiplier).to_numpy()    
    # for entries===============================================================
    side = np.where(rsiBoundaryBull,  1, 0   )
    side = np.where(rsiBoundaryBear, -1, side)
    # for exits=================================================================
    tp   = np.where(rsiBoundaryBull, bandUpper, 0 ) # if bull, tp is up   (if no bull, no order (for now))
    tp   = np.where(rsiBoundaryBear, bandLower, tp) # if bear, tp is down (if no bear, then either bull or nothing--get what bull said above)
    sl   = np.where(rsiBoundaryBull, bandLower, 0 ) # if bull, sl is down (if no bull, no order for now (check bear below))
    sl   = np.where(rsiBoundaryBear, bandUpper, sl) # if bear, sl is down (if no bear, then leave what above said (bull or nothing))
    # they get spit out as dfs again
    return side, tp, sl
# IndicatorFactory (what to pass into the fn)222222222222222222222222222222222222222222222222222222222222222222222222222
ind_rsi3atr3 = vbt.IndicatorFactory(
        class_name="cn_rsi3atr3",
        short_name="sn",
        input_names=["close"],#I'm not passing in the other 3 price arrays-->you should
        param_names=['rsiWindow', 'rsiBoundary', 'atrMultiplier'],
        output_names=["side", "tp", "sl"]
).from_apply_func(
        fn_rsi3atr3, 
        # defaults-----:
        rsiWindow     = 3, 
        rsiBoundary   = 10,
        atrMultiplier = 3)
# run indicator, get results for entries/exits 3333333333333333333333333333333333333333333333333333333333333333333333333
results = ind_rsi3atr3.run(
        close = df_ohlcv_close5m, 
        # force defaults by commenting below-------
        # rsiWindow     = [2, 3],
        # rsiBoundary   = [10, 15],
        # atrMultiplier = [2, 3, 4], 
        param_product=True)

# create entries/exits 4444444444444444444444444444444444444444444444444444444444444444444444444444444444444444444444444
df_entries       = results.side ==  1
df_short_entries = results.side == -1
df_tp            = results.tp
df_sl            = results.sl

# print("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv high")
# print(df_ohlcv_high5m.iloc[0:160]    )
# print("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv enter long")
# print(df_entries.iloc[0:160]    )
# print("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv enter short")
# print(df_short_entries.iloc[0:160])
# print("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv tp tp tp tp" )
# print(df_tp.iloc[0:300]           )
# print("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv sl sl sl sl ")
# print(df_sl.iloc[0:300]           )
# quit()

np_entries       =       df_entries.to_numpy()#[14:43,0:]
np_short_entries = df_short_entries.to_numpy()#[14:43,0:]
np_tp            =            df_tp.to_numpy()#[14:43,0:]
np_sl            =            df_sl.to_numpy()#[14:43,0:]

np_ohlc_close5m = df_ohlcv_close5m.to_numpy()#[14:43,0:]
np_ohlc_high5m  = df_ohlcv_high5m.to_numpy()#[14:43,0:]
np_ohlc_low5m   = df_ohlcv_low5m.to_numpy()#[14:43,0:]

@njit
def adjust_sl_func_nb(c, *adjust_sl_args):
    sl_orig    = np_sl[c.i, c.col]
    close_orig = np_ohlc_close5m[c.init_i, c.col]
    high_now   = np_ohlc_high5m[c.i, c.col]
    low_now    = np_ohlc_low5m[c.i, c.col]
    close_now  = c.val_price_now
    if   sl_orig > close_orig:
        sl_adj = sl_orig - (high_now - close_now)
    elif sl_orig < close_orig:
        sl_adj = sl_orig + (close_now - low_now)
    else:
        print('error', sl_orig , close_orig, high_now, low_now)
    sl_stop   = abs((sl_adj - close_now)/close_now)
    # print(c.i, c.col, 
    #     '      sl_orig   :::', sl_orig  , 
    #     '______high_now  :::', high_now , 
    #     '______close_orig:::', close_orig , 
    #     '______low_now   :::', low_now  , 
    #     '______close_now :::', close_now, 
    #     '______sl_adj    :::', sl_adj,  
    #     '______sl_stop   :::', sl_stop  
    #     )        
    if sl_orig+1 > sl_orig:
        return sl_stop, False
    return c.curr_stop, c.curr_trail
@njit
def adjust_tp_func_nb(c, *adjust_tp_args):                           # aborting the "bring upper/lower to close"            
    tp_orig    = np_tp[c.i, c.col]                                   # got too complicated and wouldn't even 
    tp_origA   = np_tp[c.init_i, c.col]                              # work right because the profit gets fucked
    close_orig = np_ohlc_close5m[c.init_i, c.col]                    # when you move the tp. see "bring upper/lower to 
    high_now   = np_ohlc_high5m[c.i, c.col]                          # close" google drawing.
    low_now    = np_ohlc_low5m[c.i, c.col]                           # the "i" v. "i_init" was confusing but I know you
    close_now  = c.val_price_now                                     # can use it to delta order entryorder exit
    # bring the tp past the high, down to the close...               # see i_init.txt 
    if   tp_orig > close_orig:                                       #  
        tp_adj = tp_orig - (high_now - close_now)                    #  
    # ...or up to the close, past the low, if it's a lower           #  
    elif tp_orig < close_orig:                                       #  
        tp_adj = tp_orig + (close_now - low_now)                     #  
    else:                                                            #  
        print('error', tp_orig , close_orig, high_now, low_now)      #  
    # now turn the tp into a percentage delta                        #  
    tp_stop   = abs((tp_adj - close_now)/close_now)                  #  
    print(c.i, c.col, 
        '      tp_orig   :::', tp_orig  , 
        '______tp_origA  :::', tp_origA  , 
        '______high_now  :::', high_now , 
        '______close_orig:::', close_orig , 
        '______low_now   :::', low_now  , 
        '______close_now :::', close_now, 
        '______tp_adj    :::', tp_adj,  
        '______tp_stop   :::', tp_stop 
        )        
    if tp_orig+1 > tp_orig:
        return tp_stop
    return c.curr_stop

# portfolio takes in entries/exits 5555555555555555555555555555555555555555555555555555555555555555555555555555555555555
pf = vbt.Portfolio.from_signals(
        close         = df_ohlcv_close5m, 
        entries       = df_entries, 
        exits         = False,
        short_entries = False, 
        short_exits   = False,
        upon_opposite_entry='ignore',
        adjust_sl_func_nb=adjust_sl_func_nb,
        adjust_sl_args=(np_ohlc_high5m, np_ohlc_low5m, np_sl),
        adjust_tp_func_nb=adjust_tp_func_nb,
        adjust_tp_args=(np_ohlc_high5m, np_ohlc_low5m, np_tp)
        )         
quit()
# pf parameters and metrics666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666666
# ====(parameters on ALL metrics in under "lists" below)========================
# all parameters on a specific metric, sorted/grouped by params, 
totalReturns = pf.total_return()
# then sorted by metric DESC
# totalReturns_sorted = totalReturns.sort_values(ascending=False)
# write both to "totalReturns.txt" total first, then append...
f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/totalReturns.txt", "w")
f.write("**total_return** on all parameters combinations for all coins\n"
        "(then sorted DESC afterwards)\n\n" +
        # str(totalReturns) + "\n\n" + 
        # str(totalReturns_sorted) +  "\n\n" + 
        "see db tb_allParamsStats" 
        )
f.close()
#see bottom, "# lists:..."

# ...metrics (just 4) on ALL coins together for a summary
str_metricsStatsPortfolio = pf.stats(metrics=[
                        'start_value', 
                        'end_value' ,
                        'total_return' ,
                        'win_rate'
                        ], group_by=True).to_string()
# append to above file
f_metrics1 = open("D:/_/gitRepos/phoenixRisen/ta/f_write/totalReturns.txt", "a")  # append mode
f_metrics1.write("\n\n" + str_metricsStatsPortfolio)
f_metrics1.close()

# pf stats (portfolio/trades/orders)============================================
#region: foo
stats_portfolio = pf.stats(group_by=True).to_string()
f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders.txt", "w")
f.write("\n\n" + stats_portfolio)
f.close()
# intead of stats again for trades, just get metrics for
# the ones not found in stats for portfolio above             
stats_trades = pf.trades.stats(group_by=True)  
# print(stats_trades)
str_metricsStatsTrades = pf.trades.stats(metrics=[
                    'first_trade_start',
                    'last_trade_end',
                    'coverage',
                    'overlap_coverage',
                    'total_records',
                    'total_long_trades',
                    'total_short_trades',
                    'winning_streak',
                    'losing_streak',
                    'sqn'
                    ], group_by=True).to_string()
f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders.txt", "a")  # append mode
f.write("\n\n\nfrom TRADES.stats, not found above:\n\n" + str_metricsStatsTrades)
f.close()
# and the same goes for orders
str_metricsStatsOrders = pf.orders.stats(metrics=[
                    'total_buy_orders',
                    'total_sell_orders',
                    'min_size',
                    'max_size',
                    'avg_size',
                    'avg_buy_size',
                    'avg_sell_size',
                    'avg_buy_price',
                    'avg_sell_price',
                    'total_fees',
                    'min_fees',
                    'max_fees',
                    'avg_fees',
                    'avg_buy_fees',
                    'avg_sell_fees'
                    ], group_by=True).to_string()
f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders.txt", "a")  # append mode
f.write("\n\n\nfrom ORDERS.stats, not found above:\n\n" + 
        str_metricsStatsOrders +  "\n\n" + 
        "start time:::" + str(timeStart) + "\n" +
        "  end time:::" + str(datetime.datetime.utcnow()))
f.close()
#endregion

# pf stats (portfolio/trades/orders)==WINNER only===============================
# and the winner is:
indexOfMax = totalReturns.idxmax()
stats_portfolio_WINNER = pf[indexOfMax].stats().to_string()
f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders_WINNER.txt", "w")
str_metricsStatsOrders_WINNER = pf[indexOfMax].stats(metrics=[
                        'start_value', 
                        'end_value' ,
                        'total_return' ,
                        'win_rate'
                    ]).to_string()
f.write(str_metricsStatsOrders_WINNER +  "\n\n")
f.write('[WINNER: ' + str(indexOfMax) + ']\n\n' + stats_portfolio_WINNER)
str_metricsStatsTrades_WINNER = pf[indexOfMax].trades.stats(metrics=[
                    'first_trade_start',
                    'last_trade_end',
                    'coverage',
                    'overlap_coverage',
                    'total_records',
                    'total_long_trades',
                    'total_short_trades',
                    'winning_streak',
                    'losing_streak',
                    'sqn'
                    ]).to_string()
f.write("\n\n\n[WINNER] from TRADES.stats, not found above:\n\n" + str_metricsStatsTrades_WINNER)
str_metricsStatsOrders_WINNER = pf[indexOfMax].orders.stats(metrics=[
                    'total_buy_orders',
                    'total_sell_orders',
                    'min_size',
                    'max_size',
                    'avg_size',
                    'avg_buy_size',
                    'avg_sell_size',
                    'avg_buy_price',
                    'avg_sell_price',
                    'total_fees',
                    'min_fees',
                    'max_fees',
                    'avg_fees',
                    'avg_buy_fees',
                    'avg_sell_fees'
                    ]).to_string()
f.write("\n\n\n[WINNER] from ORDERS.stats, not found above:\n\n" + 
        str_metricsStatsOrders_WINNER +  "\n\n" + 
        "start time:::" + str(timeStart) + "\n" +
        "  end time:::" + str(datetime.datetime.utcnow()))
f.close()
str_metricsStatsPortfolio = pf.stats(metrics=[
                        'start_value', 
                        'end_value' ,
                        'total_return' ,
                        'win_rate'
                        ], group_by=True).to_string()

# lists: entry/exits/trades/positions/orders (closedPNL)========================
# switch these 2 on/off
# entries.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/entries.csv')
# short_entries.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/short_entries.csv')

df_tradesList = pf[indexOfMax].entry_trades.records_readable
df_ordersList = pf[indexOfMax].orders.records_readable
# df_allParamsStats = pf.stats(agg_func=None)-->MOVED DOWN
# switch these 3 on/off
df_tradesList.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/trades.csv')
df_ordersList.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/orders.csv') 
# df_allParamsStats.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/allParamsStats.csv')-->MOVED DOWN

# charts========================================================================
# 3 charts (ord,pnl,cum)
# pf[indexOfMax].plot().update_layout(width=1820, height=851, xaxis_title='WINNER_____________').show() -->WAS CRASHING
names = {'variable':f'{indexOfMax[0]}_{indexOfMax[1]}_{indexOfMax[2]}'}
pf[indexOfMax].plot_cum_returns(width=1820, height=250, xaxis_title=names['variable']).show() 
# boxes
pf[indexOfMax].plot_trades().update_layout(width=1820, height=851, xaxis_title=names['variable']).show() 

# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
# from above
print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())
df_allParamsStats = pf.stats(agg_func=None)
df_allParamsStats.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/allParamsStats.csv') 



# from cvsToPostgres.py=========================================================
from sqlalchemy import create_engine
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
engine = connection_SQLAlchemy
filenameOhneExt = "allParamsStats"
fullPath = "D:/_/gitRepos/phoenixRisen/ta/f_write/" + filenameOhneExt + ".csv"
tableName = "tb_" + filenameOhneExt
df=pd.read_csv(fullPath)
df.to_sql(tableName, engine, if_exists='replace')
