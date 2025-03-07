def calculate_pnl(trades: list) -> float:
    """
    Calculate the PNL for a fully closed position using the weighted average method.
    """
    # Separate opening and closing trades
    opening_trades = [trade for trade in trades if trade['side'] == '2']  # Sell for short
    closing_trades = [trade for trade in trades if trade['side'] == '1']  # Buy for short

    # Calculate weighted average open price
    open_total = sum(Decimal(trade['execQtyRq']) * Decimal(trade['execPriceRp']) for trade in opening_trades)
    open_size = sum(Decimal(trade['execQtyRq']) for trade in opening_trades)
    open_price = open_total / open_size

    # Calculate weighted average close price
    close_total = sum(Decimal(trade['execQtyRq']) * Decimal(trade['execPriceRp']) for trade in closing_trades)
    close_size = sum(Decimal(trade['execQtyRq']) for trade in closing_trades)
    close_price = close_total / close_size

    # Calculate PNL without fees
    pnl = (open_price - close_price) * close_size

    # Subtract fees
    total_fees = sum(Decimal(trade['execFeeRv']) for trade in trades)
    realised_pnl = pnl - total_fees

    return float(realised_pnl)

# Example usage in your script
if posTotal == 0:
    realised_pnl = calculate_pnl(trades_thiscoin)
    print(f"Realised PNL: {realised_pnl} USDT")