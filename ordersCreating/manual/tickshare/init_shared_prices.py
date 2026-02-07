import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH


def init_shared_prices():
    num_tickers = len(TICKER_INDEX)
    size = num_tickers * PRICE_HISTORY_LENGTH * 2 * 8

    print("num_tickers:", num_tickers)
    print("PRICE_HISTORY_LENGTH:", PRICE_HISTORY_LENGTH)
    print("required bytes:", size)

    try:
        shm = shared_memory.SharedMemory(
            name="ticker_prices_v2", create=True, size=size
        )
        print("CREATED shm, shm.size:", shm.size, "requested size:", size)
    except FileExistsError:
        shm = shared_memory.SharedMemory(name="ticker_prices_v2")
        print("ATTACHED existing shm, shm.size:", shm.size, "requested size:", size)

        if shm.size < size:
            raise RuntimeError(
                f"Existing shared memory too small: have {shm.size}, need {size}. "
                "You have a stale or mismatched 'ticker_prices_v2' block."
            )

    shared_array = np.ndarray(
        (num_tickers, PRICE_HISTORY_LENGTH, 2),
        dtype=np.float64,
        buffer=shm.buf,
    )
    shared_array[:] = 0.0

    print(f"✅ Initialized shared memory for {num_tickers} tickers")
    print(f"   Each has {PRICE_HISTORY_LENGTH} history slots with [timestamp, price]")
    return shm
