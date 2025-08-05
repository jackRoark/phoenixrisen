# tickshare 🐾📈

A lightweight shared memory system for tracking real-time ticker prices using Python’s `multiprocessing.shared_memory` and NumPy.

## Features

- Fast in-memory updates for financial tickers
- Simple config-driven design
- Upserts and reads prices one ticker at a time
- Automatically resizes shared memory when tickers change

## Files

| File | Purpose |
|------|---------|
| `tickers_config.py` | Defines the list of tickers and their index mapping |
| `init_shared_prices.py` | Initializes or reinitializes shared memory |
| `shared_price_writer.py` | Updates a price for a single ticker |
| `shared_price_reader.py` | Retrieves the price of a single ticker |

## Getting Started

1. Define tickers in `tickers_config.py`
2. Run `init_shared_prices.py` to initialize memory
3. Use `shared_price_writer.py` and `shared_price_reader.py` to interact

## License

Free to use, reuse, and rename. Inspired by dogs. 🐕

## Finalized Project Structure

| folder/File | Purpose |
|------|---------|
tickshare/
|  ├── __init__.py            |  # (optional, makes it a package)
|  ├── tickers_config.py      |  # Shared config of ticker symbols and indexes
|  ├── init_shared_prices.py  |  # Initializes (and resizes if needed) shared memory
|  ├── shared_price_writer.py |  # Upserts a single ticker/price
|  ├── shared_price_reader.py |  # Gets a price for a single ticker

## at the start... :

| File                    | Role                                      | Why You Need It                                          |
| ----------------------- | ----------------------------------------- | -------------------------------------------------------- |
| `tickers_config.py`     | Defines fixed structure (tickers + index) | Ensures readers and writers use consistent array indices |
| `init_shared_prices.py` | Initializes the shared memory             | Allocates memory for prices and sets default values      |

## see origin:
https://chatgpt.com/g/g-tNwCg2vYv-python/c/68910663-ddcc-8002-8586-6b3b91c51599