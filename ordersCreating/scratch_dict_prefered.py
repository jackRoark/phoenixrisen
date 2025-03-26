import random

# New format for dict_prefered and dict_avoid
dict_prefered = {'coins_prefered': ['apple']} #, 'banana', 'orange'
dict_avoid    = {'coins_avoid'   : ['kiwi', 'apricot', 'melon']}
dict_15 = [
    {'coin': 'apple', 'side': 'long'}, # yes
    {'coin': 'kiwi', 'side': 'long'}, # no
    {'coin': 'orange', 'side': 'long'}, # yes
    {'coin': 'aaa', 'side': 'long'}, 
    {'coin': 'bbb', 'side': 'long'}, 
    {'coin': 'cccc', 'side': 'long'}, 
    {'coin': 'dddd', 'side': 'long'}, 
    {'coin': 'pear', 'side': 'long'}, 
    {'coin': 'melon', 'side': 'long'}, 
    {'coin': 'banana', 'side': 'long'}, # yes
    # {'coin': 'apricot', 'side': 'long'}, # no
    {'coin': 'mango', 'side': 'long'}
    ]

# Extract coin lists
coins_prefered = set(dict_prefered['coins_prefered'])  # Set for O(1) lookup
coins_avoid    = set(dict_avoid['coins_avoid'])          # Set for O(1) lookup
coins_15       = {d['coin'] for d in dict_15}               # Set of coins in dict_15
print('coins_prefered::', coins_prefered)
print('coins_avoid::', coins_avoid)
print('coins_15::', coins_15)
# Step 1: Filter dict_15 for preferred coins that are in coins_15 and not in coins_avoid
filtered_dict_prefered = [d for d in dict_15 if d['coin'] in coins_prefered and d['coin'] not in coins_avoid]

# Step 2: Initialize dict_orders
list_dict_orders = filtered_dict_prefered.copy()

# Step 3: Calculate how many more entries are needed
n = 50 - len(list_dict_orders) if len(list_dict_orders) < 50 else 0
print('n::', n)
# Step 4: Add n random entries from dict_15
if n > 0:
    coins_orders = {d['coin'] for d in list_dict_orders}
    available_entries = [d for d in dict_15 if d['coin'] not in coins_avoid and d['coin'] not in coins_orders]
    print(f'available_entries::{available_entries}')
    if len(available_entries) < n:
        # print(f"Warning: Only {len(available_entries)} available to add, needed {4 - len(list_dict_orders)}")
        list_dict_orders.extend(available_entries)
    else:
        list_dict_orders.extend(random.sample(available_entries, n))

# print("list_dict_orders:", list_dict_orders)
print(f'coins final [{len(list_dict_orders)}]:: {[dict["coin"] for dict in list_dict_orders]}')
# print(f"rejected from original list::    {[d for d in dict_15 if d['coin'] not in list_dict_orders]}")-->wrong

rejected_coins = [d['coin'] for d in dict_15 if d['coin'] not in [o['coin'] for o in list_dict_orders]]
print(f'rejected_coins::{rejected_coins}')