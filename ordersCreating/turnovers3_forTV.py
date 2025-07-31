import json
import datetime

# Read the sorted JSON file
with open('D:\_\gitRepos\phoenixRisen\jsonReturned\\turnovers_sorted.json', 'r') as f:
    data = json.load(f)

# Counter for numbering the results
counter = 1
minTurnover = 367_942 #270
maxTurnover = 100_000_000_000_000

print(f'Assets with turnover > ${minTurnover:,.2f}:')
print("-" * 40)

for asset, value in data.items():
    if value >= minTurnover and value <= maxTurnover:  # Using underscore for readability
        print(f"{counter}. {asset}: {value:,.0f}")
        counter += 1

print("-" * 40)
print(f"Total: {counter - 1} assets above threshold")

###############################################
# print(", ".join(f"PHEMEX:{asset.replace('u1', '1')}.P" for asset in data.items()))
        
# List comprehension that:
# 1. Processes only assets with value > 1M
# 2. Replaces 'u1' with '1' in symbol
# 3. Formats as "PHEMEX:{symbol}.P"
formatted_assets = [
    f"PHEMEX:{asset.replace('u1', '1')}.P" 
    for asset, value in data.items() 
    if value >= minTurnover and value <= maxTurnover
]

# Join with commas and print
print(", ".join(formatted_assets))

# for tv alerts: 
# f_checkThisCoin("PHEMEX:SNXUSDT.P")	 //	114
counter2 = 1
for asset, value in data.items():
    if value >= minTurnover and value <= maxTurnover:  # Using underscore for readability
        print(f'f_checkThisCoin(\"PHEMEX:{asset.replace("u1", "1")}.P") //{counter2} ({value:,.0f}) {datetime.datetime.now().strftime("%Y-%m-%d")}')
        counter2 += 1

print("-" * 40)
print(f"Total: {counter - 1} assets above threshold")