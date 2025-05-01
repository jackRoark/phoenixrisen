from google.cloud import firestore

db = firestore.Client()

# Reference to the document
boolean_ref = db.collection('booleans').document('acceptingLongsShorts')

# Fetch the document
doc = boolean_ref.get()


dict_acceptingLongsShorts = db.collection('booleans').document('acceptingLongsShorts').get().to_dict()
print('dict_acceptingLongsShorts', dict_acceptingLongsShorts)

accepting_long = dict_acceptingLongsShorts.get("acceptingLong", False)  # Default to False if missing
accepting_short = dict_acceptingLongsShorts.get("acceptingShort", False)  # Default to False if missing

print(f"Accepting Longs: {accepting_long}")
print(f"Accepting Shorts: {accepting_short}")
