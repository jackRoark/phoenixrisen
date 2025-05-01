#region: foo
from google.cloud import firestore
db = firestore.Client()
import re

ref_orderDicts = db.collection('orderDicts')
ref_orderDictsP = db.collection('orderDictsP')


# Optional override: define a single doc ID to debug
debug_doc_id = ''  # e.g. '250421_1207' to inspect just one
debug_doc_idP = debug_doc_id + 'p'

howManyBack = 300 # |||||||||||||||||||||||||||||

if debug_doc_id != '':
    doc  = ref_orderDicts.document(debug_doc_id  ).get()
    docP = ref_orderDictsP.document(debug_doc_idP).get()
    
    if not doc.exists:
        print(f"YO! '{debug_doc_id}' not found in orderDicts ❌")
    if not docP.exists:
        print(f"YO! '{debug_doc_idP}' not found in orderDictsP ❌")
        
    list_docsRecent  = [doc]   if doc.exists   else []
    list_docsRecentP = [docP]  if docP.exists  else []
    list_docsRecentB = list_docsRecent + list_docsRecentP
else:
    docs_recent = ref_orderDicts.order_by('__name__', direction=firestore.Query.DESCENDING).limit(howManyBack).stream()
    docs_recentP = ref_orderDictsP.order_by('__name__', direction=firestore.Query.DESCENDING).limit(howManyBack).stream()
    list_docsRecent  = list(docs_recent)
    list_docsRecentP = list(docs_recentP)
    list_docsRecentB = list_docsRecent + list_docsRecentP
 
#endregion
show_spaceTimes   = True #  |||||||||||||||||||||||||||
show_watchlist    = True # ||||||||||||||||||||||||||||
show_coinList     = False # ||||||||||||||||||||||||||||
show_coinSideDict = False # ||||||||||||||||||||||||||||

counter = 1
for doc in reversed(list_docsRecentB):
    doc_dict = doc.to_dict()
    # if 'data' not in doc_dict:
    #     print(f"\n\nYO! look! 🔥 '{doc.id}' is missing the 'data' key!vvvvvvvvvvvvvvv")
    
    list_orders = doc_dict.get('data', [])
    coin_list   = []
    list_coinSideDict = []
    print(f'\n{doc.id} ---[{len(list_orders)}]----------------------vvvv{counter}')
    for orderDict in list_orders:
        if show_spaceTimes:
            print(f'{orderDict["side"]}::{orderDict["coin"]}')
        if show_watchlist or show_coinList:
            coin_list.append(orderDict["coin"])
        if show_coinSideDict: 
            list_coinSideDict.append(orderDict)
    if show_watchlist:
        justWatchlist = ", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in coin_list)
        # prefixed with timeNames
        print(f'###{doc.id}, {justWatchlist},###{doc.id}-winners, ###{doc.id}-gotta fix, ')
    if show_coinSideDict:
        print(list_coinSideDict)
    if show_coinList:
        print(coin_list)
    counter += 1

dict_acceptingLongsShorts = db.collection('booleans').document('acceptingLongsShorts').get().to_dict()        
print(
    f"\n"
    f"howManyBack::::::::::::[{howManyBack}]\n"
    f"acceptingLong::::::::::{dict_acceptingLongsShorts['acceptingLong' ]}\n"
    f"acceptingShort:::::::::{dict_acceptingLongsShorts['acceptingShort']}\n"
    f"acceptingPreferedOnly::{dict_acceptingLongsShorts['acceptingPreferedOnly']}\n"
    f"debug_doc_id:::::::::::{debug_doc_id}\n"
    )
