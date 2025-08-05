from google.cloud import firestore
db = firestore.Client()
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'ordersCreating/gcf_aroon_v3'))
from fns_misc import fn_phemexSymbolFromTVsymbol
import datetime

prefered_ref = db.collection('preferedAvoid').document('prefered')
avoid_ref    = db.collection('preferedAvoid').document('avoid')

# Define coins and their intended actions
addPreferedRemoveAvoid = ['ACEUSDT', 'ARKMUSDT', 'BIOUSDT', 'DUSDT', 'PHBUSDT', 'TIAUSDT']
#|||||||||||||||||||||||||||||||||
addAvoidRemovePrefered = [
    # 'kava', 'degen', 'w', 'flm', 'joe', 'rdnt', 'tnsr', 
    #                       'xvs', 'mina', 'lina', 'eos', 'dydx', 'alt'
                          ]   #|||||||||||||||||||||||||||||||||
actions = {
    'add_prefered'   : addPreferedRemoveAvoid, 
    'add_avoid'      : addAvoidRemovePrefered, 
    'remove_prefered': addAvoidRemovePrefered, 
    'remove_avoid'   : addPreferedRemoveAvoid  
}

# Process and validate coins
def process_coin(coin):
    if not coin:
        return None
    phemex_symbol = fn_phemexSymbolFromTVsymbol(coin)
    if phemex_symbol and phemex_symbol[-4:] == 'USDT':
        return phemex_symbol
    print(f"Error: '{coin}' processed to '{phemex_symbol}' which isn't USDT-based. Skipping.")
    return None

# Reset flags
reset_prefered = False  #|||then chamge it right back to False!! |||||||||||||||||||||
reset_avoid    = False  #|||then chamge it right back to False!! |||||||||||||||||||||

# Handle resets and filter actions
if reset_prefered:
    prefered_ref.set({'coins_prefered': []}, merge=False)
if reset_avoid:
    avoid_ref.set({'coins_avoid': []}, merge=False)

# Only process if at least one category isn't reset
if not (reset_prefered and reset_avoid):
    actions_to_process = actions.copy()
    if reset_prefered:
        actions_to_process = {k: v for k, v in actions_to_process.items() if not k.startswith('prefered')}
    if reset_avoid:
        actions_to_process = {k: v for k, v in actions_to_process.items() if not k.endswith('avoid')}
    # Process only relevant actions
    processed = {
        key: [symbol for symbol in map(process_coin, coins) if symbol]
        for key, coins in actions_to_process.items()
    }
    # Apply Firestore updates only for non-reset categories
    if processed.get('add_prefered'):
        prefered_ref.set({'coins_prefered': firestore.ArrayUnion(processed['add_prefered'])}, merge=True)
    if processed.get('add_avoid'):
        avoid_ref.set({'coins_avoid': firestore.ArrayUnion(processed['add_avoid'])}, merge=True)
    # Split the condition for clarity
    remove_prefered = processed.get('remove_prefered')
    if remove_prefered and prefered_ref.get().exists:
        prefered_ref.update({'coins_prefered': firestore.ArrayRemove(remove_prefered)})
    remove_avoid = processed.get('remove_avoid')
    if remove_avoid and avoid_ref.get().exists:
        avoid_ref.update({'coins_avoid': firestore.ArrayRemove(remove_avoid)})
        
# Retrieve and print results
dict_prefered = prefered_ref.get().to_dict() or {}
dict_avoid = avoid_ref.get().to_dict() or {}
print(f'''
Preferred coins::[{len(dict_prefered['coins_prefered'])}]::
{dict_prefered.get('coins_prefered', [])}
\nAvoided coins::[{len(dict_avoid['coins_avoid'])}]::
{dict_avoid.get('coins_avoid', [])}
''')
print(f"{datetime.datetime.utcnow()} \
UTC, Preferred coins::{dict_prefered.get('coins_prefered', [])}\
:: \
Avoided coins::{dict_avoid.get('coins_avoid', [])} \
:: \
"\
      ) 