from deta import Deta
deta_key = 'b0n7uuyvvbm_z4QpgunMesciTceqAcyBX3eW47NwWVBK'
deta = Deta(deta_key)
db_errors       = deta.Base("db_errors")

thisJson_AND = {
                "jsonFromTV.stratName?not_contains": "revse", 
                "jsonFromTV.stratName?not_contains": "revse", 
                "jsonFromTV.stratName?not_contains": "revse", 
                "jsonFromTV.ticker?contains": "WOO", 

                }
thisJson_OR = [
                {"serverTimestamp?contains": "1220"}, 
                {"serverTimestamp?contains": "1218"}, 
                {"serverTimestamp?contains": "1216"}, 
                # {"signalID?contains": "1216"}, 
                # {"key?contains": "WOO"},
                # {"jsonFromTV.ticker?contains": "WOO"}
                
                ]

# pick one
response = db_errors.fetch(thisJson_OR, desc=True)
# response = db_errors.fetch(thisJson_OR, limit=4)

print('count:::', response.count)
print('last::::', response.last)

list_responseItems = response.items
counter = 1
for item in list_responseItems:
    # print(f'{counter}.) {item.get("serverTimestamp")} {item.get("comingFrom")}, {item.get("signalID")}')
    print(
            f'{counter}.) '
            f'{item.get("key")} '
            f'{item.get("comingFrom")}   '
            f'{item.get("signalID")}   '
            f'{item.get("errorMessage")}   '
            )
    counter += 1