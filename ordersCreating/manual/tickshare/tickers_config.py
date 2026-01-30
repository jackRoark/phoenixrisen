# tickers_config.py
# 1. Update tickers_config.py - Define new constants
from scratch_readyTickersForWebsocket import processed_tickers

TICKERS = processed_tickers
TICKER_INDEX = {ticker: idx for idx, ticker in enumerate(TICKERS)}
PRICE_HISTORY_LENGTH = 5  # Number of historical prices to keep
# print(TICKERS)
# print(TICKER_INDEX)