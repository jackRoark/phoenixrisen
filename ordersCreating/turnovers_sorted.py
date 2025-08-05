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

# https://chatgpt.com/share/6867b0b6-8a1c-8002-810a-048780dbe9db
commaSeparated_data = {
    key: f"{int(float(value)):,}" for key, value in sorted_data.items()
}

# Write the sorted data to a new file
with open('D:\_\gitRepos\phoenixRisen\jsonReturned\\turnovers_sortedCommaSeparated.json', 'w') as f:
    json.dump(commaSeparated_data, f, indent=4)  # indent=4 for pretty formatting

print(f'ctrl-click: D:\_\gitRepos\phoenixRisen\jsonReturned\\turnovers_sortedCommaSeparated.json')
