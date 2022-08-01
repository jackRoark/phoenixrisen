'''
from https://github.com/ccxt/ccxt/blob/master/examples/py/async-generator-basic.py
(after https://github.com/ccxt/ccxt/issues/2092)
'''
import asyncio
import os
import sys

root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(root + '/python')

import ccxt.async_support as ccxt  # noqa: E402

exchange = ccxt.binance()

thisRate = exchange.rateLimit
print('thisRate:::', thisRate)

async def poll():
    while True:
        yield await exchange.fetch_ticker('ETH/BTC')


async def main():
    async for ticker in poll():
        print(ticker.get('timestamp'), ticker.get('bid'), ticker.get('ask'))


asyncio.run(main())

'''

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap',
        'enableRateLimit': True, #default
        'verbose': True
    }
})

'''