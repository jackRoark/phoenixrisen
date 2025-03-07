        elif pos['position_type'] == 'Short':
            if order['side'] == 'buy' and order['info'].get('ordType') in ['2', '3']:
                pos['position_closes'].append(order)
                pos['current_open_qty'] += qty
                if pos['current_open_qty'] >= 0:
                    action = f"Closed short position for {symbol}"
                    status = "Closed"
                    total_open_qty = sum(float(o['filled']) for o in pos['position_opens'])
                    total_close_qty = sum(float(c['filled']) for c in pos['position_closes'])
                    if total_open_qty == total_close_qty and total_open_qty > 0:
                        open_trades = find_trades_for_orders(symbol, pos['position_opens'], 'sell', used_trades)
                        close_trades = find_trades_for_orders(symbol, pos['position_closes'], 'buy', used_trades)
                        print(f"{symbol} closing: {len(open_trades)} open trades, {len(close_trades)} close trades")
                        if open_trades and close_trades:
                            open_avg = sum(t['price'] * t['amount'] for t in open_trades) / total_open_qty
                            close_avg = sum(t['price'] * t['amount'] for t in close_trades) / total_close_qty
                            total_fee = sum(float(t['fee']['cost']) for t in open_trades + close_trades)
                            gross_pnl = (open_avg - close_avg) * total_open_qty
                            pnl = gross_pnl - total_fee
                            results.append({...})
                    pos['position_opens'] = []
                    pos['position_closes'] = []
                    pos['current_open_qty'] = 0
                    pos['position_type'] = None
                else:
                    action = f"Partially closed short position for {symbol}"