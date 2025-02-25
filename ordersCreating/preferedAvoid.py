from google.cloud import firestore
db = firestore.Client()
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'ordersCreating/gcf_aroon_v3'))
from fns_misc import fn_phemexSymbolFromTVsymbol

prefered_ref = db.collection('preferedAvoid').document('prefered')
avoid_ref    = db.collection('preferedAvoid').document('avoid')

coin_prefered       = 'beam'   #||||||||||||||||||||||||||
coin_avoid          = 'band'   #||||||||||||||||||||||||||
coinRemove_prefered = 'beam'   #||||||||||||||||||||||||||
coinRemove_avoid    = 'band'   #||||||||||||||||||||||||||

if coin_prefered != '':
    phemexPrefered = fn_phemexSymbolFromTVsymbol(coin_prefered)
    if phemexPrefered[-4:] != 'USDT':
        error message and quit here
    else: 
        prefered_ref.set({'coins_prefered': firestore.ArrayUnion([phemexPrefered])}, merge=True)



phemexAvoid           = fn_phemexSymbolFromTVsymbol(coin_avoid)
phemexRemove_Prefered = fn_phemexSymbolFromTVsymbol(coin_prefered)
phemexRemove_Avoid    = fn_phemexSymbolFromTVsymbol(coin_avoid)

avoid_ref.set(      {'coins_avoid'   : firestore.ArrayUnion([phemexAvoid]   )}, merge=True)
prefered_ref.update({'coins_prefered': firestore.ArrayRemove([phemexPrefered])}, merge=True)
avoid_ref.update(   {'coins_avoid'   : firestore.ArrayRemove([phemexAvoid]   )}, merge=True)




# Retrieve and print the 'prefered' list
dict_prefered = prefered_ref.get().to_dict()
dict_avoid    = avoid_ref.get().to_dict()
print("Preferred coins:", dict_prefered.get('coins_prefered', []))
print("Avoided coins:"  , dict_avoid.get('coins_avoid', []))