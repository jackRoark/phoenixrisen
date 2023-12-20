from deta import Deta
deta_key = 'b0n7uuyvvbm_z4QpgunMesciTceqAcyBX3eW47NwWVBK'
deta = Deta(deta_key)
db_signals       = deta.Base("db_signals")
db_ordersCreated = deta.Base("db_ordersCreated")
db_errors        = deta.Base("db_errors")


thisQuery = {
   "query": [
#         # // separate objects in the list are ORed
#         # // query evaluates to list all users whose hometown is Berlin 
#        # and is active OR all users who age less than 40
#         # {"user.hometown": "Berlin", "user.active": true},
#         # {"user.age?lt": 40}
        {"serverTimestamp": "231216_0855_11_602059_utc"},
#         # ,     
        # {"serverTimestamp?contains": "231216"}
   ],
   "limit": 5
#    ,
#    "last": "afsefasd" #// last key if applicable, 
# sort	No	string	sort order based on item keys, asc or desc, default ‘asc’
}
thisJson_AND = {
                # "serverTimestamp?contains": "asdf",
                # "comingFrom": "first_oc_EntrySLm_long_ERROR",
                "signalID?contains": "WOO" #case sensitive
                # "signalID?not_contains": "WOO", 
                # "signalID?gt": "WOO_231216-0330_f"
                # "signalID?gt": "WOO_231216"
                }
thisJson_OR = [
                {"serverTimestamp?contains": "asdf"}, 
                # {"key?contains": "WOO"},
                {"jsonFromTV.ticker?contains": "WOO"}
                
                ]

# https://deta.space/docs/en/build/reference/sdk/base#fetch
# response = db_errors.fetch({"serverTimestamp?contains": "231216"})
# response = db_errors.fetch() #all
# response = db_errors.fetch(thisQuery) #didn't work
# response = db_errors.fetch(thisJson_AND, limit=5) 
response = db_signals.fetch(thisJson_OR, limit=4)

print('count:::', response.count)
print('last::::', response.last)
# print(response.items)
list_responseItems = response.items
counter = 1
for item in list_responseItems:
    # print(f'{counter}.) {item.get("serverTimestamp")} {item.get("comingFrom")}, {item.get("signalID")}')
    print(f'{counter}.) {item.get("key")} {item.get("serverTimestamp")} {item.get("comingFrom")}, {item["jsonFromTV"].get("ticker")}')
    counter += 1