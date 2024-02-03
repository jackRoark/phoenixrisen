# import sys
# sys.path.append('C:\\Users\\newye\\AppData\\Local\\Programs\\Python\\Python310\\lib\\site-packages')
# # don't know why but I had to do above-->the above folder is not where ccxt is (?)
import tradingview_ta
from tradingview_ta import TA_Handler, Interval
# ~~~~~~~~
# print(__file__)

# get tradingview recomm and insert as nested
def fn_insert_tvRecomm_into_jsonFromTV(jsonFromTV):

    tvRecommObject = TA_Handler(
                    symbol= jsonFromTV.get("ticker"), 
                    screener = 'crypto', 
                    exchange = 'PHEMEX',
                    interval = Interval.INTERVAL_5_MINUTES
                    )

    thisTime             = tvRecommObject.get_analysis().time
    thisSummary          = tvRecommObject.get_analysis().summary 
    thisOscillators      = tvRecommObject.get_analysis().oscillators
    thisMoving_averages  = tvRecommObject.get_analysis().moving_averages
    thisIndicators       = tvRecommObject.get_analysis().indicators

    thisTimeFixed = str(thisTime)

    # inserts nested
    jsonFromTV['tvRecomm'] = {
                             'time': thisTimeFixed, 
                             'summary': thisSummary, 
                             'oscillators': thisOscillators, 
                             'moving_averages': thisMoving_averages, 
                             'indicators': thisIndicators
                             }
    
    return jsonFromTV
print(tradingview_ta.__version__)