import json

# Read the original JSON file
with open('D:\_\gitRepos\phoenixRisen\jsonReturned\\turnovers.json', 'r') as f:
    data = json.load(f)

# Process the data:
# 1. Convert non-null values to float
# 2. Replace null with 0
# 3. Sort by value descending
processed_data = {
    k: float(v) if v is not None else 0.0
    for k, v in data.items()
}

# Sort by value descending
sorted_data = dict(sorted(
    processed_data.items(),
    key=lambda item: item[1],
    reverse=True
))

# Write the sorted data to a new file
with open('D:\_\gitRepos\phoenixRisen\jsonReturned\\turnovers_sorted.json', 'w') as f:
    json.dump(sorted_data, f, indent=4)  # indent=4 for pretty formatting

print("Processing complete. Results written to turnovers_sorted.json")
print(f'click: D:\_\gitRepos\phoenixRisen\jsonReturned\\turnovers.json')
