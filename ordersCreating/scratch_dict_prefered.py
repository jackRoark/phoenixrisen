import random

# Example lists of dictionaries
dict_prefered = [{'coin': 'banana', 'side': 'long'}, {'coin': 'orange', 'side': 'long'}, {'coin': 'cumquat', 'side': 'long'}]
dict_15 = [{'coin': 'apple', 'side': 'long'}, {'coin': 'kiwi', 'side': 'long'}, {'coin': 'orange', 'side': 'long'}, 
           {'coin': 'pear', 'side': 'long'}, {'coin': 'melon', 'side': 'long'}, {'coin': 'banana', 'side': 'long'}, 
           {'coin': 'apricot', 'side': 'long'}, {'coin': 'mango', 'side': 'long'}]
# dict_avoid = [{'coin': 'kiwi', 'side': 'long'}, {'coin': 'apricot', 'side': 'long'}, {'coin': 'mango', 'side': 'long'}]
dict_avoid = [{'coin': 'kiwi', 'side': 'long'}, {'coin': 'apple', 'side': 'long'}]

# Extract 'coin' values for easier comparison
coins_15 = {d['coin'] for d in dict_15}
coins_avoid = {d['coin'] for d in dict_avoid}

print("coins_15:", coins_15)
print("coins_avoid:", coins_avoid)

# Step 1: Filter dict_prefered to include only entries where 'coin' is in dict_15 and not in dict_avoid
filtered_dict_prefered = [d for d in dict_prefered if d['coin'] in coins_15 and d['coin'] not in coins_avoid]
print("filtered_dict_prefered:", filtered_dict_prefered)

# Step 2: Initialize dict_orders with filtered_dict_prefered
dict_orders = filtered_dict_prefered.copy()

# Step 3: Calculate how many more entries are needed
current_len = len(dict_orders)
n = 4 - current_len if current_len < 4 else 0
print(f"Need {n} more entries from dict_15")

# Step 4: If n > 0, add n random entries from dict_15
if n > 0:
    # Filter dict_15 to exclude entries where 'coin' is in dict_avoid or already in dict_orders
    coins_orders = {d['coin'] for d in dict_orders}
    available_entries = [d for d in dict_15 if d['coin'] not in coins_avoid and d['coin'] not in coins_orders]
    print("available_entries:", available_entries)
    
    # Check if there are enough available entries
    if len(available_entries) < n:
        print(f"Warning: Not enough unique entries in dict_15. Need {n}, but only {len(available_entries)} available.")
        dict_orders.extend(available_entries)
    else:
        # Select n random entries
        random_entries = random.sample(available_entries, n)
        print("random_entries selected:", random_entries)
        dict_orders.extend(random_entries)

# Output the result
print("dict_orders:", dict_orders)
print("length of dict_orders:", len(dict_orders))

# Verify no avoided coins are included
final_coins = {d['coin'] for d in dict_orders}
if final_coins & coins_avoid:  # Intersection checks for overlap
    print("Error: dict_orders contains avoided coins:", final_coins & coins_avoid)