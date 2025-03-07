def find_trades_for_orders(symbol, order_list, side, used_trades, limit_qty=None):
    """
    Match executed trades to orders for a given symbol and side.
    Matches based on symbol, side, and quantity instead of relying on order IDs or timestamps.
    """
    matched_trades = []
    total_order_qty = sum(float(order['filled']) for order in order_list) if limit_qty is None else limit_qty
    accumulated_qty = 0
    
    # Sort orders to process them in a structured manner
    sorted_orders = sorted(order_list, key=lambda x: x['amount'], reverse=True)
    
    for order in sorted_orders:
        order_qty = float(order['filled'])
        order_side = 'buy' if order['side'] == '1' else 'sell'
        
        for trade in all_trades:
            if (
                trade['symbol'] == symbol 
                and trade['side'] == side 
                and trade['id'] not in used_trades 
                and accumulated_qty < total_order_qty  # Stop when matched quantity is sufficient
            ):
                matched_trades.append(trade)
                accumulated_qty += trade['amount']
                used_trades.add(trade['id'])
                print(f"Matched trade {trade['id']} for {symbol}, qty: {trade['amount']}, price: {trade['price']}")
                
                if accumulated_qty >= total_order_qty:
                    break
    
    if accumulated_qty < total_order_qty:
        print(f"Warning: Only {accumulated_qty} matched for {symbol} {side}, needed {total_order_qty}")
    
    return matched_trades
