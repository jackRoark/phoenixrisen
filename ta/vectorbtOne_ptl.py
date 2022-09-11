import vectorbt as vbt

btc_price = vbt.YFData.download('BTC-USD')


# everything: ohlcv, etc--------------------------------------------------------
# print(btc_price.get())
# close only--------------------------------------------------------------------
closing_prices = btc_price.get('Close')
# print(closing_prices)

# do indicator------------------------------------------------------------------
thisRsiIndicator = vbt.RSI.run(closing_prices)

# rsi only----------------------------
thisRsiIndicator = vbt.RSI.run(closing_prices)
print(thisRsiIndicator.rsi)

# true/false only---------------------
exits   = thisRsiIndicator.rsi_below(30)
entries = thisRsiIndicator.rsi_above(70)
# print(entries)
# print(exits.to_string())

portfolio = vbt.Portfolio.from_signals(closing_prices, entries, exits, init_cash=10000) 
# portfolio.plot().show()
print(portfolio.get_filled_close())
wr = portfolio.trades.win_rate()
print(wr)
