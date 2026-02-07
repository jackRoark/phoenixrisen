# cleanup.py
# from multiprocessing import shared_memory
# import numpy as np

# # try:
# #     shm = shared_memory.SharedMemory(name="ticker_prices_v2")
# #     shm.close()
# #     shm.unlink()  # Delete the shared memory
# #     print("✅ Cleaned up existing shared memory")
# # except FileNotFoundError:
# #     print("ℹ️ No shared memory to clean up")
    
# from multiprocessing import shared_memory
# shm = shared_memory.SharedMemory(name="ticker_prices_v2")
# print("Existing size:", shm.size)
# shm.close()
# shm.unlink()

# from multiprocessing import shared_memory

# try:
#     shm = shared_memory.SharedMemory(name="ticker_prices_v2")
#     print("Found existing ticker_prices_v2 shm, size:", shm.size)
#     shm.close()
#     shm.unlink()
#     print("Unlinked existing ticker_prices_v2 shm")
# except FileNotFoundError:
#     print("No existing ticker_prices_v2 shm")

from multiprocessing import shared_memory

try:
    shm = shared_memory.SharedMemory(name="ticker_prices_v2")
    print("Found:", shm.size)
    shm.close()
    shm.unlink()
    print("Unlinked")
except FileNotFoundError:
    print("No existing ticker_prices_v2 shm")
