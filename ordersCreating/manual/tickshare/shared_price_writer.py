# shared_price_writer.py
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH

def upsert_price_with_timestamp(ticker: str, timestamp: int, price: float):
    """Update price for a specific timestamp (minute)"""
    if ticker not in TICKER_INDEX:
        raise ValueError(f"ticker not in TICKER_INDEX::{ticker}")

    try:
        shm = shared_memory.SharedMemory(name="ticker_prices_v2")
    except FileNotFoundError as e:
        print(f"Error: Shared memory not found. e::{e}")
        return

    index = TICKER_INDEX[ticker]
    # Shape: (num_tickers, PRICE_HISTORY_LENGTH, 2)
    shared_array = np.ndarray((len(TICKER_INDEX), PRICE_HISTORY_LENGTH, 2), 
                             dtype=np.float64, buffer=shm.buf)
    
    # Check if this timestamp already exists in history
    timestamp_exists = False
    for i in range(PRICE_HISTORY_LENGTH):
        if shared_array[index, i, 0] == timestamp:  # Check timestamp
            # Update existing timestamp's price
            shared_array[index, i, 1] = price
            timestamp_exists = True
            print(f"📝 Updated {ticker} minute {timestamp}: {price:.6g}")
            break
    
    if not timestamp_exists:
        # Shift all entries left (oldest drops off)
        shared_array[index, :-1, :] = shared_array[index, 1:, :]
        # Add new entry at the end
        shared_array[index, -1, 0] = timestamp  # Store timestamp
        shared_array[index, -1, 1] = price      # Store price
        print(f"📥 New minute {timestamp} for {ticker}: {price:.6g}")
    
    # Print current state
    current = []
    for i in range(PRICE_HISTORY_LENGTH):
        ts = shared_array[index, i, 0]
        pr = shared_array[index, i, 1]
        if ts > 0:
            from datetime import datetime
            dt = datetime.fromtimestamp(ts)
            current.append(f"{dt.strftime('%H:%M')}={pr:.6g}")
    
    if current:
        print(f"   History: {' ← '.join(current)}")
    
    shm.close()

if __name__ == "__main__":
    # Test
    upsert_price_with_timestamp(".MFIGHTUSDT", 1769725560, 0.01639)
    upsert_price_with_timestamp(".MFIGHTUSDT", 1769725560, 0.01640)  # Update same minute
    upsert_price_with_timestamp(".MFIGHTUSDT", 1769725620, 0.01638)  # New minute