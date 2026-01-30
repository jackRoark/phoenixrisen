# shared_price_writer.py
# 2. Update shared_price_writer.py - Store rolling history
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH

def upsert_price(ticker: str, price: float):
    if ticker not in TICKER_INDEX:
        raise ValueError(f"ticker not in TICKER_INDEX::{ticker}")

    try:
        shm = shared_memory.SharedMemory(name="ticker_prices")
    except FileNotFoundError as e:
        print(f"Error: Shared memory 'ticker_prices' not found. Ensure init_shared_prices.py was run successfully. e::{e}")
        return

    index = TICKER_INDEX[ticker]
    shared_array = np.ndarray((len(TICKER_INDEX), PRICE_HISTORY_LENGTH), dtype=np.float64, buffer=shm.buf)
    
    # Shift prices left (oldest drops off)
    shared_array[index, :-1] = shared_array[index, 1:]
    # Add new price at the end
    shared_array[index, -1] = price
    
    shm.close()
    print(f"✅ Updated {ticker} to {price} (history kept)")

if __name__ == "__main__":
    upsert_price(".MESPORTSUSDT", 0.5)