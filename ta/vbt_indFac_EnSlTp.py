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
print("start", datetime.datetime.utcnow(), flush=True)
# SELECT_4months
f = open("ta/SELECT.pgsql")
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
    crossed = np.where( (piRoll <  deltaPercent) & ( deltaPercent < pi), 1, 0)
    # crossUnder:
    crossed = np.where( (piRoll > -deltaPercent) & (-deltaPercent > pi), -1, crossed)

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
    deltaPercent = 0.5, 
    emaFastLen = 21
)

# run indicator, get results for entries/exits 333333333333333333333333333333333
results = ind_10021deltaPercent.run(
    df_ohlcv_close, 
    # force defaults-------
    # deltaPercent = [1.0, 0.5], #[1.0, 0.5, 0.2, 0.1]
    # emaFastLen = [21, 55], #[9, 21, 55]
    param_product=True
)

# print("results.on_signalvvvvvvvvvvvvvvvvvvvvvvvvv")
# print(results.crossed)

# create entries/exits 444444444444444444444444444444444444444444444444444444444
# crossover
entries         = results.crossed ==  1
short_entries   = results.crossed == -1
# print("entries/short_entries vvvvvvvvvvvvvvvvvvvvvvvvv")
# print(entries)
# print(short_entries)
entries.to_csv('c:/temp/entries.csv')
short_entries.to_csv('c:/temp/short_entries.csv', '\t')


pf = vbt.Portfolio.from_signals(
        df_ohlcv_close, 
        entries = entries, 
        exits = False,
        short_entries = short_entries, 
        short_exits = False,
        tp_stop=0.05,
        sl_stop=0.02,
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

# pf stats----------------------------------------------------------------------
print(pf.stats(column=0))
print(pf.stats(metrics=['total_return', 
                        'win_rate' ,
                        'profit_factor'
                        ], column=0)) #ok

# pf trades stats---------------------------------------------------------------                  
print(pf.orders.stats(column=0))
print(pf.orders.stats(metrics=['total_records', 
                        'total_buy_orders' ,
                        'total_sell_orders'
                        ], column=0)) #ok

# write both stats to file



# charts------------------------------------------------------------------------
lWx = 'width=1920, height=951'
pf2 = pf[pf.total_return().idxmax()]#  coin-specific
# 3 )ord,pnl,cum)
pf2.plot().update_layout(lWx).show() 
# boxes
pf2.plot_trades().update_layout(width=1720, height=851).show() 


# lists: entry/exits/trades/positions/orders (closedPNL)------------------------

df_tradesList   = pf.entry_trades.records_readable
df_positionList = pf.positions.records_readable
df_tradesList.to_csv('c:/temp/trades.csv')
df_positionList.to_csv('c:/temp/positions.csv')










print("end:::", datetime.datetime.utcnow())
# # # entry, tp, sl, fees
# ---