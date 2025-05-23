from google.cloud import firestore
db = firestore.Client()

ref_orderDicts = db.collection('orderDicts')

start_id = '250522_1240'
enddd_id = ''
show_len = True
start_doc_ref = ref_orderDicts.document(start_id)
enddd_doc_ref = ref_orderDicts.document(enddd_id)

# Query: all docs with ID > '250418_1230'
filtered_orderDicts = (
    ref_orderDicts
    .where(filter=firestore.FieldFilter('__name__', '>=', start_doc_ref))  # Lower bound - use filter keyword
)
if enddd_id:
    filtered_orderDicts = (
        filtered_orderDicts.where(filter=firestore.FieldFilter('__name__', '<=', enddd_doc_ref))  # Upper bound - use filter keyword
    )

# ok, NOW you can stream
filtered_orderDicts = filtered_orderDicts.order_by('__name__').stream()


counter = 1
for orderDict in filtered_orderDicts:
    # print(counter, orderDict.id)
    counter += 1
    # coin = orderDict.to_dict()['data']['coin']
    # # now gotta loop through data in this doc but let me see the dicts first
    # # print(orderDicts['data'])
    # print(coin)
    list_orders = orderDict.to_dict().get('data', [])
    coin_list   = []
    list_coinSideDict = []
    print(f'\n{orderDict.id} ---[{len(list_orders)}]----------------------vvvv{counter}')
    for orderDict in list_orders:
        print(f'{orderDict["side"]}::{orderDict["coin"]}')
