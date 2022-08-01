"""
from:
https://github.com/ccxt/ccxt/blob/master/examples/py/async-fetch-ohlcv-multiple-symbols-continuously.py
"""


# -*- coding: utf-8 -*-

import os
import sys
from asyncio import run, gather

# -----------------------------------------------------------------------------

this_folder = os.path.dirname(os.path.abspath(__file__))
root_folder = os.path.dirname(os.path.dirname(this_folder))
sys.path.append(root_folder + '/python')
sys.path.append(this_folder)

# -----------------------------------------------------------------------------

import ccxt.async_support as ccxt  # noqa: E402

# -----------------------------------------------------------------------------


print('CCXT Version:', ccxt.__version__)


async def fetch_ohlcv(exchange, symbol, timeframe, limit):
    since = None
    while True:
        try:
            ohlcv = await exchange.fetch_ohlcv(symbol, timeframe, since, limit)
            if len(ohlcv):
                first_candle = ohlcv[0]
                datetime = exchange.iso8601(first_candle[0])
                print(datetime, exchange.id, symbol, first_candle[1:])
                print('thisRate:::', exchange.rateLimit)

        except Exception as e:
            print(type(e).__name__, str(e))


async def main():
    exchange = ccxt.binance({
            'enableRateLimit': True, #default
    })
    # exchange = ccxt.phemex({
    #     'apiKey': config.API_KEY__PHEMEX,
    #     'secret': config.SECRET_KEY__PHEMEX,
    #     'options': {
    #         'defaultType': 'swap',
    #         'enableRateLimit': True, #default
    #         'verbose': True
    #     }
    # })
    timeframe = '5m'
    limit = 4
    symbols = [ 'BTC/USDT', 'ETH/USDT' ]
    loops = [fetch_ohlcv(exchange, symbol, timeframe, limit) for symbol in symbols]
    await gather(*loops)
    await exchange.close()


run(main())


'''
"27.31, 23237.53, 573.61873]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance BTC/USDT [23290.5, 23305.0, 23227.31, 23237.53, 573.61873]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance BTC/USDT [23290.5, 23305.0, 23227.31, 23237.53, 573.61873]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance BTC/USDT [23290.5, 23305.0, 23227.31, 23237.53, 573.61873]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance BTC/USDT [23290.5, 23305.0, 23227.31, 23237.53, 573.61873]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance BTC/USDT [23290.5, 23305.0, 23227.31, 23237.53, 573.61873]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance BTC/USDT [23290.5, 23305.0, 23227.31, 23237.53, 573.61873]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.21, 5507.6503]
"2022-07-31T22:45:00.000Z binance BTC/USDT [23290.5, 23305.0, 23227.31, 23237.53, 573.61873]
"2022-07-31T22:45:00.000Z binance ETH/USDT [1674.11, 1674.12, 1666.34, 1667.
'''