# change python interpreter used here:
# command pallet/python select interpreter


import ccxt
import sys

print('----------------------------------')
print('PYTHON Version', sys.version)
print('CCXT Version:', ccxt.__version__)
print('----------------------------------')

# print(sys.path)
for path in sys.path:
    print(path)