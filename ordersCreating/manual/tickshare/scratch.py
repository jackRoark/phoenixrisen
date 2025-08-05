from shared_price_reader import get_price

# Get the current price of ETH
eth_price = get_price("eth")
print(f"ETH price: {eth_price}")