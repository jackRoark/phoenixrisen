
# from some other scratch

import vectorbt as vbt
import pandas as pd
import numpy as np
import datetime 
import talib 

# talib ========================================================================
talib_indicators = vbt.IndicatorFactory.get_talib_indicators() 
# for talib_indicator in talib_indicators:
#     if talib_indicator.find('AROON') > -1: #case sensitive (see casefold below)
#         print(talib_indicator)
#     else:
#         # print("nothing")
#         pass

talib__AROON_indic = vbt.IndicatorFactory.from_talib('AROON')
# help(talib__AROON_indic.run)
# above returns this:
'''
AROONOSC
AROON
Help on method run:

run(high, low, timeperiod=Default(14), short_name='aroon', hide_params=None, hide_default=True, **kwargs) method of vectorbt.indicators.factory.MetaIndicatorBase instance
    Run `AROON` indicator.

    * Inputs: `high`, `low`
    * Parameters: `timeperiod`
    * Outputs: `aroondown`, `aroonup`

    Pass a list of parameter names as `hide_params` to hide their column levels.
    Set `hide_default` to False to show the column levels of the parameters with a default value.

    Other keyword arguments are passed to `vectorbt.indicators.factory.run_pipeline`.
 '''

# pandas =======================================================================
pandas__AROON_indic = vbt.IndicatorFactory.from_pandas_ta('AROON')
# help(pandas__AROON_indic.run)
'''
AROONOSC
AROON
Help on method run:

run(high, low, length=Default(None), scalar=Default(None), talib=Default(None), offset=Default(None), short_name='aroon', hide_params=None, hide_default=True, **kwargs) method of vectorbt.indicators.factory.MetaIndicatorBase instance
    Run `AROON` indicator.

    * Inputs: `high`, `low`
    * Parameters: `length`, `scalar`, `talib`, `offset`
    * Outputs: `aroond`, `aroonu`, `aroonosc`

    Pass a list of parameter names as `hide_params` to hide their column levels.
    Set `hide_default` to False to show the column levels of the parameters with a default value.

    Other keyword arguments are passed to `vectorbt.indicators.factory.run_pipeline`.
'''
# ta ===========================================================================
ta__AROON_indic = vbt.IndicatorFactory.get_ta_indicators() 
# desiredIndicator = 'aroon'
# for ta_indicator in ta_indicators:
#     if desiredIndicator.casefold() in ta_indicator.casefold():
#         print(ta_indicator)
#     else:
#         # print("nothing")
#         pass
ta__AROON_indic = vbt.IndicatorFactory.from_ta('AroonIndicator')
help(ta__AROON_indic.run)
'''
Help on method run:

run(close, window=Default(25), fillna=Default(False), short_name='aroonindicator', hide_params=None, hide_default=True, **kwargs) method of vectorbt.indicators.factory.MetaIndicatorBase instance   
    Run `AroonIndicator` indicator.

    * Inputs: `close`
    * Parameters: `window`, `fillna`
    * Outputs: `aroon_down`, `aroon_indicator`, `aroon_up`

    Pass a list of parameter names as `hide_params` to hide their column levels.
    Set `hide_default` to False to show the column levels of the parameters with a default value.

    Other keyword arguments are passed to `vectorbt.indicators.factory.run_pipeline`.
'''
# wait, what? no high/low? just close? fuckit