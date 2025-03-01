def match_trades_to_orders(closed_orders, trades):
    matches = {}
    used_trades = set()  # Track used trades to avoid double-matching
    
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
        
        # Find potential matching trades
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
        
        # For single-fill orders, exact match should suffice
        if potential_trades and len(potential_trades) == 1 and potential_trades[0]['amount'] == order_exec_qty:
            matches[order_id] = potential_trades
            used_trades.add(potential_trades[0]['id'])
        else:
            # For multi-fill or ambiguous cases, collect trades up to execQtyRq
            total_amount = 0
            total_fee = 0
            for trade in trades:  # Re-scan all trades if exact match fails
                if trade['id'] not in used_trades:
                    trade_info = trade['info']
                    if (trade['symbol'] == order_symbol and
                        trade['side'] == order_side and
                        float(trade_info['orderQtyRq']) == order_qty and
                        trade_info['ordType'] == order_type):
                        if total_amount + trade['amount'] <= order_exec_qty:
                            matches[order_id].append(trade)
                            total_amount += trade['amount']
                            total_fee += float(trade_info['execFeeRv'])
                            used_trades.add(trade['id'])
                        if total_amount == order_exec_qty:
                            break
    
    return matches

# Helper functions for string representations
def get_ord_type_string(ord_type):
    return {'1': 'Market', '2': 'Limit', '3': 'Stop'}.get(ord_type, 'Unknown')

def get_side_string(side_num):
    return {'1': 'Buy the', '2': 'Sell the'}.get(side_num, 'Unknown')

def get_pos_side_string(pos_side):
    return {'1': 'Long', '2': 'Short'}.get(pos_side, 'Unknown')

# Hardcoded closed_orders from fetchClosedOrders sample data
closed_orders = [
    {
        'id': '174026f6-7b69-40bb-851e-42594dd44c66',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'info': {
            'orderQtyRq': '87.4',
            'ordType': '1',
            'execQtyRq': '87.4',
            'execPriceRp': '1.1308',
            'execFeeRv': '0.05929915',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': '2973859c-b32a-44ab-939c-a0f54bc5266e',
        'symbol': 'OP/USDT:USDT',
        'side': 'buy',
        'info': {
            'orderQtyRq': '87.4',
            'ordType': '3',
            'execQtyRq': '87.4',
            'execPriceRp': '1.1374',
            'execFeeRv': '0.05964526',
            'posSide': '2',
            'side': '1'
        }
    },
    {
        'id': '519f7f71-0c8e-4ecd-8a18-beaf574909be',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'info': {
            'orderQtyRq': '84.1',
            'ordType': '1',
            'execQtyRq': '84.1',
            'execPriceRp': '1.1373',
            'execFeeRv': '0.05738816',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': 'd03d83ba-331d-4954-98b7-653eb3cef3de',
        'symbol': 'OP/USDT:USDT',
        'side': 'buy',
        'info': {
            'orderQtyRq': '84.1',
            'ordType': '2',
            'execQtyRq': '84.1',
            'execPriceRp': '1.1356',
            'execFeeRv': '0.0095504',
            'posSide': '2',
            'side': '1'
        }
    },
    {
        'id': '1df3bb13-a63e-4d6d-ac33-5dbfc83bae30',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'info': {
            'orderQtyRq': '92.4',
            'ordType': '1',
            'execQtyRq': '92.4',
            'execPriceRp': '1.1294',
            'execFeeRv': '0.06261394',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': '06ee5a7c-6aa7-4dd3-b955-4150625b5137',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'info': {
            'orderQtyRq': '92.4',
            'ordType': '1',
            'execQtyRq': '92.4',
            'execPriceRp': '1.1293',
            'execFeeRv': '0.01002818',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': 'b8bf8138-ff2c-4782-b1fa-9987570eff20',
        'symbol': 'OP/USDT:USDT',
        'side': 'buy',
        'info': {
            'orderQtyRq': '184.8',
            'ordType': '3',
            'execQtyRq': '184.8',
            'execPriceRp': '1.1474',
            'execFeeRv': '0.01018891',
            'posSide': '2',
            'side': '1'
        }
    }
]

# Hardcoded trades from fetchMyTrades sample data
trades = [
    {
        'id': '7a5ed83',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'amount': 87.4,
        'price': 1.1308,
        'info': {
            'orderQtyRq': '87.4',
            'execQtyRq': '87.4',
            'execPriceRp': '1.1308',
            'ordType': '1',
            'execFeeRv': '0.05929915',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': 'd8bf020',
        'symbol': 'OP/USDT:USDT',
        'side': 'buy',
        'amount': 87.4,
        'price': 1.1374,
        'info': {
            'orderQtyRq': '87.4',
            'execQtyRq': '87.4',
            'execPriceRp': '1.1374',
            'ordType': '3',
            'execFeeRv': '0.05964526',
            'posSide': '2',
            'side': '1'
        }
    },
    {
        'id': 'f2424db',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'amount': 84.1,
        'price': 1.1373,
        'info': {
            'orderQtyRq': '84.1',
            'execQtyRq': '84.1',
            'execPriceRp': '1.1373',
            'ordType': '1',
            'execFeeRv': '0.05738816',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': '203fbeb',
        'symbol': 'OP/USDT:USDT',
        'side': 'buy',
        'amount': 84.1,
        'price': 1.1356,
        'info': {
            'orderQtyRq': '84.1',
            'execQtyRq': '84.1',
            'execPriceRp': '1.1356',
            'ordType': '2',
            'execFeeRv': '0.0095504',
            'posSide': '2',
            'side': '1'
        }
    },
    {
        'id': '70f2183',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'amount': 92.4,
        'price': 1.1294,
        'info': {
            'orderQtyRq': '92.4',
            'execQtyRq': '92.4',
            'execPriceRp': '1.1294',
            'ordType': '1',
            'execFeeRv': '0.06261394',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': '1422a91',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'amount': 14.8,
        'price': 1.1293,
        'info': {
            'orderQtyRq': '92.4',
            'execQtyRq': '14.8',
            'execPriceRp': '1.1293',
            'ordType': '1',
            'execFeeRv': '0.01002818',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': '168b682',
        'symbol': 'OP/USDT:USDT',
        'side': 'sell',
        'amount': 77.6,
        'price': 1.1294,
        'info': {
            'orderQtyRq': '92.4',
            'execQtyRq': '77.6',
            'execPriceRp': '1.1294',
            'ordType': '1',
            'execFeeRv': '0.05258486',
            'posSide': '2',
            'side': '2'
        }
    },
    {
        'id': '393d308',
        'symbol': 'OP/USDT:USDT',
        'side': 'buy',
        'amount': 14.8,
        'price': 1.1474,
        'info': {
            'orderQtyRq': '184.8',
            'execQtyRq': '14.8',
            'execPriceRp': '1.1474',
            'ordType': '3',
            'execFeeRv': '0.01018891',
            'posSide': '2',
            'side': '1'
        }
    },
    {
        'id': '3c16a81',
        'symbol': 'OP/USDT:USDT',
        'side': 'buy',
        'amount': 170.0,
        'price': 1.1473,
        'info': {
            'orderQtyRq': '184.8',
            'execQtyRq': '170',
            'execPriceRp': '1.1473',
            'ordType': '3',
            'execFeeRv': '0.1170246',
            'posSide': '2',
            'side': '1'
        }
    }
]

# Run the matching function
matches = match_trades_to_orders(closed_orders, trades)

# Print results with additional details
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
    print(f"  Total matched amount: {total_amount}")
    for trade in matched_trades:
        trade_info = trade['info']
        trade_ord_type_str = get_ord_type_string(trade_info['ordType'])
        trade_side_str = get_side_string(trade_info['side'])
        trade_pos_side_str = get_pos_side_string(trade_info['posSide'])
        print(f"    Trade ID: {trade['id']}, Amount: {trade['amount']}, Price: {trade['price']}, ExecPriceRp: {trade['info']['execPriceRp']}")
        print(f"      Trade Order Type: {trade_ord_type_str}")
        print(f"      Trade Side: {trade_side_str}")
        print(f"      Trade Position Side: {trade_pos_side_str}")
    print("---")