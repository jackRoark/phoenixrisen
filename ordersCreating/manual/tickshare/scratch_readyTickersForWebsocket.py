from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_placeOrderLoop'))
from fns_misc import fn_phemexSymbolFromTVsymbol
group1 = """
PHEMEX:RIVERUSDT.P,PHEMEX:STGUSDT.P,PHEMEX:ROSEUSDT.P,PHEMEX:METUSDT.P,PHEMEX:ZROUSDT.P,PHEMEX:DUSKUSDT.P,PHEMEX:ETHFIUSDT.P,PHEMEX:PIPPINUSDT.P,PHEMEX:GUNUSDT.P
"""

# turn into list ---------------------------------------------
# --either from column \n-separated...
tickers = [line.upper().rstrip() for line in group1.strip().split('\n') if line]
# --...or from single csv line
tickers = [line.upper() for line in group1.strip().split(',') if line]
# if __name__ == "__main__":
#     print('\ntickers::', tickers)
#     print()

# watchlist
if __name__ == "__main__":
    print()
    print(", ".join(f"PHEMEX:{fn_phemexSymbolFromTVsymbol(symbol).replace('u1', '1')}.P" for symbol in tickers))

# Apply function to each ticker and prepend
processed_tickers = [f".M{fn_phemexSymbolFromTVsymbol(t)}" for t in tickers]
if __name__ == "__main__":
    print('\nprocessed_tickers::', processed_tickers)
    print()

# stop if misspelled one:
if any('not found!' in ticker for ticker in processed_tickers):
    print('whoa!, wait!, misspelling!')
    sys.exit()  # stops the script immediately

# create dict around each and append to list
result = []
for i, ticker in enumerate(processed_tickers, start=1):
    result.append({
        "id": i,
        "method": "tick_p.subscribe",
        "params": [f"{ticker}"]
    })
if __name__ == "__main__":
    print('\nresult::', result)
    print()

# Example: print the list of dicts
# for item in result:
#     print(item)
