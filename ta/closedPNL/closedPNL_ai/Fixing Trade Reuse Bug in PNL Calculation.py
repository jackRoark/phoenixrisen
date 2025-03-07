# 1. Update used_trades after partial closes (Long position):-----------------------------------------------------------
# After processing """""partial closes""""" for Long position
...
close_trades_so_far = find_trades_for_orders(symbol, pos['position_closes'], 'sell', temp_used, closed_qty_so_far)
if open_trades_so_far and close_trades_so_far:
    ...
# Add this line to update used_trades with the temp_used trades
used_trades.update(temp_used)
...

# Modified code block (Long position partial close):
closed_qty_so_far = sum(float(c['filled']) for c in pos['position_closes'])
temp_used = set(used_trades)
open_trades_so_far = find_trades_for_orders(symbol, pos['position_opens'], 'buy', temp_used, closed_qty_so_far)
close_trades_so_far = find_trades_for_orders(symbol, pos['position_closes'], 'sell', temp_used, closed_qty_so_far)
if open_trades_so_far and close_trades_so_far:
    open_avg = sum(t['price'] * t['amount'] for t in open_trades_so_far) / sum(t['amount'] for t in open_trades_so_far)
    close_avg = sum(t['price'] * t['amount'] for t in close_trades_so_far) / sum(t['amount'] for t in close_trades_so_far)
    total_fee_so_far = sum(float(t['fee']['cost']) for t in open_trades_so_far + close_trades_so_far)
    delta = close_avg - open_avg  # Long: sell - buy
    gross_pnl = delta * closed_qty_so_far
    pos['realized_pnl'] = gross_pnl - total_fee_so_far
    print(f"  PNL Total so far: {pos['realized_pnl']:.4f} USDT")
    print(f"  Delta (sell - buy): {delta:.4f}")
used_trades.update(temp_used)  # <-- Add this line


# 2. Update used_trades after full closes (Long position):--------------------------------------------------------------
# After processing """"""""full close"""""""" for Long position
...
close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'sell', temp_used)
...
# Add this line to update used_trades with the temp_used trades
used_trades.update(temp_used)

# Modified code block (Long position full close):
temp_used = set()  # Reset for full match
open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'buy', temp_used)
close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'sell', temp_used)
print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
if open_trades and close_trades:
    open_avg = sum(t['price'] * t['amount'] for t in open_trades) / sum(t['amount'] for t in open_trades)
    close_avg = sum(t['price'] * t['amount'] for t in close_trades) / sum(t['amount'] for t in close_trades)
    total_fee = sum(float(t['fee']['cost']) for t in open_trades + close_trades)
    delta = close_avg - open_avg
    gross_pnl = delta * total_open_qty
    pnl = gross_pnl - total_fee
    pos['realized_pnl'] = pnl
    print(f"  Final PNL Total: {pos['realized_pnl']:.4f} USDT")
    print(f"  Final Delta (sell - buy): {delta:.4f}")
    results.append({
        'symbol': symbol,
        'order_size': total_open_qty,
        'pnl': pnl,
        'position_type': 'Long',
        'open_time': min(o['timestamp'] for o in pos['position_opens']),
        'close_time': max(c['timestamp'] for c in pos['position_closes'])
    })
used_trades.update(temp_used)  # <-- Add this line


# 3. Repeat the same updates for the Short position handling:-----------------------------------------------------------

# Partial close (Short position):
closed_qty_so_far = sum(float(c['filled']) for c in pos['position_closes'])
temp_used = set(used_trades)
open_trades_so_far = find_trades_for_orders(symbol, pos['position_opens'], 'sell', temp_used, closed_qty_so_far)
close_trades_so_far = find_trades_for_orders(symbol, pos['position_closes'], 'buy', temp_used, closed_qty_so_far)
if open_trades_so_far and close_trades_so_far:
    open_avg = sum(t['price'] * t['amount'] for t in open_trades_so_far) / sum(t['amount'] for t in open_trades_so_far)
    close_avg = sum(t['price'] * t['amount'] for t in close_trades_so_far) / sum(t['amount'] for t in close_trades_so_far)
    total_fee_so_far = sum(float(t['fee']['cost']) for t in open_trades_so_far + close_trades_so_far)
    delta = open_avg - close_avg  # Short: sell - buy
    gross_pnl = delta * closed_qty_so_far
    pos['realized_pnl'] = gross_pnl - total_fee_so_far
    print(f"  PNL Total so far: {pos['realized_pnl']:.4f} USDT")
    print(f"  Delta (sell - buy): {delta:.4f}")
used_trades.update(temp_used)  # <-- Add this line

# Full close (Short position):
temp_used = set()
open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'sell', temp_used)
close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'buy', temp_used)
print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
if open_trades and close_trades:
    open_avg = sum(t['price'] * t['amount'] for t in open_trades) / sum(t['amount'] for t in open_trades)
    close_avg = sum(t['price'] * t['amount'] for t in close_trades) / sum(t['amount'] for t in close_trades)
    total_fee = sum(float(t['fee']['cost']) for t in open_trades + close_trades)
    delta = open_avg - close_avg
    gross_pnl = delta * total_open_qty
    pnl = gross_pnl - total_fee
    pos['realized_pnl'] = pnl
    print(f"  Final PNL Total: {pos['realized_pnl']:.4f} USDT")
    print(f"  Final Delta (sell - buy): {delta:.4f}")
    results.append({
        'symbol': symbol,
        'order_size': total_open_qty,
        'pnl': pnl,
        'position_type': 'Short',
        'open_time': min(o['timestamp'] for o in pos['position_opens']),
        'close_time': max(c['timestamp'] for c in pos['position_closes'])
    })
used_trades.update(temp_used)  # <-- Add this line