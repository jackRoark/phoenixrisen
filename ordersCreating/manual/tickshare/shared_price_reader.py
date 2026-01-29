# shared_price_reader.py
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX

def get_price(ticker: str) -> float:
    ticker = f".M{ticker}"
    # print('ticker:::::', ticker)
    if ticker not in TICKER_INDEX:
        raise ValueError(f"Unknown ticker: {ticker}")

    index = TICKER_INDEX[ticker]
    shm = shared_memory.SharedMemory(name="ticker_prices")
    shared_array = np.ndarray((len(TICKER_INDEX),), dtype=np.float64, buffer=shm.buf)

    price = float(shared_array[index])
    shm.close()
    return price

# Example usage
if __name__ == "__main__":
    ticker = "METUSDT"
    print(f"{ticker} MARK price is {get_price(ticker)}")
