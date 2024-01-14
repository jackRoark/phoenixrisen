from deta import Deta
deta_key = 'b0n7uuyvvbm_z4QpgunMesciTceqAcyBX3eW47NwWVBK'
deta = Deta(deta_key)
db_ordersCreated = deta.Base("db_ordersCreated")

thisJson_AND = {
                # "jsonFromResponse.stratName?not_contains": "revse", 
                "aa_signalID?contains": "2fasdfasd401",


                }
thisJson_OR = [
                {"aa_spacetimeUTC?contains": "asdf"}, 
                # {"key?contains": "WOO"}
                # {"jsonFromResponse.ticker?contains": "WOO"}
                
                ]

# pick one
response = db_ordersCreated.fetch(desc=True, limit=20) 
# response = db_ordersCreated.fetch(desc=True, limit=400)
# response = db_ordersCreated.fetch(thisJson_AND, limit=50, desc=False)

# https://deta.space/docs/en/build/reference/sdk/base#fetch
print('count:::', response.count)
print('last::::', response.last) # for pagination
print('items::::', response.items)

list_responseItems = response.items
counter = 1
for item in list_responseItems:
    # print(f'{counter}.) {item.get("serverTimestamp")} {item.get("comingFrom")}, {item.get("signalID")}')
    print(
            f'{counter}.) '
            f'{item.get("key")} '
            f'{item.get("aa_comingFrom")}   '
            f'{item.get("aa_signalID")}   '
            # f'{item.get("jsonFromResponse")}   '
            f'{item["jsonFromResponse"].get("clientOrderId")}   '
            f'{item["jsonFromResponse"].get("id")}   '
            # f'{item["jsonFromTV"].get("stratName")}   '
            # f'{item["jsonFromTV"].get("thisTimeBarClose")}   '
            # f'{item["jsonFromTV"].get("ticker")}'
            )
    counter += 1