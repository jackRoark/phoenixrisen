import random

# Your dictionaries (replace these with your actual ones)
dict_prefered = {"apple": 5, "orange": 1, "banana": 2}
dict_15 = {"apple": 5, "orange": 1, "peach": 8}
dict_avoid = {"peach": 1, "kiwi": 2}

print("dict_prefered:", dict_prefered)
print("dict_15:", dict_15)
print("dict_avoid:", dict_avoid)

# Step 1: Filter dict_prefered to include only keys in dict_15 and not in dict_avoid
filtered_dict_prefered = {k: v for k, v in dict_prefered.items() 
                         if k in dict_15 and k not in dict_avoid}
print("filtered_dict_prefered:", filtered_dict_prefered)

# Step 2: Initialize dict_orders with filtered_dict_prefered
dict_orders = filtered_dict_prefered.copy()
print("initial dict_orders:", dict_orders)

# Step 3: Calculate how many more pairs are needed
current_len = len(dict_orders)
n = 4 - current_len if current_len < 4 else 0
print(f"Need {n} more pairs")

# Step 4: If n > 0, add n random pairs from dict_15
if n > 0:
    # Filter dict_15 to exclude keys in dict_avoid and in dict_orders
    available_pairs = [(k, v) for k, v in dict_15.items() 
                      if k not in dict_avoid and k not in dict_orders]
    print("available_pairs from dict_15:", available_pairs)
    
    # Check if there are enough available pairs
    if len(available_pairs) < n:
        print(f"Warning: Not enough unique keys in dict_15. Need {n}, but only {len(available_pairs)} available.")
        # Take all available pairs instead of raising an error
        dict_orders.update(available_pairs)
    else:
        # Select n random pairs
        random_pairs = random.sample(available_pairs, n)
        dict_orders.update(random_pairs)

# Output the result
print("final dict_orders:", dict_orders)
print("length of dict_orders:", len(dict_orders))