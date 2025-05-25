# set gate on main from home
from google.cloud import firestore
db = firestore.Client()
import datetime
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[1] / 'commonToAll'))
from myFunctions import *
# *****************
# # you have to RUN IT!!! after you repaace
# !!!!!!!!!!!!!!RUN IT!!! RUN IT!!! 
b_acceptingLong  = False # *RUN IT!!! FUCK*********
b_acceptingShort = False # RUN IT!!! you have to RUN IT!!! after you replace
b_accepting_preferedOnly = True
boolean_ref = db.collection('booleans').document('acceptingLongsShorts')
boolean_ref.set({'acceptingLong'        : b_acceptingLong, 
                 'acceptingShort'       : b_acceptingShort,
                 'acceptingPreferedOnly': b_accepting_preferedOnly
                 }, merge=True)

dict_acceptingLongsShorts = boolean_ref.get().to_dict()

print(f"acceptingLong::::::::::{dict_acceptingLongsShorts['acceptingLong'        ]}\n"
      f"acceptingShort:::::::::{dict_acceptingLongsShorts['acceptingShort'       ]}\n"
      f"acceptingPreferedOnly::{dict_acceptingLongsShorts['acceptingPreferedOnly']}\n"
      f'{datetime.datetime.utcnow()}\n'
       f"{fn_epochIso('now_iso')}, {dict_acceptingLongsShorts['acceptingLong']}, {dict_acceptingLongsShorts['acceptingShort']}, {dict_acceptingLongsShorts['acceptingPreferedOnly']} accepting_longs-shorts_gate"
      )
