# shared_price_writer.py
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX

def upsert_price(ticker: str, price: float):
    if ticker not in TICKER_INDEX:
        raise ValueError(f"ticker not in TICKER_INDEX::{ticker}")

    try:
        shm = shared_memory.SharedMemory(name="ticker_prices")
    except FileNotFoundError as e:
        print(f"Error: Shared memory 'ticker_prices' not found. Ensure init_shared_prices.py was run successfully. e::{e}")
        return

    index = TICKER_INDEX[ticker]
    shared_array = np.ndarray((len(TICKER_INDEX),), dtype=np.float64, buffer=shm.buf)
    shared_array[index] = price
    shm.close()
    print(f"✅ Updated {ticker} to {price}")

if __name__ == "__main__":
    upsert_price(".MESPORTSUSDT", 0.5)