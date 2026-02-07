# shared_price_reader.py
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH

def get_price(ticker: str) -> float:
    """Get latest price (most recent minute's close)"""
    ticker = f"{ticker}"
    if ticker not in TICKER_INDEX:
        raise ValueError(f"get_price--Unknown ticker: {ticker}")

    index = TICKER_INDEX[ticker]
    shm = shared_memory.SharedMemory(name="ticker_prices_v2")
    # Shape: (num_tickers, PRICE_HISTORY_LENGTH, 2)
    shared_array = np.ndarray((len(TICKER_INDEX), PRICE_HISTORY_LENGTH, 2), 
                             dtype=np.float64, buffer=shm.buf)
    
    # Latest price is in the last slot (most recent)
    price = float(shared_array[index, -1, 1])
    shm.close()
    return price

def get_price_last_5(ticker: str) -> list:
    """Get last 5 minutes' prices (oldest first, newest last)"""
    ticker = f"{ticker}"
    if ticker not in TICKER_INDEX:
        raise ValueError(f"get_price_last_5--Unknown ticker: {ticker}")

    index = TICKER_INDEX[ticker]
    shm = shared_memory.SharedMemory(name="ticker_prices_v2")
    shared_array = np.ndarray((len(TICKER_INDEX), PRICE_HISTORY_LENGTH, 2), 
                             dtype=np.float64, buffer=shm.buf)
    
    # Get all 5 prices (ignore timestamps for this function)
    prices = [float(shared_array[index, i, 1]) for i in range(PRICE_HISTORY_LENGTH)]
    shm.close()
    return prices

def get_price_history_with_times(ticker: str) -> list:
    """Get last 5 minutes with timestamps: [(timestamp, price), ...]"""
    ticker = f"{ticker}"
    if ticker not in TICKER_INDEX:
        raise ValueError(f"get_price_history_with_times--Unknown ticker: {ticker}")

    index = TICKER_INDEX[ticker]
    shm = shared_memory.SharedMemory(name="ticker_prices_v2")
    shared_array = np.ndarray((len(TICKER_INDEX), PRICE_HISTORY_LENGTH, 2), 
                             dtype=np.float64, buffer=shm.buf)
    
    # Get both timestamps and prices
    history = []
    for i in range(PRICE_HISTORY_LENGTH):
        timestamp = float(shared_array[index, i, 0])
        price = float(shared_array[index, i, 1])
        if timestamp > 0:  # Only include slots with data
            history.append((timestamp, price))
    
    shm.close()
    return history

# Example usage
if __name__ == "__main__":
    # https://chatgpt.com/g/g-cKXjWStaE-python/c/683261de-d62c-8002-8fa8-96efb86e52eb
    from contextlib import contextmanager
    import time
    @contextmanager
    def time_block(label):
        global messages
        start = time.perf_counter()
        yield
        end = time.perf_counter()
        print(f"{label}::Took::{end - start:.4f} sec\n")
    
    ticker = "NIGHTUSDT"
    # print(f"{ticker} latest price: {get_price(ticker)}")
    # with time_block("get_price_last_5"):
    #     print(f"{ticker} last 5 prices: {get_price_last_5(ticker)}")
    
    # with time_block("get_price_history_with_times"):
    #     history = get_price_history_with_times(ticker)
    # if history:
    #     print(f"{ticker} history with times:")
    #     for ts, price in history:
    #         from datetime import datetime
    #         dt = datetime.fromtimestamp(ts)
    #         print(f"  {dt.strftime('%H:%M')}: {price:.6g}")
            

    with time_block("get_price"):
        print(get_price(ticker))
    with time_block("get_price_last_5"):
        print(get_price_last_5(ticker))
    with time_block("get_price_history_with_times"):
        print(get_price_history_with_times(ticker))
