''' the rsi part of 
Vectorbt for beginners - Full Python Course
onenote:
        60-Vectorbt for beginners - Full Python Course
        *^v*^v*^v*~~~~vectorbt~~~~



'''

import vectorbt as vbt
import datetime 

end_date   = datetime.datetime.now()
start_date = end_date - datetime.timedelta(days=3)
start_date = '2022-07-16 00:00:00+00:00'
end_date   = '2022-08-08 00:05:00+00:00'


btc_price = vbt.YFData.download(
        ['BTC-USD',
        'ADA-USD',
        'LINK-USD',
        'AVAX-USD'
        ],
        # missing_index ='drop', 
        start = start_date,
        end = end_date, 
        interval = "5m",
        # period = "1mo"
        ).get('Close')

# print(btc_price.head(25))

thisRsiIndicator = vbt.RSI.run(btc_price, [2, 3, 5, 8, 13, 21, 34])
# thisRsiIndicator = vbt.RSI.run(btc_price, [9, 11, 13, 17, 21])
# thisRsiIndicator = vbt.RSI.run(btc_price, [14, 16 ,18 , 20])
# thisRsiIndicator = vbt.RSI.run(btc_price, 13)
# print(thisRsiIndicator.rsi.head(25))

# entries = thisRsiIndicator.rsi_crossed_below(30)
# exits   = thisRsiIndicator.rsi_crossed_above(70)
# opposite!
exits     = thisRsiIndicator.rsi_crossed_below(20)
entries   = thisRsiIndicator.rsi_crossed_above(80)

portfolio = vbt.Portfolio.from_signals(btc_price, entries, exits, init_cash=20000) 

# print(portfolio.stats())
print(portfolio.total_profit(), portfolio.trades.win_rate())
print(portfolio.trades())
portfolio.plot().show()

wr = portfolio.trades.win_rate()
# from this part: h-ttps://youtu.be/JOdEZMcvyac?t=5217
wr_onlyLINK =wr[ wr.index.isin(["LINK-USD"], level="symbol")]
print(wr)
print(wr_onlyLINK)



*****************

see thad again looping numpy