# cleanup.py
from multiprocessing import shared_memory
import numpy as np

try:
    shm = shared_memory.SharedMemory(name="ticker_prices")
    shm.close()
    shm.unlink()  # Delete the shared memory
    print("✅ Cleaned up existing shared memory")
except FileNotFoundError:
    print("ℹ️ No shared memory to clean up")