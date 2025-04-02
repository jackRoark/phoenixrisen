
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import *
from tabulate import tabulate


exchange = fn_getExchangeForThisSubAcct('sieben')

params = {'settle': 'USDT'}
positions = exchange.fetch_positions(params=params)

# Extract the 'info' data
info_data = [foo["info"] for foo in positions]
# print(info_data[:2])

# Convert list of dicts to table
table = tabulate(info_data, headers="keys", tablefmt="pipe")

# Print the table
print(table)