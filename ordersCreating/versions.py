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



def fn_orderCreate_response(request):
    import sys

    print('----------------------------------')
    print('PYTHON Version', sys.version)
    print('CCXT Version:', ccxt.__version__)
    print('----------------------------------')

    # print(sys.path)
    for path in sys.path:
        print(path)

    dict_3things = {'PYTHON Version': sys.version, 
                    'CCXT Version:': ccxt.__version__, 
                    'sys.path': sys.path}
    return dict_3things
 