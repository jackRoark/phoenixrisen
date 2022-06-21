# from scratch_LIQ.py;  onenote:liq in the flow
# given the entry and sl, get the optimal leverage, which should be just outside of
# the sl

import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
import json
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
from fns_misc import *
import math

thisSignal = "COMP_220620-0830"
signals = db.collection("signals").document(thisSignal) \
    .get()
signal_dict = signals.to_dict()


# given:
tv_ticker =                     signal_dict.get('ticker')
entry     =               float(signal_dict.get('close'))
sl        = fn_decimalize(float(signal_dict.get('bandLower')), 4)

setTHISleverage = fn_optimalLeverage(tv_ticker, entry, sl)
setTHISlevFloor = math.floor(setTHISleverage.get('optimalLev'))
oldLIQ          = fn_decimalize(setTHISleverage.get('oldLIQ'), 4)


print(
f'thisSignal     : {thisSignal}\n'
f'tv_ticker      : {tv_ticker}\n'
f'entry          : {entry}\n'
f'sl             : {sl}\n'
f'liq@maxLev     : {oldLIQ}\n'
f'setTHISleverage: {setTHISleverage}\n'
f'setTHISlevFloor: {setTHISlevFloor}\n'
    )