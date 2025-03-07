# 6. How to Use the Updated Function

# When posTotal = 0, call the function to calculate PNL and ROI
if posTotal == 0:
    result = calculate_pnl_and_roi(trades_thiscoin)
    print(f"Realised PNL: {result['realised_pnl']} USDT")
    print(f"ROI: {result['roi']}%")
    print(f"Time Open: {result['timeOpen']}")
    print(f"Time Close: {result['timeClose']}")
    print(f"Price Open: {result['priceOpen']}")
    print(f"Price Close: {result['priceClose']}")


# Example Output
# For the trades in your JSON, the output might look like this:    
# Realised PNL: -3.27875554 USDT
# ROI: -116.13%
# Time Open: 2025-02-27 00:31:23
# Time Close: 2025-02-27 03:33:03
# Price Open: 0.7202
# Price Close: 0.73605459