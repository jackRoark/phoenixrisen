from google.cloud import firestore
db = firestore.Client()


prefered_ref = db.collection('preferedAvoid').document('prefered2')
avoid_ref    = db.collection('preferedAvoid').document('avoid2')

coin1 = 'inj'
coin2 = 'toot'
coin3 = 'flip' 
prefered_ref.set({'coin': firestore.ArrayUnion([coin1])}, merge=True)
avoid_ref.set(coin3, merge=True)

dict_prefered = prefered_ref.get().to_dict()
print(dict_prefered)
