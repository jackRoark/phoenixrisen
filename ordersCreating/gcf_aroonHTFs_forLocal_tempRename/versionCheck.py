import sys
import ccxt

dict_3things = {'PYTHON Version': sys.version, 
                'CCXT Version:': ccxt.__version__, 
                'sys.path': sys.path}
for thing in dict_3things:
    if thing != 'sys.path':
        print('\n', thing, 'vvvvvvvvvvvvvvvvvvvvvvv',
            dict_3things[thing])
    else:
        print('\n', thing, 'vvvvvvvvvvvvvvvvvvvvvvv')
        for path in dict_3things[thing]:
            print('      ', path)