from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'gcf_placeOrderLoop'))
from fns_misc import fn_phemexSymbolFromTVsymbol
group1 = """
PHEMEX:WHITEWHALEUSDT.P,PHEMEX:COLLECTUSDT.P,PHEMEX:COAIUSDT.P,PHEMEX:ATOMUSDT.P,PHEMEX:SUSDT.P,PHEMEX:AEVOUSDT.P,PHEMEX:BATUSDT.P,PHEMEX:LITUSDT.P,PHEMEX:TRADOORUSDT.P,PHEMEX:IPUSDT.P,PHEMEX:PUMPUSDT.P,PHEMEX:ETHFIUSDT.P,PHEMEX:PTUSDT.P,PHEMEX:SOLUSDT.P,PHEMEX:BREVUSDT.P,PHEMEX:LPTUSDT.P,PHEMEX:YBUSDT.P,PHEMEX:2ZUSDT.P,PHEMEX:ANIMEUSDT.P,PHEMEX:1INCHUSDT.P,PHEMEX:LINKUSDT.P,PHEMEX:WOOUSDT.P,PHEMEX:OPENUSDT.P,PHEMEX:ETHUSDT.P,PHEMEX:SPXUSDT.P,PHEMEX:XPLUSDT.P,PHEMEX:AIXBTUSDT.P,PHEMEX:PLUMEUSDT.P,PHEMEX:WLDUSDT.P,PHEMEX:OMUSDT.P,PHEMEX:ARBUSDT.P,PHEMEX:FILUSDT.P,PHEMEX:APTUSDT.P,PHEMEX:ICPUSDT.P,PHEMEX:VETUSDT.P,PHEMEX:TAOUSDT.P,PHEMEX:ARKMUSDT.P,PHEMEX:DOGEUSDT.P,PHEMEX:COMPUSDT.P,PHEMEX:INJUSDT.P,PHEMEX:FETUSDT.P,PHEMEX:ENAUSDT.P,PHEMEX:MANAUSDT.P,PHEMEX:NMRUSDT.P,PHEMEX:ORDIUSDT.P,PHEMEX:CFXUSDT.P,PHEMEX:CCUSDT.P,PHEMEX:SUSHIUSDT.P,PHEMEX:MANTAUSDT.P,PHEMEX:OPUSDT.P,PHEMEX:SEIUSDT.P,PHEMEX:VIRTUALUSDT.P,PHEMEX:ARUSDT.P,PHEMEX:1000BONKUSDT.P,PHEMEX:SUPERUSDT.P,PHEMEX:BIOUSDT.P,PHEMEX:EIGENUSDT.P,PHEMEX:WIFUSDT.P,PHEMEX:TURBOUSDT.P,PHEMEX:MOODENGUSDT.P,PHEMEX:PEOPLEUSDT.P,PHEMEX:ANKRUSDT.P,PHEMEX:WUSDT.P,PHEMEX:WALUSDT.P,PHEMEX:PENGUUSDT.P,PHEMEX:ASTRUSDT.P,PHEMEX:RENDERUSDT.P,PHEMEX:PIPPINUSDT.P,PHEMEX:GIGGLEUSDT.P,PHEMEX:BRETTUSDT.P,PHEMEX:PYTHUSDT.P,PHEMEX:WCTUSDT.P,PHEMEX:KAIAUSDT.P,PHEMEX:AEROUSDT.P,PHEMEX:ZKUSDT.P,PHEMEX:JTOUSDT.P,PHEMEX:SUIUSDT.P,PHEMEX:BOMEUSDT.P,PHEMEX:SYNUSDT.P,PHEMEX:DEEPUSDT.P,PHEMEX:FARTCOINUSDT.P,PHEMEX:ZKPUSDT.P,PHEMEX:ZECUSDT.P,PHEMEX:XRPUSDT.P,PHEMEX:LIGHTUSDT.P,PHEMEX:STABLEUSDT.P,PHEMEX:DUSKUSDT.P,PHEMEX:ZILUSDT.P,PHEMEX:HUMAUSDT.P,PHEMEX:RVVUSDT.P,PHEMEX:STXUSDT.P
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
processed_tickers = [f"{fn_phemexSymbolFromTVsymbol(t)}" for t in tickers]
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
# In scratch_readyTickersForWebsocket.py, add:
def get_kline_subscriptions(tickers):
    """Create kline subscriptions for 1-minute bars"""
    subscriptions = []
    for i, symbol in enumerate(processed_tickers, start=1):
        subscriptions.append({
            "id": i,
            "method": "kline.subscribe",
            "params": [symbol, 60]  # 60 seconds = 1 minute
        })
    return subscriptions

# Add to exports
if __name__ == "__main__":
    # ... existing code ...
    kline_result = get_kline_subscriptions(processed_tickers)
    print('\nkline_result::', kline_result)