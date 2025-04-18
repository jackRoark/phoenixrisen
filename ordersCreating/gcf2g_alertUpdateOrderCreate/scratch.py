import json

payload_dict = {
    "docRefPath" : "orderDicts/240416_0002",
    "dict_new"   : {'side': 'short', 'coin': 'DOGEUSDT'}
}
payload_str     = json.dumps(payload_dict)
payload_encoded = payload_str.encode()


print(f'''
payload_dict type::{type(payload_dict)}
payload_sty::{payload_dict}
payload_str type::{type(payload_str)}
payload_sty::{payload_str}
payload_str type::{type(payload_encoded)}
payload_sty::{payload_encoded}
      
      
      ''')