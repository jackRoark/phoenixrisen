''' the combination part of 
Vectorbt for beginners - Full Python Course
'''
import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime 

end_time   = datetime.datetime.now()
start_time = end_time - datetime.timedelta(days=2)

btc_price = vbt.YFData.download(
        ['BTC-USD', 'ETH-USD', 'ADA-USD'],
        missing_index ='drop', 
        start = start_time,
        end = end_time, 
        interval = "1m",
        ).get('Close')

# regular python function
def custom_indicator(close, rsi_window, ma_window, entry, exit):
    # print(close)
    rsi = vbt.RSI.run(close, rsi_window).rsi.to_numpy() #creates list of lists
    ma  = vbt.MA.run(close, ma_window).ma.to_numpy()
#region: foo
    # print(rsi)
    # print(ma)
    # -1 sell
    #  0 do nothing
    #  1 buy
    # if rsi > 70, return -1 (sell)
    # elseif
    # else WTF?!
#endregion
    trend = np.where(rsi > 70, -1,  0)
    trend = np.where( (rsi < 30) & (close > ma), 1, trend)#preserve any exits you might have
    return trend

# recipe how to build indicator function
ind = vbt.IndicatorFactory(
        class_name= "Combination",
        short_name= "comb",
        input_names= ['close'],
        param_names= ['rsi_window', 'ma_window', 'entry', 'exit'],
        output_names= ['value']
        ).from_apply_func(
            custom_indicator, 
            rsi_window = 14,
            ma_window=50, 
            entry=30,
            exit=70
            )
    # 56:25

results = ind.run(
            btc_price, 
            rsi_window = [2, 14, 21],
            ma_window= [22, 50, 100], 
            entry = [28, 32],
            exit = [68, 72],
            param_product = True
            )

# print(results.value)

entries = results.value ==  1
exits   = results.value == -1

pf = vbt.Portfolio.from_signals(btc_price, entries, exits)
print('pf.total_profit():::\n')
print(pf.total_profit().to_string())
print(pf.total_profit().max())
print(pf.total_profit().idxmax())
