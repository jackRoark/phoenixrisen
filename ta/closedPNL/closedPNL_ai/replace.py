if side == 'buy':
            if pos['current_open_qty'] == 0:
                pos['position_type'] = 'Long'
                action = f"Created new long position for {symbol}"
                position_count += 1
                used_trades.clear()  # Clear used trades for new long position
            pos['current_open_qty'] += qty
            pos['position_opens'].append(order)
        elif side == 'sell':
            if pos['current_open_qty'] == 0:
                pos['position_type'] = 'Short'
                action = f"Created new short position for {symbol}"
                position_count += 1
                used_trades.clear()  # Clear used trades for new short position
            pos['current_open_qty'] -= qty
            pos['position_closes'].append(order)