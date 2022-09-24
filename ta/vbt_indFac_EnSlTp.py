#region: foo
#region: data
''' combining vectorbtTwo_thad.py and vectorbtThree_thad.py  (indicatorFacory + 
e,sl,tp)
'''
import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime, time
import talib 
import config_ta
print("waiting...")
timeStart = datetime.datetime.utcnow()
print("start", timeStart, flush=True)
# f = open("ta/SELECT.pgsql")         #dev
f = open("ta/SELECT_4months.pgsql") #prod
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
# MY data-----------------------------------------------------------------------
df_ohlcv_close = df_ohlcv.copy().\
            groupby('vc_coin')['dp_close']\
                .resample('5min')\
                .last()\
                .unstack()\
                .T 
#endregion

# the function 11111111111111111111111111111111111111111111111111111111111111111
def fn_10021deltaPercent(close, deltaPercent, emaFastLen):
    ema_100 = vbt.MA.run(close, 100).ma.to_numpy()
    emaFast = vbt.MA.run(close, emaFastLen).ma.to_numpy()

    # Percentage Increase = [ (Final Value - Starting Value) / |Starting Value| ] × 100
    pi = ((emaFast - ema_100) / ema_100) * 100
    # roll 1 forward via y-axis to get previous date
    piRoll = np.roll(pi, 1, axis=0)

    # crossOver = piRoll < deltaPercent < pi:
    crossed = np.where( (piRoll <  deltaPercent) & ( deltaPercent < pi), -1, 0)  # OPPOSITE ------------------------------------------------------------
    # crossUnder:
    crossed = np.where( (piRoll > -deltaPercent) & (-deltaPercent > pi), 1, crossed)

    return crossed
    # return pi, piRoll, crossed
# print(fn_10021deltaPercent(df_ohlcv_close, 0.05, 21))
# quit()

# IndicatorFactory (what to pass into the fn)22222222222222222222222222222222222
ind_10021deltaPercent = vbt.IndicatorFactory(
    class_name="cn_10021deltaPercent",
    short_name="sn",
    input_names=["close"],
    param_names=["deltaPercent","emaFastLen"],
    output_names=["crossed"]
).from_apply_func(
    fn_10021deltaPercent, 
    # defaults-----:
    deltaPercent = 0.5, 
    emaFastLen = 21
)

# run indicator, get results for entries/exits 333333333333333333333333333333333
results = ind_10021deltaPercent.run(
    df_ohlcv_close, 
    # force defaults by commenting below-------
    deltaPercent = [1.0, 0.5, 0.2, 0.1], #[1.0, 0.5, 0.2, 0.1]
    emaFastLen = [9, 21, 55], #[9, 21, 55]
    param_product=True
)

# print("results.on_signalvvvvvvvvvvvvvvvvvvvvvvvvv")
# print(results.crossed)

# create entries/exits 444444444444444444444444444444444444444444444444444444444
# crossover
entries         = results.crossed ==  1
short_entries   = results.crossed == -1

print(entries)
print(short_entries)
quit()
# portfolio takes in entries/exits 555555555555555555555555555555555555555555555 
pf = vbt.Portfolio.from_signals(
        df_ohlcv_close, 
        entries = entries, 
        exits = False,
        short_entries = short_entries, 
        short_exits = False,
        tp_stop=0.0125,
        sl_stop=0.010,
        upon_opposite_entry='ignore'

#         # fixed_fees=

#         # stop_entry_price
#         # stop_exit_price
#         # upon_stop_exit
#         # upon_stop_update 
#       adjust_sl_func_nb=no_adjust_sl_func_nb,
#       adjust_sl_args=(),
#       adjust_tp_func_nb=no_adjust_tp_func_nb,
#       adjust_tp_args=(),
    ) 

#endregion
# pf parameters and metrics=====================================================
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
f.write('[WINNER: ' + str(indexOfMax) + ']\n\n' + stats_portfolio_WINNER)
f.close()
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
f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders_WINNER.txt", "a")  # append mode
f.write("\n\n\n[WINNER] from TRADES.stats, not found above:\n\n" + str_metricsStatsTrades_WINNER)
f.close()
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
f = open("D:/_/gitRepos/phoenixRisen/ta/f_write/stats_portfolioTradesOrders_WINNER.txt", "a")  # append mode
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
# entries.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/entries.csv')
# short_entries.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/short_entries.csv')
df_tradesList = pf[indexOfMax].entry_trades.records_readable
df_ordersList = pf[indexOfMax].orders.records_readable
df_allParamsStats = pf.stats(agg_func=None)

df_tradesList.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/trades.csv')
df_ordersList.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/orders.csv') 
df_allParamsStats.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/allParamStats.csv') 

# charts========================================================================
# 3 charts (ord,pnl,cum)
pf[indexOfMax].plot().update_layout(width=1820, height=851, xaxis_title='WINNER_____________').show() 
# boxes
pf[indexOfMax].plot_trades().update_layout(width=1820, height=851, xaxis_title='WINNER_____________').show() 

# ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^

print("timeStart", timeStart)
print("time__End", datetime.datetime.utcnow())