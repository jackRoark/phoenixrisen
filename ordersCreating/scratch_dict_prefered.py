import random

# New format for dict_prefered and dict_avoid
dict_prefered = {'coins_prefered': ['apple']} #, 'banana', 'orange'
dict_avoid    = {'coins_avoid'   : ['kiwi', 'apricot']}
dict_15 = [
    # {'coin': 'apple', 'side': 'long'}, # yes
    {'coin': 'kiwi', 'side': 'long'}, # no
    # {'coin': 'orange', 'side': 'long'}, # yes
    # {'coin': 'aaa', 'side': 'long'}, 
    # {'coin': 'bbb', 'side': 'long'}, 
    # {'coin': 'cccc', 'side': 'long'}, 
    # {'coin': 'dddd', 'side': 'long'}, 
    # {'coin': 'pear', 'side': 'long'}, 
    # {'coin': 'melon', 'side': 'long'}, 
    # {'coin': 'banana', 'side': 'long'}, # yes
    # {'coin': 'apricot', 'side': 'long'}, # no
    {'coin': 'mango', 'side': 'long'}
    ]

# Extract coin lists
coins_prefered = set(dict_prefered['coins_prefered'])  # Set for O(1) lookup
coins_avoid    = set(dict_avoid['coins_avoid'])          # Set for O(1) lookup
coins_15       = {d['coin'] for d in dict_15}               # Set of coins in dict_15
print(coins_prefered)
print(coins_avoid)
print(coins_15)
# Step 1: Filter dict_15 for preferred coins that are in coins_15 and not in coins_avoid
filtered_dict_prefered = [d for d in dict_15 if d['coin'] in coins_prefered and d['coin'] not in coins_avoid]

# Step 2: Initialize dict_orders
dict_orders = filtered_dict_prefered.copy()

# Step 3: Calculate how many more entries are needed
n = 4 - len(dict_orders) if len(dict_orders) < 4 else 0

# Step 4: Add n random entries from dict_15
if n > 0:
    coins_orders = {d['coin'] for d in dict_orders}
    available_entries = [d for d in dict_15 if d['coin'] not in coins_avoid and d['coin'] not in coins_orders]
    if len(available_entries) < n:
        print(f"Warning: Only {len(available_entries)} available, needed {n}")
        dict_orders.extend(available_entries)
    else:
        dict_orders.extend(random.sample(available_entries, n))

# Output
print("dict_orders:", dict_orders)
print("length:", len(dict_orders))