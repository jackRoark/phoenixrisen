# -*- coding: utf-8 -*-

import os
import sys
from pprint import pprint

root = os.path.dirname(os.path.dirname(os.path.dirname(os.path.abspath(__file__))))
sys.path.append(root + '/python')

import ccxt  # noqa: E402


print('CCXT Version:', ccxt.__version__)

exchange = ccxt.phemex({
    'apiKey': 'YOUR_API_KEY',  # testnet keys if using the testnet sandbox
    'secret': 'YOUR_SECRET',  # testnet keys if using the testnet sandbox
    'options': {
        'defaultType': 'swap',
    },
})

# exchange.set_sandbox_mode(True)  # uncomment to use the testnet sandbox

markets = exchange.load_markets()

amount = 20
symbol = 'BTC/USD:USD'

# Opening and Canceling a pending contract (limit) order
order = exchange.create_order(symbol, 'limit', 'buy', amount, '20000')
response = exchange.cancel_order(order['id'], symbol)
pprint(response)

# Opening and Canceling a pending contract (stop-market) order
stopMarketOrder = exchange.create_order(symbol, 'Stop', 'buy', amount, None, {'stopPx': 70000}) # default triggerType is ByMarkPrice
stopMarketResponse = exchange.cancel_order(stopMarketOrder['id'], symbol)
pprint(stopMarketResponse)

# Opening and Canceling a pending contract (stop-limit) order
stopLimitOrder = exchange.create_order(symbol, 'StopLimit', 'buy', amount, 20000, {'stopPx': 70000, "triggerType": "ByLastPrice"})
stopLimitResponse = exchange.cancel_order(stopLimitOrder['id'], symbol)
pprint(stopLimitResponse)

# Opening and exiting a filled contract position by issuing the exact same order but in the opposite direction
order = exchange.create_order(symbol, 'market', 'buy', amount)
# closing the previous position by issuing the exact same order but in the opposite direction
# with reduceOnly option to prevent an unwanted exposure increase
orderClose = exchange.create_order(symbol, 'market', 'sell', amount, None, {'reduceOnly': True})

# Opening a contract position (market order) with TakeProfit and StopLoss prices defined
order = exchange.create_order(symbol, 'market', 'buy', amount, None, {'stopLossPrice': 5000, 'takeProfitPrice': 100000})





# Opening a contract trailing (stop-limit) order ``````````````````````````````````````````````````````````````````````
ethSymbol = 'ETH/USD:USD'
ethPrice = 1000
stopPrice = 5000
trailingOrder = exchange.create_order(symbol = ethSymbol, type = 'StopLimit', side = 'buy', amount = 1, price = ethPrice, params = {
    'stopPrice': stopPrice,
    'ordType': 'StopLimit',
    'pegPriceType': 'TrailingStopPeg',
    'pegOffsetValueEp': 10000, # needs to be scaled
    'triggerType': 'ByMarkPrice'
    }
)
pprint(trailingOrder)

# h-ttps://github.com/ccxt/ccxt/issues/7624 `````````````````````````````````````````````````````````````````````````````
exchange.load_markets()
symbol = 'BTC/USD'
market = exchange.market(symbol)
type = 'stop'
side = 'buy'
stop_price = YOUR_STOP_PRICE_HERE  # ←-----------
stop_params = {
    'stopPxEp': exchange.to_ep(stop_price, market),
    'pegOffsetValueEp': exchange.to_ep(0.1, market),
    'pegPriceType': 'TrailingStopPeg'
}
exchange.verbose = True
order = exchange.create_order(symbol, type, side, contracts, None, stop_params) # open initial position with the 1.1 % stop loss

# h-ttps://github.com/ccxt/ccxt/issues/8021 ````````````````````````````````````````````````````````````````````````````
ethSymbol = 'ETH/USD:USD'
ethPrice = 1000
stopPrice = 5000
trailingOrder = exchange.create_order(symbol = ethSymbol, type = 'StopLimit', side = 'buy', amount = 1, price = ethPrice, params = {
    'stopPrice': stopPrice,
    'ordType': 'StopLimit',
    'pegPriceType': 'TrailingStopPeg',
    'pegOffsetValueEp': 10000, # needs to be scaled
    'triggerType': 'ByMarkPrice'
    }
)

# phemex More order type examples ``````````````````````````````````````````````````````````````````````````````````````
# Trailing stop order(Assume current position is long, current last-price is 32k)-------
{
"symbol": "BTCUSD",
"side": "Sell", // assume current position is long
"ordType": "Stop",
"orderQty": 0,
"priceEp": 0,
"triggerType": "ByLastPrice",

"stopPxEp": 315000, // "if position is long, this value should be less than last-price; if position is short, this value is larger than last-price",

"timeInForce": "ImmediateOrCancel",
"closeOnTrigger": true, 

"pegPriceType": "TrailingStopPeg",

"pegOffsetValueEp": -10000000, // retraces by $1000.0 from the optimal price, sign is opposite to position side, i.e. Long Position => negative sign; Shot Position => positive sign
"clOrdID": "cl-order-id"
}
# Trailing stop order with activiation price--------------------------------------------
{
"symbol": "BTCUSD",
"side": "Sell",
"ordType": "Stop",
"orderQty": 0,
"priceEp": 0,
"triggerType": "ByLastPrice",

"stopPxEp": 340000000, // activation price of this trailing order, this value should be larger than last-price

"timeInForce": "ImmediateOrCancel",
"reduceOnly": //no, fuckit
"closeOnTrigger": true,

"pegPriceType": "TrailingTakeProfitPeg",

"pegOffsetValueEp": -10000000,//retraces by $1000.0 from the optimal price, sign is opposite to position side, i.e. Long Position => negative sign; Shot Position => positive sign  
"clOrdID": "cl-order-id"
}