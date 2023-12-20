from deta import Deta
deta_key = 'b0n7uuyvvbm_z4QpgunMesciTceqAcyBX3eW47NwWVBK'
deta = Deta(deta_key)
db_ordersCreated = deta.Base("db_ordersCreated")

thisJson_AND = {
                "jsonFromTV.stratName?not_contains": "revse", 
                "jsonFromTV.stratName?not_contains": "revse", 
                "jsonFromTV.stratName?not_contains": "revse", 
                "jsonFromTV.ticker?contains": "WOO", 

                }
thisJson_OR = [
                {"serverTimestamp?contains": "asdf"}, 
                # {"key?contains": "WOO"},
                {"jsonFromTV.ticker?contains": "WOO"}
                
                ]

response = db_ordersCreated.fetch(desc=True) #, desc=True -->does't work
# response = db_ordersCreated.fetch(thisJson_OR, limit=4)

print('count:::', response.count)
print('last::::', response.last)

list_responseItems = response.items
counter = 1
for item in list_responseItems:
    # print(f'{counter}.) {item.get("serverTimestamp")} {item.get("comingFrom")}, {item.get("signalID")}')
    print(
            f'{counter}.) '
            f'{item.get("key")} '
            f'{item["aa_signalID"]}   '
            f'{item["jsonFromResponse"]["info"].get("orderID")}   '
            f'{item["aa_comingFrom"]}   '
            # f'{item["jsonFromTV"].get("stratName")}   '
            # f'{item["jsonFromTV"].get("thisTimeBarClose")}   '
            # f'{item["jsonFromTV"].get("ticker")}'
            )
    counter += 1