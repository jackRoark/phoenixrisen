# now it's dicts inside of lists
from google.cloud import firestore
db = firestore.Client()
from fns_misc import fn_phemexSymbolFromTVsymbol
import random

def fn_counterFirestore(request):
    jsonFromTV = request.get_json()

    tv_timeBarClose = jsonFromTV.get("thisTimeBarClose")  
    timeName        = tv_timeBarClose.replace('.','').replace(':','').replace(' ', '_')[2:13:1]
    tv_side         = jsonFromTV.get("side")  
    tv_ticker       = jsonFromTV.get("ticker")

    symbol_phemex = fn_phemexSymbolFromTVsymbol(tv_ticker)
    dict_new    = {'side': tv_side, 'coin': symbol_phemex}
    list_toSend = []

    # counter increment for this list
    counter_ref = db.collection('counters').document(timeName)
    counter_ref.set({'count': firestore.Increment(1)}, merge=True)

    # insert list_new (create if no exist, add either way, ignore if already there)
    doc_ref = db.collection('orderDicts').document(timeName)
    doc_ref.set({'data': firestore.ArrayUnion([dict_new])}, merge=True)

    # counter how many in this list now
    doc = counter_ref.get()
    count = doc.to_dict()['count']
    # only need to get() dict of orders if exactly 7----------------------------
    if count < 7:
        # send nothing, wait
        pass
    elif count == 7:
        # send 7-order dict
        dict_orders = doc_ref.get().to_dict()
        list_toSend = dict_orders['data']
        # inserting scratch_dict_prefered.py here````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````
        dict_15       = list_toSend
        prefered_ref  = db.collection('preferedAvoid').document('prefered')
        avoid_ref     = db.collection('preferedAvoid').document('avoid')
        dict_prefered = prefered_ref.get().to_dict() or {}
        dict_avoid    = avoid_ref.get().to_dict() or {}
        # Extract coin lists
        coins_prefered = set(dict_prefered['coins_prefered'])  # Set for O(1) lookup
        coins_avoid    = set(dict_avoid['coins_avoid'])        # Set for O(1) lookup
        coins_15       = {d['coin'] for d in dict_15}          # Set of coins in dict_15
        print(coins_prefered)
        print(coins_avoid)
        print(coins_15)
        # Step 1: Filter dict_15 for preferred coins that are in coins_15 and not in coins_avoid
        filtered_dict_prefered = [d for d in dict_15 if d['coin'] in coins_prefered and d['coin'] not in coins_avoid]
        # Step 2: Initialize dict_orders
        dict_orders = filtered_dict_prefered.copy()
        # Step 3: Calculate how many more entries are needed
        n = 4 - len(dict_orders) if len(dict_orders) < 4 else 0
        # Step 4: Add n random entries from dict_15
        if n > 0:
            coins_orders = {d['coin'] for d in dict_orders}
            available_entries = [d for d in dict_15 if d['coin'] not in coins_avoid and d['coin'] not in coins_orders]
            if len(available_entries) < n:
                print(f"Warning: Only {len(available_entries)} available, needed {n}")
                dict_orders.extend(available_entries)
            else:
                dict_orders.extend(random.sample(available_entries, n))
        list_toSend = dict_orders
        # END inserting scratch_dict_prefered.py here`````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````````
    elif count > 7:
        # send additional single-order dict
        list_toSend = [dict_new]
        print('$$$$$$---list_toSend::::::::::::::', list_toSend)
        # but first let's make sure it's not in avoid
        # Filter list_toSend for coins that are not in coins_avoid
        avoid_ref     = db.collection('preferedAvoid').document('avoid')
        dict_avoid    = avoid_ref.get().to_dict() or {}
        set_coins_avoid = set(dict_avoid['coins_avoid']) # Set for O(1) lookup
        print('$$$$$$---set_coins_avoid::::::::::', set_coins_avoid)
        list_toSend_noBadCoins = [d for d in list_toSend if d['coin'] not in set_coins_avoid]
        print('$$$$$$---list_toSend_noBadCoins:::', list_toSend_noBadCoins)
        # Step 2: Initialize dict_orders
        list_toSend = list_toSend_noBadCoins.copy()
    else:
        pass
    
    # now that we have list_toSend which contains either 7 or or 1, make sure:
    #   get 4 or less randoms, but
    #   if they exist in list_prefered, they get mandatorily included
    #   if they exist in list_avoid   , they get mandatorily excluded


    
    return list_toSend
