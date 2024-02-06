# D:\_\gitRepos\phoenixRisen>d:/_/gitRepos/phoenixRisen/venvs/venv_functions-framework/Scripts/python.exe d:/_/gitRepos/phoenixRisen/ordersCreating/gcf_aroonHTFs_forLocal/db_signals.py

from deta import Deta
deta_key = 'b0n7uuyvvbm_z4QpgunMesciTceqAcyBX3eW47NwWVBK'
deta = Deta(deta_key)
db_signals       = deta.Base("db_signals")

thisJson_AND = {
                # "jsonFromTV.stratName?not_contains": "revs", 
                # "jsonFromTV.thisTimeBarClose?contains": "24.01.03",
                # "jsonFromTV.ticker?contains"          : "GRT", 
                "jsonFromTV.ticker?contains": "GRT", 
                "signalID?contains"         : "_240103"

                }
thisJson_OR = [
                # {"serverTimestamp?contains": "240103_"}, 
                # {"key?contains": "240103_"}, fuckit: https://deta.space/docs/en/build/reference/deta-base/queries#querying-keys
                # {"signalID?contains": "_240123"},
                # {"signalID?contains": "_240124"},
                {"jsonFromTV.ticker?contains": "APT"}
                
                ]

# pick one
# response = db_signals.fetch(limit=50, desc=False) 
# response = db_signals.fetch(thisJson_OR, limit=4)

# response = db_signals.fetch(thisJson_AND, limit=50, desc=True)
response = db_signals.fetch(thisJson_OR , limit=1001, desc=True)

print('count:::', response.count)
print('last::::', response.last)

list_responseItems = response.items
counter = 1
for item in list_responseItems:
    # print(f'{counter}.) {item.get("serverTimestamp")} {item.get("comingFrom")}, {item.get("signalID")}')
    print(
            f'{counter}.) '
            f'{item.get("key")} '
            f'{item.get("jsonFromTV")}   '
            # f'{item["jsonFromTV"].get("close")}   '
            # f'{item["jsonFromTV"].get("stratName")}   '
            # f'{item["jsonFromTV"].get("thisTimeBarClose")}   '
            # f'{item["jsonFromTV"].get("ticker")}'
            )
    counter += 1