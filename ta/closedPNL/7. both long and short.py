# Here’s the updated function to handle both long and short positions:
from decimal import Decimal
from datetime import datetime

def calculate_pnl_and_roi(trades: list) -> dict:
    """
    Calculate PNL, ROI, and additional details for a fully closed position (long or short).

    Args:
        trades (list): A list of trades (JSON objects) for the position.

    Returns:
        dict: A dictionary containing:
            - realised_pnl (float): The realised PNL.
            - roi (float): The Return on Investment (ROI) in percentage.
            - timeOpen (str): The createdAt value of the earliest trade.
            - timeClose (str): The createdAt value of the latest trade.
            - priceOpen (float): The weighted average open price.
            - priceClose (float): The weighted average close price.
            - position_type (str): 'long' or 'short'.
    """
    # Determine if the position is long or short
    # Check the first trade's posSide (1 = Long, 2 = Short)
    position_type = 'long' if trades[0]['posSide'] == '1' else 'short'

    # Separate opening and closing trades
    if position_type == 'short':
        opening_trades = [trade for trade in trades if trade['side'] == '2']  # Sell for short
        closing_trades = [trade for trade in trades if trade['side'] == '1']  # Buy for short
    else:  # Long position
        opening_trades = [trade for trade in trades if trade['side'] == '1']  # Buy for long
        closing_trades = [trade for trade in trades if trade['side'] == '2']  # Sell for long

    # Calculate weighted average open price
    open_total = sum(Decimal(trade['execQtyRq']) * Decimal(trade['execPriceRp']) for trade in opening_trades)
    open_size = sum(Decimal(trade['execQtyRq']) for trade in opening_trades)
    priceOpen = float(open_total / open_size)

    # Calculate weighted average close price
    close_total = sum(Decimal(trade['execQtyRq']) * Decimal(trade['execPriceRp']) for trade in closing_trades)
    close_size = sum(Decimal(trade['execQtyRq']) for trade in closing_trades)
    priceClose = float(close_total / close_size)

    # Calculate PNL without fees
    if position_type == 'short':
        pnl = (priceOpen - priceClose) * close_size  # Short position formula
    else:
        pnl = (priceClose - priceOpen) * close_size  # Long position formula

    # Subtract fees
    total_fees = sum(Decimal(trade['execFeeRv']) for trade in trades)
    realised_pnl = float(pnl - total_fees)

    # Calculate ROI
    total_investment = sum(Decimal(trade['execValueRv']) for trade in trades)
    roi = (realised_pnl / float(total_investment)) * 100  # ROI in percentage

    # Get timeOpen and timeClose
    timeOpen = min(trade['createdAt'] for trade in trades)  # Earliest trade
    timeClose = max(trade['createdAt'] for trade in trades)  # Latest trade

    # Convert timestamps to human-readable format (optional)
    timeOpen = datetime.fromtimestamp(int(timeOpen) / 1000).strftime('%Y-%m-%d %H:%M:%S')
    timeClose = datetime.fromtimestamp(int(timeClose) / 1000).strftime('%Y-%m-%d %H:%M:%S')

    # Return all details
    return {
        'realised_pnl': realised_pnl,
        'roi': roi,
        'timeOpen': timeOpen,
        'timeClose': timeClose,
        'priceOpen': priceOpen,
        'priceClose': priceClose,
        'position_type': position_type
    }