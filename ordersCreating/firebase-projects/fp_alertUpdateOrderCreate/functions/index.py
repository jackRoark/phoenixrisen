################################################################################
# this receives from main.py's cloud tasks in:
# ordersCreating\gcf2g_alertUpdateOrderCreate\main.py
# this is imported into:
# ordersCreating\firebase-projects\fp_alertUpdateOrderCreate\functions\main.py
# deploy like this:
# firebase deploy --only functions:hello_world
# from:
# (venv) D:\_\gitRepos\phoenixRisen\ordersCreating\firebase-projects\\fp_alertUpdateOrderCreate>
################################################################################
from firebase_functions import https_fn
from firebase_functions.https_fn import CallableRequest
import json

@https_fn.on_request()
def hello_world(req: CallableRequest) -> https_fn.Response:
    print("Cloud Function was triggered!")
    if req.data:
        # print(f"Received payload BYTES:: {req.data}")
        # print(f"Received payload STR:: {req.data.decode()}")
        # print(f"Received payload DICT, docRefPath only:: {json.loads(req.data.decode())['docRefPath']}")
        print(f"Received payload DICT,:: {json.loads(req.data.decode())}")
        print(f"this is::fp_alertUpdateOrderCreate\\functions\index.py")
    else:
        print("where data, ser")
    return https_fn.Response("Hello from Firebase!::fp_alertUpdateOrderCreate\functions\index.py")
{'docRefPath': 'orderDictsP/240622_2031p', 'dict_new': {'side': 'long', 'coin': 'TLMUSDT'}, 'destination': 'preferedqueue--append-either'}
{'list_toSend': [{'side': 'long', 'coin': 'TLMUSDT'}], 'destination': 'preferedqueue--place-order-loop'}
{'docRefPath': 'orderDicts/240622_2031', 'dict_new': {'side': 'long', 'coin': 'DOTUSDT'}, 'destination': 'primaryqueue--append-either'}
