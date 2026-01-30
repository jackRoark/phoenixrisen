# shared_price_reader.py
# 3. Update shared_price_reader.py - Add get_price_last_5()
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH

def get_price(ticker: str) -> float:
    ticker = f".M{ticker}"
    if ticker not in TICKER_INDEX:
        raise ValueError(f"Unknown ticker: {ticker}")

    index = TICKER_INDEX[ticker]
    shm = shared_memory.SharedMemory(name="ticker_prices")
    shared_array = np.ndarray((len(TICKER_INDEX), PRICE_HISTORY_LENGTH), dtype=np.float64, buffer=shm.buf)

    # Latest price is the last element
    price = float(shared_array[index, -1])
    shm.close()
    return price

def get_price_last_5(ticker: str) -> list:
    """Get the last 5 prices for a ticker (most recent last)"""
    ticker = f".M{ticker}"
    if ticker not in TICKER_INDEX:
        raise ValueError(f"Unknown ticker: {ticker}")

    index = TICKER_INDEX[ticker]
    shm = shared_memory.SharedMemory(name="ticker_prices")
    shared_array = np.ndarray((len(TICKER_INDEX), PRICE_HISTORY_LENGTH), dtype=np.float64, buffer=shm.buf)
    
    # Get all 5 prices
    prices = [float(price) for price in shared_array[index, :]]
    shm.close()
    return prices

# Example usage
if __name__ == "__main__":
    ticker = "FIGHTUSDT"
    print(f"{ticker} MARK price is {get_price(ticker)}")
    print(f"{ticker} last 5 prices: {get_price_last_5(ticker)}")