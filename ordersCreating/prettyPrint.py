long_response={'info': {'bizError': '0', 'orderID': '1a6dc635-824d-47d3-a035-251cc30e017f', 'clOrdID': 'Le 1742147897', 'symbol': 'SXPUSDT', 'side': 'Buy', 'actionTimeNs': '1742147899029246137', 'transactTimeNs': '1742147899029246137', 'orderType': 'Market', 'priceRp': '0.2008', 'orderQtyRq': '142.5', 'displayQtyRq': '0', 'timeInForce': 'ImmediateOrCancel', 'closedPnlRv': '0', 'closedSizeRq': '0', 'cumQtyRq': '0', 'cumValueRv': '0', 'leavesQtyRq': '142.5', 'leavesValueRv': '28.614', 'stopDirection': 'UNSPECIFIED', 'stopPxRp': '0', 'trigger': 'UNSPECIFIED', 'pegOffsetValueRp': '0', 'pegOffsetProportionRr': '0', 'execStatus': 'PendingNew', 'pegPriceType': 'UNSPECIFIED', 'ordStatus': 'Created', 'execInst': 'None', 'takeProfitRp': '0', 'stopLossRp': '0.1909', 'slPxRp': '0', 'tpPxRp': '0'}, 'id': '1a6dc635-824d-47d3-a035-251cc30e017f', 'clientOrderId': 'Le 1742147897', 'datetime': '2025-03-16T17:58:19.029Z', 'timestamp': 1742147899029, 'lastTradeTimestamp': 1742147899029, 'symbol': 'SXP/USDT:USDT', 'type': 'market', 'timeInForce': 'IOC', 'postOnly': False, 'reduceOnly': None, 'side': 'buy', 'price': 0.2008, 'stopPrice': None, 'triggerPrice': None, 'takeProfitPrice': 0.0, 'stopLossPrice': 0.1909, 'amount': 142.5, 'filled': 0.0, 'remaining': 142.5, 'cost': 0.0, 'average': None, 'status': 'open', 'fee': None, 'trades': [], 'fees': [], 'lastUpdateTimestamp': None}


long_tp_response={'info': {'bizError': '0', 'orderID': '86a4f984-402f-450b-8daa-787373f45cd2', 'clOrdID': 'Lt 1742147897', 'symbol': 'SXPUSDT', 'side': 'Sell', 'actionTimeNs': '1742147899281244710', 'transactTimeNs': '1742147899281244710', 'orderType': 'Limit', 'priceRp': '0.196', 'orderQtyRq': '142.5', 'displayQtyRq': '0', 'timeInForce': 'GoodTillCancel', 'closedPnlRv': '0', 'closedSizeRq': '0', 'cumQtyRq': '0', 'cumValueRv': '0', 'leavesQtyRq': '142.5', 'leavesValueRv': '27.93', 'stopDirection': 'UNSPECIFIED', 'stopPxRp': '0', 'trigger': 'ByLastPrice', 'pegOffsetValueRp': '0', 'pegOffsetProportionRr': '0', 'execStatus': 'PendingNew', 'pegPriceType': 'UNSPECIFIED', 'ordStatus': 'Created', 'execInst': 'CloseOnTrigger', 'takeProfitRp': '0', 'stopLossRp': '0', 'slPxRp': 
'0', 'tpPxRp': '0'}, 'id': '86a4f984-402f-450b-8daa-787373f45cd2', 'clientOrderId': 'Lt 1742147897', 'datetime': '2025-03-16T17:58:19.281Z', 'timestamp': 1742147899281, 'lastTradeTimestamp': 1742147899281, 'symbol': 'SXP/USDT:USDT', 'type': 'limit', 'timeInForce': 'GTC', 'postOnly': False, 'reduceOnly': None, 'side': 'sell', 'price': 0.196, 'stopPrice': None, 'triggerPrice': None, 'takeProfitPrice': 0.0, 'stopLossPrice': 0.0, 'amount': 142.5, 'filled': 0.0, 'remaining': 142.5, 'cost': 0.0, 'average': None, 'status': 'open', 'fee': None, 'trades': [], 'fees': [], 'lastUpdateTimestamp': None}


import pprint
# pprint.pprint(long_response['info'])
# print(f"leavesQtyRq::{long_response['info']['leavesQtyRq']}")
# print(f"orderType::{long_response['info']['orderType']}")
# print(f"priceRp::{long_response['info']['priceRp']}")
# print(f"side::{long_response['info']['side']}")
# print(f"stopLossRp::{long_response['info']['stopLossRp']}")
# print(f"symbol::{long_response['info']['symbol']}")

print(f'''
leavesQtyRq::{long_response['info']['leavesQtyRq']}
orderType::::{long_response['info']['orderType']}
priceRp::::::{long_response['info']['priceRp']}
side:::::::::{long_response['info']['side']}
stopLossRp:::{long_response['info']['stopLossRp']}
symbol:::::::{long_response['info']['symbol']}
      ''')
# pprint.pprint(long_tp_response['info'])
print(f'''
orderType:::{long_tp_response['info']['orderType']}
orderQtyRq::{long_tp_response['info']['orderQtyRq']}
priceRp:::::{long_tp_response['info']['priceRp']}
side::::::::{long_tp_response['info']['side']}
symbol::::::{long_tp_response['info']['symbol']}

''')




'''
'ordType': '1',
'posSide': '2',
'side': '2',

'''