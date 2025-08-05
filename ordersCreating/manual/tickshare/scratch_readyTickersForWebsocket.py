from pathlib import Path
import sys
print(str(Path(__file__).resolve().parents[3] / 'gcf_placeOrderLoop'))
sys.path.append(str(Path(__file__).resolve().parents[3] / 'ordersCreating/gcf_placeOrderLoop'))
from fns_misc import fn_phemexSymbolFromTVsymbol
group1 = """
cat
cati
sol
esports
"""

# turn into list
tickers = [line for line in group1.strip().split('\n') if line]
print('tickers::', tickers)

# Apply function to each ticker and prepend
processed_tickers = [f".M{fn_phemexSymbolFromTVsymbol(t)}" for t in tickers]
print('processed_tickers::', processed_tickers)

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

print(result)

# Example: print the list of dicts
# for item in result:
#     print(item)
