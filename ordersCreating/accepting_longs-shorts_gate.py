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
b_acceptingLong          = False # *RUN IT!!! FUCK*********
b_acceptingShort         = False # RUN IT!!! you have to RUN IT!!! after you replace
b_accepting_preferedOnly = False #LOOK AT THE %
str_subAcct              = "vier" # eins zwei drei vier****************
int_percentOfAccount     = 3 # 3 is 3% and will be converted to 0.03
int_percentOfAccountPref = 6 # 6 is 6% and will be converted to 0.06
boolean_ref = db.collection('booleans').document('acceptingLongsShorts')
boolean_ref.set({'acceptingLong'                 : b_acceptingLong, 
                 'acceptingShort'                : b_acceptingShort,
                 'acceptingPreferedOnly'         : b_accepting_preferedOnly,
                 'acceptingSubAcct'              : str_subAcct,
                 'acceptingPercentOfAccount'     : int_percentOfAccount,
                 'acceptingPercentOfAccount_pref': int_percentOfAccountPref
                 }, merge=True)

dict_acceptingLongsShorts = boolean_ref.get().to_dict()

print(f"acceptingLong::::::::::{dict_acceptingLongsShorts['acceptingLong'        ]}\n"
      f"acceptingShort:::::::::{dict_acceptingLongsShorts['acceptingShort'       ]}\n"
      f"acceptingPreferedOnly::{dict_acceptingLongsShorts['acceptingPreferedOnly']}\n"
      f"acceptingSubAcct::::::::::::::::{dict_acceptingLongsShorts['acceptingSubAcct']}\n"
      f"acceptingPercentOfAccount:::::::{dict_acceptingLongsShorts['acceptingPercentOfAccount']}\n"
      f"acceptingPercentOfAccount_pref::{dict_acceptingLongsShorts['acceptingPercentOfAccount_pref']}\n"
      f'{datetime.datetime.utcnow()}\n'
       f"{fn_epochIso('now_iso')}, {dict_acceptingLongsShorts['acceptingLong']}, \
{dict_acceptingLongsShorts['acceptingShort']}, \
{dict_acceptingLongsShorts['acceptingPreferedOnly']}, \
{dict_acceptingLongsShorts['acceptingSubAcct']}, \
{dict_acceptingLongsShorts['acceptingPercentOfAccount']}, \
{dict_acceptingLongsShorts['acceptingPercentOfAccount_pref']}, \
accepting_longs-shorts_gate"
      )
