# 4. Update init_shared_prices.py (You'll need to create or update this)
# init_shared_prices.py
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH

def init_shared_prices():
    """Initialize shared memory with zeros for all tickers"""
    # Create shared memory array with shape (num_tickers, PRICE_HISTORY_LENGTH)
    num_tickers = len(TICKER_INDEX)
    size = num_tickers * PRICE_HISTORY_LENGTH * 8  # 8 bytes per float64
    
    try:
        shm = shared_memory.SharedMemory(name="ticker_prices", create=True, size=size)
    except FileExistsError:
        # Already exists, try to open it
        shm = shared_memory.SharedMemory(name="ticker_prices")
    
    # Initialize with zeros
    shared_array = np.ndarray((num_tickers, PRICE_HISTORY_LENGTH), dtype=np.float64, buffer=shm.buf)
    shared_array[:] = 0.0
    
    print(f"✅ Initialized shared memory for {num_tickers} tickers with {PRICE_HISTORY_LENGTH} history slots each")
    return shm

if __name__ == "__main__":
    shm = init_shared_prices()
    # Keep shared memory open or close based on your needs
    # shm.close()
    # shm.unlink()  # Only if you want to delete it