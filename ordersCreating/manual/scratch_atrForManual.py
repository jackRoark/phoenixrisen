
# import vectorbt as vbt
import pandas as pd
import talib

# ATR_indic = vbt.IndicatorFactory.from_talib('ATR')
# atr_indicResults = ATR_indic.run(
#                 high=df_ohlcv_high10m,
#                 low=df_ohlcv_low10m,
#                 close=df_ohlcv_close10m,
#                 timeperiod=14)
# atr = atr_indicResults.real
real = talib.ATR(high, low, close, timeperiod=14)

i just went ahead and continued at the bottom of ta\ohlcv\klineLoop__forATR.py