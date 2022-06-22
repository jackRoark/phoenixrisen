# functions that query ccxt
# first one from openOrdersPositions.py

import ccxt
import config

exchange = ccxt.phemex({
    'apiKey': config.API_KEY__PHEMEX,
    'secret': config.SECRET_KEY__PHEMEX,
    'options': {
        'defaultType': 'swap'
    }
})

def fn_positionAlreadyOpen(phemexSymbol):

    positions = exchange.fetch_positions()

    openPositions_list = []

    for position in positions:
        if position.get("contracts") > 0:
            openPositions_list.append(position['info'].get("symbol"))        

    if phemexSymbol in openPositions_list:
        return True
    else:
        return False
