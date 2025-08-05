# init_shared_prices.py
import numpy as np
from multiprocessing import shared_memory
from tickers_config import TICKERS
import time
import signal
import sys

SHM_NAME = "ticker_prices"
EXPECTED_SIZE = len(TICKERS) * np.dtype(np.float64).itemsize

def signal_handler(sig, frame):
    print("\n🔧 Cleaning up shared memory...")
    try:
        shm = shared_memory.SharedMemory(name=SHM_NAME)
        shm.close()
        shm.unlink()
        print("✅ Shared memory cleaned up successfully.")
    except:
        pass
    sys.exit(0)

def initialize_shared_prices():
    try:
        # Try to connect to existing shared memory
        shm = shared_memory.SharedMemory(name=SHM_NAME)
        if shm.size != EXPECTED_SIZE:
            print("⚠️ Size mismatch detected. Reinitializing shared memory...")
            shm.close()
            shm.unlink()
            raise FileNotFoundError  # Fall through to creation logic
        else:
            print("✅ Shared memory already initialized and correct size.")
            return shm

    except FileNotFoundError:
        # Create new shared memory with correct size
        print("🔧 Creating new shared memory for prices...")
        initial_prices = np.zeros(len(TICKERS), dtype=np.float64)
        shm = shared_memory.SharedMemory(name=SHM_NAME, create=True, size=initial_prices.nbytes)
        shared_array = np.ndarray(initial_prices.shape, dtype=initial_prices.dtype, buffer=shm.buf)
        shared_array[:] = initial_prices
        print("✅ Initialized shared memory with zeroed prices.")
        return shm

if __name__ == "__main__":
    # Set up signal handler for graceful shutdown
    signal.signal(signal.SIGINT, signal_handler)
    signal.signal(signal.SIGTERM, signal_handler)
    
    shm = initialize_shared_prices()
    
    print("🔧 Shared memory server running. Press Ctrl+C to stop.")
    print(f"📊 Managing {len(TICKERS)} tickers: {TICKERS}")
    
    try:
        while True:
            time.sleep(1)
    except KeyboardInterrupt:
        signal_handler(None, None)