list_toSend = [
	{
		"coin": "PHEMEX:vox.P",
		"side": "long"
	},
	{
		"coin": "PHEMEX:flugt.P",
		"side": "long"
	},
	{
		"coin": "PHEMEX:kumvo.P",
		"side": "long"
	},
	{
		"coin": "PHEMEX:eeeeee.P",
		"side": "long"
	},
	{
		"coin": "PHEMEX:ddddddd.P",
		"side": "long"
	},
	{
		"coin": "PHEMEX:ffffff.P",
		"side": "long"
	},
	{
		"coin": "PHEMEX:btv.P",
		"side": "sjhort"
	},
	{
		"coin": "PHEMEX:777777.P",
		"side": "sjhort"
	},
	{
		"coin": "PHEMEX:8888.P",
		"side": "sjhort"
	},
	{
		"coin": "PHEMEX:999999999.P",
		"side": "sjhort"
	},
	{
		"coin": "PHEMEX:10c10c10.P",
		"side": "sjhort"
	},
	{
		"coin": "PHEMEX:12d12d12.P",
		"side": "sjhort"
	}
]

from google.cloud import firestore

db = firestore.Client()



doc_ref = db.collection('orderDicts').document('250118_1720')
this_ordersDict = doc_ref.get().to_dict()
list_ordersDict = this_ordersDict['data']
# print(list_ordersDict)

for orderDict in list_ordersDict:
    # for key, value in order.items():
    #     print(f'side:{value}, coin:{value}\n\n')
    tv_side = orderDict["side"]
    coin    = orderDict["coin"]
    # print(f'side::{tv_side}, coin::{coin}')
    print(f'side::{tv_side}, coin::{coin}')

# priceSell_tp = tv_close * 0.9500
# priceBuy_tp  = tv_close * 1.0500