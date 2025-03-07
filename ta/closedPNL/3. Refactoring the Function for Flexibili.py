# Refactoring the Function for Flexibility
# If you want the function to handle multiple coins or multiple positions, you can refactor it to accept an additional parameter (e.g., coin or position_id) and filter the trades accordingly. 
def calculate_pnl(trades: list, coin: str = None, position_id: str = None) -> float:
    """
    Calculate the PNL for a fully closed position using the weighted average method.

    Args:
        trades (list): A list of trades (JSON objects).
        coin (str, optional): Filter trades by coin (e.g., 'JUPUSDT').
        position_id (str, optional): Filter trades by position ID.

    Returns:
        float: The realised PNL for the position.
    """
    # Filter trades by coin or position_id if provided
    if coin:
        trades = [trade for trade in trades if trade['symbol'] == coin]
    if position_id:
        trades = [trade for trade in trades if trade['position_id'] == position_id]

    # Rest of the function remains the same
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