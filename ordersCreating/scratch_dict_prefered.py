import random

# Example dictionaries
dict_prefered = {"apple": 5, "banana": 3}  # length is 2
dict_15 = {"apple": 99, "orange": 2, "grape": 7, "mango": 4, "kiwi": 6, "pear": 1,
          "peach": 3, "plum": 8, "cherry": 9, "lemon": 10, "lime": 11,
          "papaya": 12, "melon": 13, "berry": 14, "apricot": 15, "fig": 16}

# Ensure dict_prefered has length <= 4
if len(dict_prefered) > 4:
    raise ValueError("dict_prefered must have 4 or fewer key-value pairs")

# Calculate how many random pairs we need from dict_15
n = 4 - len(dict_prefered)

# Create dict_orders with all pairs from dict_prefered
dict_orders = dict_prefered.copy()

# Filter out keys from dict_15 that are already in dict_prefered
available_pairs = [(k, v) for k, v in dict_15.items() if k not in dict_prefered]

# Check if we have enough unique pairs in dict_15
if len(available_pairs) < n:
    raise ValueError(f"dict_15 does not have enough unique keys. Need {n}, but only {len(available_pairs)} available.")

# Add n random pairs from the filtered dict_15
if n > 0:
    random_pairs = random.sample(available_pairs, n)
    dict_orders.update(random_pairs)

# Print the result
print("dict_orders:", dict_orders)