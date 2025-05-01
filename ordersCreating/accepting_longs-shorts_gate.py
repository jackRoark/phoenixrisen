# set gate on main from home
from google.cloud import firestore
db = firestore.Client()
import datetime
# *****************
# # you have to RUN IT!!! after you repaace
# !!!!!!!!!!!!!!
b_acceptingLong  = True# *RUN IT!!! FUCK*********
b_acceptingShort = True# you have to RUN IT!!! after you repaace
b_accepting_preferedOnly = False
boolean_ref = db.collection('booleans').document('acceptingLongsShorts')
boolean_ref.set({'acceptingLong'        : b_acceptingLong, 
                 'acceptingShort'       : b_acceptingShort,
                 'acceptingPreferedOnly': b_accepting_preferedOnly
                 }, merge=True)

dict_acceptingLongsShorts = boolean_ref.get().to_dict()

print(f"acceptingLong::::::::::{dict_acceptingLongsShorts['acceptingLong'        ]}\n"
      f"acceptingShort:::::::::{dict_acceptingLongsShorts['acceptingShort'       ]}\n"
      f"acceptingPreferedOnly::{dict_acceptingLongsShorts['acceptingPreferedOnly']}\n"
      f'{datetime.datetime.now()}'
      f'{fn_epoch('now')}')
