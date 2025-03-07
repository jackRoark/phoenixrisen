from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import *

thisSubAcct = 'five'
exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

# symbol = 'OP/USDT:USDT'
coin          = 'ETH' #||||||||||||||||||||||||||||||||
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)

params_fetchMyTrades       = {'symbol': symbol_phemex, 'currency': 'USDT',                 'ordType':'', 'start': fn_epochIso('2025-02-25 09:00:00'), 'offset': 0, 'limit': 200, 'withCount':''}
params_fetchedClosedOrders = {'symbol': symbol_phemex, 'currency': 'USDT','ordStatus': '7','ordType':'', 'start': fn_epochIso('2025-02-25 00:00:00'), 'offset': 0, 'limit': 200, 'withCount':'true'}
trades                     = exchange.fetchMyTrades(    symbol_phemex, params=params_fetchMyTrades)
closed_orders              = exchange.fetchClosedOrders(symbol_phemex, params=params_fetchedClosedOrders)


def match_trades_to_orders(closed_orders, trades):
    matches = {}
    used_trades = set()
    
    for order in closed_orders:
        order_id = order['id']
        matches[order_id] = []
        order_info = order['info']
        order_qty = float(order_info['orderQtyRq'])
        order_exec_qty = float(order_info['execQtyRq'])
        order_symbol = order['symbol']
        order_side = order['side']
        order_price = order_info['execPriceRp']
        order_fee = float(order_info['execFeeRv'])
        order_type = order_info['ordType']
        
        potential_trades = []
        for trade in trades:
            trade_info = trade['info']
            if (trade['id'] not in used_trades and
                trade['symbol'] == order_symbol and
                trade['side'] == order_side and
                float(trade_info['orderQtyRq']) == order_qty and
                trade_info['ordType'] == order_type and
                trade_info['execPriceRp'] == order_price and
                float(trade_info['execFeeRv']) == order_fee):
                potential_trades.append(trade)
        
        if potential_trades and len(potential_trades) == 1 and potential_trades[0]['amount'] == order_exec_qty:
            matches[order_id] = potential_trades
            used_trades.add(potential_trades[0]['id'])
        else:
            total_amount = 0
            for trade in trades:
                if trade['id'] not in used_trades:
                    trade_info = trade['info']
                    if (trade['symbol'] == order_symbol and
                        trade['side'] == order_side and
                        float(trade_info['orderQtyRq']) == order_qty and
                        trade_info['ordType'] == order_type):
                        if total_amount + trade['amount'] <= order_exec_qty:
                            matches[order_id].append(trade)
                            total_amount += trade['amount']
                            used_trades.add(trade['id'])
                        if total_amount == order_exec_qty:
                            break
    
    return matches

# Calculate PNL per trade based on ordType profitability rule
def calculate_trade_pnl(trade):
    ord_type = trade['info']['ordType']
    profit_factor = 1 if ord_type in ['1', '2'] else -1  # Market/Limit positive, Stop negative
    trade_value = trade['amount'] * trade['price']
    fee = trade['fee']['cost'] if 'fee' in trade and 'cost' in trade['fee'] else float(trade['info']['execFeeRv'])
    return (trade_value * profit_factor) - fee

# Helper functions for string representations
def get_ord_type_string(ord_type):
    return {'1': 'Market', '2': 'Limit', '3': 'Stop'}.get(ord_type, 'Unknown')

def get_side_string(side_num):
    return {'1': 'Buy the', '2': 'Sell the'}.get(side_num, 'Unknown')

def get_pos_side_string(pos_side):
    return {'1': 'Long', '2': 'Short'}.get(pos_side, 'Unknown')

## # Initialize Phemex exchange with API credentials
## exchange = ccxt.phemex({
##     'apiKey': 'YOUR_API_KEY',  # Replace with your actual API key
##     'secret': 'YOUR_SECRET'    # Replace with your actual secret
## })
## symbol = 'OP/USDT:USDT'
## 
## # Fetch trades and closed orders
## trades = exchange.fetchMyTrades(symbol)
## closed_orders = exchange.fetchClosedOrders(symbol)

# Run the MultiKeySumMatch method
matches = match_trades_to_orders(closed_orders, trades)

# Print results with PNL
for order_id, matched_trades in matches.items():
    order = next(o for o in closed_orders if o['id'] == order_id)
    order_info = order['info']
    ord_type_str = get_ord_type_string(order_info['ordType'])
    side_str = get_side_string(order_info['side'])
    pos_side_str = get_pos_side_string(order_info['posSide'])
    
    print(f"Order {order_id}: {len(matched_trades)} trades")
    print(f"  Order Type: {ord_type_str}")
    print(f"  Side: {side_str}")
    print(f"  Position Side: {pos_side_str}")
    total_amount = sum(trade['amount'] for trade in matched_trades)
    print(f"  Total matched amount: {round(total_amount, 2)}")
    for trade in matched_trades:
        trade_info = trade['info']
        trade_ord_type_str = get_ord_type_string(trade_info['ordType'])
        trade_side_str = get_side_string(trade_info['side'])
        trade_pos_side_str = get_pos_side_string(trade_info['posSide'])
        # pnl = calculate_trade_pnl(trade)
        print(f"    Trade ID: {trade['id']}, Amount: {trade['amount']}, Price: {trade['price']}, ExecPriceRp: {trade['info']['execPriceRp']}")
        print(f"      Trade Order Type: {trade_ord_type_str}")
        print(f"      Trade Side: {trade_side_str}")
        print(f"      Trade Position Side: {trade_pos_side_str}")
        # print(f"      PNL Contribution: {pnl:.5f} USDT")
    print("---")