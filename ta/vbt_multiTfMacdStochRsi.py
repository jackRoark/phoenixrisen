''' from vbt_indFac_EnSlTp_TEST_STATS.py
test multi-timeframe resample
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
print("waiting...")
timeStart = datetime.datetime.utcnow()
print("start", timeStart, flush=True)
f = open("ta/SELECT.pgsql")         #dev ------------
# f = open("ta/SELECT_4months.pgsql") #prod -----------
psSql_select = f.read()
f.close()
DB_HOST = '127.0.0.1'  
DB_NAME = 'postgres'  
DB_USER = 'postgres'      
DB_PASS = 'p7432ttP'      
DB_PORT = '5432'      
sql                   = psSql_select
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
df_ohlcv  = pd.read_sql_query(sql, connection_SQLAlchemy, index_col='in_spacetime')#, parse_dates='ms'
df_ohlcv.index = pd.to_datetime(df_ohlcv.index, unit='ms')
# ohlcv 5m, 30m 00000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000000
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
df_ohlcv_close30m = df_ohlcv.copy()\
                .groupby('vc_coin')['dp_close']\
                .resample('30min')\
                .last()\
                .unstack()\
                .T 
# the function 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
def fn_soheilAdvanced5min(close, stochCrossee, rsiCrossee, macdOption):
    # macd 30 min===============================================================
    # BASE
    macdBASE_indResults = vbt.MACD.run(
                    close=df_ohlcv_close30m,
                    fast_window=12,
                    slow_window=26,
                    signal_window=9,
                    macd_ewm=False,
                    signal_ewm=False,
                    short_name='sn_macd30',
                    hide_params=None,
                    hide_default=True)
    # 30 only
    MACD_30_macd = macdBASE_indResults.macd
    MACD_30_sgnl = macdBASE_indResults.signal
    # print(MACD_30_macd.head(100))
    # print(MACD_30_sgnl.head(100))
    # 30 aligned with 5; the 3 values
    MACD_30_5_macd, _ = MACD_30_macd.align(df_ohlcv_close5m, broadcast_axis=0, method='bfill', join='right')  
    MACD_30_5_sgnl, _ = MACD_30_sgnl.align(df_ohlcv_close5m, broadcast_axis=0, method='bfill', join='right')  
    MACD_30_5_hist    = MACD_30_5_macd - MACD_30_5_sgnl
    print(MACD_30_5_macd.loc['2022-09-25 15:50:00':'2022-09-25 17:50:00'])
    
    # # the calculations are for up to xx:59, so xx:00 has just started and hasn't 
    # # closed yet, so use previous group. it matches tradingview this way
    # print("vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv  macd vvvv")
    # print(MACD_30_5_macd.loc['2022-09-25 15:50:00':'2022-09-25 17:50:00'].shift(6))

    # print("signalvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv sigmal vvvv")
    # print(MACD_30_5_sgnl.loc['2022-09-25 15:50:00':'2022-09-25 17:50:00'].shift(6))

    # print("MACD_30_5_hist.loc[mask]vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv hist vvvv")
    # print(MACD_30_5_hist.loc['2022-09-25 15:50:00':'2022-09-25 17:50:00'].shift(6))


    # the 3 values, previous
    MACD_30_5_macd_roll6 = np.roll(MACD_30_5_macd.to_numpy(), 6, axis=0)
    MACD_30_5_sgnl_roll6 = np.roll(MACD_30_5_sgnl.to_numpy(), 6, axis=0)
    MACD_30_5_hist_roll6 = MACD_30_5_macd_roll6 - MACD_30_5_sgnl_roll6
    print(MACD_30_5_hist_roll6.dtype)
    # the increase is either true or false
    # hist30Increase = MACD_30_5_hist_roll6 < MACD_30_5_hist
    hist30Option = None
    if macdOption == 'increase':
        hist30Option = (MACD_30_5_hist_roll6 < MACD_30_5_hist).to_numpy()
    elif macdOption == 'positive':
        hist30Option = MACD_30_5_hist > 0
    elif macdOption == 'eliminate':
        hist30Option = True
    else:
        hist30Option == "error"
    # stoch cross===============================================================
    # from soheil v=uv4wRxJLmPU
    periodK = 13
    smoothK = 8
    periodD = 3
    # from tradingview
    # k_pre = ta.stoch(close, high, low, periodK)
    # k = ta.sma(k_pre, smoothK)
    # d = ta.sma(k, periodD)
    k_pre = vbt.STOCH.run(
                    high=df_ohlcv_high5m,
                    low=df_ohlcv_low5m,
                    close=df_ohlcv_close5m,
                    k_window=periodK,
                    d_window=periodD,
                    d_ewm=False,
                    short_name='sn_stoch',
                    hide_params=None,
                    hide_default=True)
    k = vbt.MA.run(
                    close=k_pre.percent_k,
                    window=smoothK,
                    ewm=False,
                    short_name='sn_ma_k',
                    hide_params=None,
                    hide_default=True)
    d = vbt.MA.run(
                    close=k.ma,
                    window=periodD,
                    ewm=False,
                    short_name='sn_ma_d',
                    hide_params=None,
                    hide_default=True)
    stoch_crossover  = k.ma_crossed_above(d).to_numpy()
    stoch_crossunder = k.ma_crossed_below(d).to_numpy()
    # stoch LT 50===============================================================
    # for long, stoch is below 50, heading up. a negative delta ("stochCrossee") 
    # will tighten it and give less signals, but might increase return. 
    stochMidlineLong  = 50 + stochCrossee # -35 = 15: gotta cross up from under 15
    stochMidlineBoolBull = (k.ma < stochMidlineLong ).to_numpy()
    stochMidlineShort = 50 - stochCrossee # +35 = 85: gotta cross down from above 85
    stochMidlineBoolBear = (k.ma > stochMidlineShort).to_numpy()
    #### rsi GT 50=================================================================
    #### talib gives better results than vbt.RSI ex: ADA: almost, DOT: exact
    #### h-ttps://github.com/polakowo/vectorbt/issues/113#issuecomment-798974097
    ###RSI_indic = vbt.IndicatorFactory.from_talib('RSI')
    ###rsi_indicResults = RSI_indic.run(df_ohlcv_close5m)
    #### for long, rsi above 50 is required. a positive delta will tighten it and 
    #### give less signals
    ###rsiMidlineLong  = 50 + stochCrossee # +35 = 85: gotta be above 85
    ###rsiMidlineShort = 50 - stochCrossee # -35 = 15: gotta be below 15
    ###rsiMidlineBoolBull = (rsi_indicResults.real > rsiMidlineLong ).to_numpy()
    ###rsiMidlineBoolBear = (rsi_indicResults.real < rsiMidlineShort).to_numpy()
    # entries/exits=============================================================
    # all must be true for long
    side = np.where((stoch_crossover  & stochMidlineBoolBull &                hist30Option ),  1, 0   ) # & rsiMidlineBoolBull
    # crossUNDER this time and NOT False for the rest-->it's just the hist now                     #     
    side = np.where((stoch_crossunder & stochMidlineBoolBear & np.logical_not(hist30Option)), -1, side) # & rsiMidlineBoolBear
    # print(stoch_crossover, stochMidlineBoolBull, hist30Option)
    return side
fn_soheilAdvanced5min(df_ohlcv_close5m,
    stochCrossee = 0, 
    rsiCrossee   = 0,
    macdOption = 'increase')
quit()
# IndicatorFactory (what to pass into the fn)222222222222222222222222222222222222222222222222222222222222222222222222222
ind_soheilAdvanced5min = vbt.IndicatorFactory(
    class_name="cn_soheilAdvanced5min",
    short_name="sn",
    input_names=["close"],#I'm not passing in the other 3 price arrays
    param_names=["stochCrossee","rsiCrossee", "macdOption"],
    output_names=["side"]
).from_apply_func(
    fn_soheilAdvanced5min, 
    # defaults-----:
    stochCrossee = 0, 
    rsiCrossee   = 0,
    macdOption = 'increase')
# run indicator, get results for entries/exits 3333333333333333333333333333333333333333333333333333333333333333333333333
results = ind_soheilAdvanced5min.run(
    df_ohlcv_close5m, 
    # force defaults by commenting below-------
    # stochCrossee = [-20, 0, 20], #np.arange(-35, 36, 10, int), #[-35, -25, -15,  -5,   5,  15,  25,  35]
    # rsiCrossee   = np.arange(-35, 36, 10, int),
    # macdOption   = ['increase', 'positive', 'eliminate'], #['increase', 'positive', 'eliminate']
    param_product=True)
# create entries/exits 4444444444444444444444444444444444444444444444444444444444444444444444444444444444444444444444444
entries         = results.side ==  1
short_entries   = results.side == -1

# portfolio takes in entries/exits 5555555555555555555555555555555555555555555555555555555555555555555555555555555555555
pf = vbt.Portfolio.from_signals(
        df_ohlcv_close5m, 
        entries = entries, 
        exits = False,
        short_entries = short_entries, 
        short_exits = False,
        tp_stop=0.0126, #0.020 0.0126
        sl_stop=0.0100, #0.015 0.0110
        upon_opposite_entry='ignore')         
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

# df_tradesList = pf[indexOfMax].entry_trades.records_readable
# df_ordersList = pf[indexOfMax].orders.records_readable
# df_allParamsStats = pf.stats(agg_func=None)-->MOVED DOWN
# switch these 3 on/off
# df_tradesList.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/trades.csv')
# df_ordersList.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/orders.csv') 
# df_allParamsStats.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/allParamsStats.csv')-->MOVED DOWN

# charts========================================================================
# 3 charts (ord,pnl,cum)
# pf[indexOfMax].plot().update_layout(width=1820, height=851, xaxis_title='WINNER_____________').show() -->WAS CRASHING
names = {'variable':indexOfMax}
pf[indexOfMax].plot_cum_returns(width=1820, height=250, xaxis_title='WINNER_____________', ).show() 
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
