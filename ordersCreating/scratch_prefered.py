from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[0] / 'gcf_aroon_v3'))
from fns_ccxt import *
from google.cloud import firestore
db = firestore.Client()


# test
tv_ticker = 'manta'
tv_side   = 'long'

symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)
dict_new = {'side': tv_side, 'coin': symbol_phemex}
# dict_new::{'side': 'long', 'coin': 'TLMUSDT'}
list_toSend = []

prefered_ref  = db.collection('preferedAvoid').document('prefered')
dict_prefered = prefered_ref.get().to_dict() or {}
# dict_prefered::{'coins_prefered': ['TLMUSDT', 'MANTAUSDT', 'STGUSDT', 'DYMUSDT', 'EGLDUSDT', 'UNIUSDT', 'XAIUSDT', 'NTRNUSDT', 'PORTALUSDT', 'BANDUSDT', 'SSVUSDT', 'XVGUSDT', 'XTZUSDT', 'NMRUSDT', 'MYROUSDT', 'AIUSDT']}

print(f'dict_new::{dict_new}')
print(f'dict_prefered::{dict_prefered}')

# Check if the coin exists in coins_prefered
newCoinExistsInPrefered = dict_new['coin'] in dict_prefered['coins_prefered']
if newCoinExistsInPrefered:
    list_toSend = [dict_new]
    print('found')
else:
   print('list_toSend is still = []')
   print(f'dict_new gets added to list_toSend for later::{dict_new}')
    


print(f'list_toSend::{list_toSend}')
    




    prefered_ref = db.collection('preferedAvoid').document('prefered')
    
    # check if the coin exists in coins_prefered
    dict_prefered = prefered_ref.get().to_dict() or {}
    newCoinExistsInPrefered = dict_new['coin'] in dict_prefered['coins_prefered']
    # if so, new order will be created because list_toSend is > 0
    # no counter increment because it's outside of regular group
    if newCoinExistsInPrefered:
        list_toSend = [dict_new]
        print('found')
    else:
        # add to list and increment counter
        print('list_toSend is still = []')
        print(f'dict_new gets added to list_toSend for later::{dict_new}')
        # counter increment
        counter_ref.set({'count': firestore.Increment(1)}, merge=True)

        # insert list_new (create if doesn't exist, add either way, ignore if already there)
        doc_ref = db.collection('orderDicts').document(timeName)
        doc_ref.set({'data': firestore.ArrayUnion([dict_new])}, merge=True)