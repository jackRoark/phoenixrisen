# init_shared_prices.py
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH

def init_shared_prices():
    """Initialize shared memory with zeros for timestamps and prices"""
    num_tickers = len(TICKER_INDEX)
    # Now we store [timestamp, price] for each history slot
    # float64 for both timestamp and price (8 bytes each)
    size = num_tickers * PRICE_HISTORY_LENGTH * 2 * 8
    
    try:
        shm = shared_memory.SharedMemory(name="ticker_prices", create=True, size=size)
    except FileExistsError:
        shm = shared_memory.SharedMemory(name="ticker_prices")
    
    # Shape: (num_tickers, PRICE_HISTORY_LENGTH, 2)
    # [:, :, 0] = timestamps, [:, :, 1] = prices
    shared_array = np.ndarray((num_tickers, PRICE_HISTORY_LENGTH, 2), 
                             dtype=np.float64, buffer=shm.buf)
    shared_array[:] = 0.0  # Initialize with zeros
    
    print(f"✅ Initialized shared memory for {num_tickers} tickers")
    print(f"   Each has {PRICE_HISTORY_LENGTH} history slots with [timestamp, price]")
    return shm