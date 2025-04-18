import json


# from dict to bytes for sending------------------------------------------------
payload_dict = {
    "docRefPath" : "orderDicts/240416_0002",
    "dict_new"   : {'side': 'short', 'coin': 'DOGEUSDT'}
}
payload_str     = json.dumps(payload_dict)
payload_encoded = payload_str.encode()

payload_dictStrEncoded = json.dumps(payload_dict).encode()

print(f'''
payload_dict type::{type(payload_dict)}
payload_dict::{payload_dict}
payload_str type::{type(payload_str)}
payload_str::{payload_str}
payload_encoded type::{type(payload_encoded)}
payload_encoded::{payload_encoded}

payload_dictStrEncoded type::{type(payload_dictStrEncoded)}
payload_dictStrEncoded::{payload_dictStrEncoded}
''')

# from bytes to dict------------------------------------------------------------
payload_bytes = b'{"docRefPath": "orderDicts/240416_0002", "dict_new": "{\'side\': short, \'coin\': DOGEUSDT}"}'
payload_str = payload_bytes.decode()
payload_dict = json.loads(payload_str)
payload_bytesStrDict = json.loads(payload_bytes.decode())

print(f'''
payload_bytes type::{type(payload_bytes)}
payload_bytes::{payload_bytes}
payload_str type::{type(payload_str)}
payload_str::{payload_str}
payload_dict type::{type(payload_dict)}
payload_dict::{payload_dict}

payload_bytesStrDict type::{type(payload_bytesStrDict)}
payload_bytesStrDict::{payload_bytesStrDict}
''')
print(json.loads(payload_bytes.decode())['docRefPath'])


dict_new      = {'side': 'tv_side', 'coin': 'symbol_phemex'}
print(type(dict_new))
