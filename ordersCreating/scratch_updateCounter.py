# reset counter to 6 (just before) 7 for text (the next one will trigger)

from google.cloud import firestore
db = firestore.Client()

timeName = '250421_1208p' # ||||||||||||||||||||||||||||||||||||
setBothTo6 = False       # ||||||||||||||||||||||||||||||||||||
setBothTo0 = True        # ||||||||||||||||||||||||||||||||||||
setBothTo5 = False       # ||||||||||||||||||||||||||||||||||||
setPTo5    = False       # ||||||||||||||||||||||||||||||||||||
# ^^^choose one only for above

# # counter increment for this list
# counter_ref = db.collection('counters').document(timeName)
# # counter_ref.set({'count': firestore.Increment(1)}, merge=True)
# count = counter_ref.get().to_dict()['count']

# set counter and list back to 6--------------------------------------------------------
# if counter_ref.get().exists:
ref_orders = db.collection('orderDicts').document(timeName)
list_orderDicts = ref_orders.get().to_dict()['data']
print(
    f'before:::::::::::::::before\n'
    f'timeName:::::::::::::{timeName}\n'
    f'list_orderDicts len::{len(list_orderDicts)}\n'
    f'list_orderDicts::::::{list_orderDicts}\n')
if setBothTo6:
    # set out to 6
    counter_ref.set({'count': 6}, merge=True)
    count = counter_ref.get().to_dict()['count']
    # set list back to 6
    list_orderDicts6 = list_orderDicts[:6] 
    db.collection('orderDicts').document(timeName).set({'data': list_orderDicts6}, merge=True)
    list_orderDicts = ref_orders.get().to_dict()['data']
elif setBothTo5:
    # set out to 5
    # counter_ref.set({'count': 5}, merge=True)
    # count = counter_ref.get().to_dict()['count']
    # set list back to 5
    list_orderDicts5 = list_orderDicts[:5] 
    db.collection('orderDicts').document(timeName).set({'data': list_orderDicts5}, merge=True)
    list_orderDicts = ref_orders.get().to_dict()['data']
elif setBothTo0:
    # set count to 0
    # counter_ref.set({'count': 0}, merge=True)
    # count = counter_ref.get().to_dict()['count']
    # set list to empty
    ref_orders.update({'data': []})
    list_orderDicts = ref_orders.get().to_dict()['data']
elif setPTo5:
    count = 0
    # just for prefered:
    timeName += 'p'
    ref_orders = db.collection('orderDicts').document(timeName)
    # set list to empty
    ref_orders.update({'data': []})
    list_orderDicts = ref_orders.get().to_dict()['data']
else:
    print('huh?')
        
print(
    # f'count::::::::::::::::{count}\n'
        f'after::;;:::::::::::::after\n'
        f'timeName:::::::::::::{timeName}\n'
        f'list_orderDicts len::{len(list_orderDicts)}\n'
        f'list_orderDicts::::::{list_orderDicts}\n')
        

# else:
#     print('does not exist')
    
import datetime
print(
      f'{datetime.datetime.utcnow()} UTC') 