# import numpy as np
# from multiprocessing import shared_memory
# from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH

# shm = shared_memory.SharedMemory(name="ticker_prices_v2")
# shared_array = np.ndarray(
#     (len(TICKER_INDEX), PRICE_HISTORY_LENGTH, 2),
#     dtype=np.float64,
#     buffer=shm.buf
# )

# tickers_with_zero = []

# for ticker, index in TICKER_INDEX.items():
#     timestamp_history = shared_array[index, :, 0]
#     price_history = shared_array[index, :, 1]

#     has_zero_timestamp = np.any(timestamp_history == 0)
#     has_zero_price = np.any(price_history == 0)

#     if has_zero_timestamp or has_zero_price:
#         tickers_with_zero.append({
#             "ticker": ticker,
#             "zero_timestamps": has_zero_timestamp,
#             "zero_prices": has_zero_price,
#             "timestamps": timestamp_history.copy(),
#             "prices": price_history.copy(),
#         })

# shm.close()

# print("Tickers with zero values:")
# counter = 1
# for entry in tickers_with_zero:
#     print(counter, entry)
#     counter += 1

# https://www.meta.ai/share/NV4DERIA9qD    
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKER_INDEX, PRICE_HISTORY_LENGTH

shm = shared_memory.SharedMemory(name="ticker_prices_v2")
shared_array = np.ndarray(
    (len(TICKER_INDEX), PRICE_HISTORY_LENGTH, 2),
    dtype=np.float64,
    buffer=shm.buf
)

tickers_with_all_zeros = []

for ticker, index in TICKER_INDEX.items():
    timestamp_history = shared_array[index, :, 0]
    price_history = shared_array[index, :, 1]

    # Check if ALL timestamps are zero AND ALL prices are zero
    if np.all(timestamp_history == 0) and np.all(price_history == 0):
        tickers_with_all_zeros.append({
            "ticker": ticker,
            "timestamps": timestamp_history.copy(),
            "prices": price_history.copy(),
        })

shm.close()

print("Tickers where ALL timestamps and ALL prices are zero:")
counter = 0
for entry in tickers_with_all_zeros:
    counter += 1
    print(counter, entry)
if counter == 0:
    print("none!")