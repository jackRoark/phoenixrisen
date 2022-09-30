''' from vbt_multiTfMacdStochRsi.py
maFanDeltaMa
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
# ohlcv data -1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-1-
f = open("ta/SELECT.pgsql")         #dev ------------
# f = open("ta/SELECT_4months.pgsql") #prod -----------
psSql_select = f.read()
f.close()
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
# the function 111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111111
def fn_maFanDeltaMa(close, fanXfromY, deltaMa):
    # macd cross ===============================================================
    # BASE
    macdBASE_indResults = vbt.MACD.run(
                    close=close,
                    fast_window=8,
                    slow_window=21,
                    signal_window=5,
                    macd_ewm=True,
                    signal_ewm=True,
                    short_name='sn_macd',
                    hide_params=None,
                    hide_default=True)
    MACD_macd = macdBASE_indResults.macd
    MACD_sgnl = macdBASE_indResults.signal
    macd_crossover  = macdBASE_indResults.macd_crossed_above(MACD_sgnl).to_numpy()
    macd_crossunder = macdBASE_indResults.macd_crossed_below(MACD_sgnl).to_numpy()
    # MAs for fanXfromY and deltaMA ============================================
    ma5_df = vbt.MA.run(
                    close=close,
                    window=5,
                    ewm=True,
                    short_name='sn_ma5',
                    hide_params=None,
                    hide_default=True).ma
    ma21_df = vbt.MA.run(
                    close=close,
                    window=21,
                    ewm=True,
                    short_name='sn_ma21',
                    hide_params=None,
                    hide_default=True).ma
    ma55_df = vbt.MA.run(
                    close=close,
                    window=55,
                    ewm=True,
                    short_name='sn_ma55',
                    hide_params=None,
                    hide_default=True).ma
    ma200_df = vbt.MA.run(
                    close=close,
                    window=200,
                    ewm=True,
                    short_name='sn_ma200',
                    hide_params=None,
                    hide_default=True).ma
    ma5_np = ma5_df.to_numpy()
    ma21_np = ma21_df.to_numpy()
    ma55_np = ma55_df.to_numpy()
    ma200_np = ma200_df.to_numpy()    
    # fanXfromY ================================================================
    if fanXfromY == 'fan3from5':
        fanXfromY_long  = (ma5_np > ma21_np) & (ma21_np > ma55_np)
        fanXfromY_short = (ma5_np < ma21_np) & (ma21_np < ma55_np)
    elif fanXfromY == 'fan4from5':
        fanXfromY_long  = (ma5_np > ma21_np) & (ma21_np > ma55_np) & (ma55_np > ma200_np)
        fanXfromY_short = (ma5_np < ma21_np) & (ma21_np < ma55_np) & (ma55_np < ma200_np)
    elif fanXfromY == 'fan3from21':
        fanXfromY_long  =                      (ma21_np > ma55_np) & (ma55_np > ma200_np)
        fanXfromY_short =                      (ma21_np < ma55_np) & (ma55_np < ma200_np)
    else:
        pass    
    # deltaMa ==================================================================
    #  the difference in ema21 value from current to x bars back, in percentage
    deltaMA21_08bars = ma21_df - ma21_df.shift(8)
    deltaMA21_08bars_percent = deltaMA21_08bars * 100 / ma21_df
    # deltaMA05_02bars = ta.change(current05, 2)
    # deltaMA05_02bars_percent = deltaMA05_02bars * 100 / current05
    deltaMa_bull = (deltaMA21_08bars_percent >  deltaMa/10)
    deltaMa_bear = (deltaMA21_08bars_percent < -deltaMa/10)

    print(type(macd_crossover))#df
    print(type(fanXfromY_long))#np
    print(type(deltaMa_bull))#df

    # for entries/exits=========================================================
    # all must be true for long
    side = np.where( (macd_crossover  & fanXfromY_long  & deltaMa_bull),  1, 0   )
    # crossUNDER this time and true for the rest
    side = np.where( (macd_crossunder & fanXfromY_short & deltaMa_bear), -1, side)
    # ^^^didn't actually need .to_numpy() for the dfs for above to work..hmmm...
 
    # print('macd_crossover  , fanXfromY_long  , deltaMa_bull')
    # print(macd_crossover  , fanXfromY_long  , deltaMa_bull)
    # print('macd_crossunder , fanXfromY_short , deltaMa_bear')
    # print(macd_crossunder , fanXfromY_short , deltaMa_bear)

    return side
print(fn_maFanDeltaMa(df_ohlcv_close5m,
    fanXfromY = 'fan3from21', 
    deltaMa   = 2)[-100:])
quit()
'''
# IndicatorFactory (what to pass into the fn)222222222222222222222222222222222222222222222222222222222222222222222222222
ind_maFanDeltaMa = vbt.IndicatorFactory(
    class_name="cn_soheilAdvanced5min",
    short_name="sn",
    input_names=["close"],#I'm not passing in the other 3 price arrays
    param_names=["stochCrossee","rsiCrossee", "macdOption"],
    output_names=["side"]
).from_apply_func(
    fn_maFanDeltaMa, 
    # defaults-----:
    fanXfromY = fan3from21, 
    deltaMa =  4)
# run indicator, get results for entries/exits 3333333333333333333333333333333333333333333333333333333333333333333333333
results = ind_maFanDeltaMa.run(
    df_ohlcv_close5m, 
    # force defaults by commenting below-------
    fanXfromY = fan3from5, 
    deltaMa =  np.arange(1,5,1,int), #[1 2 3 4])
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
'''