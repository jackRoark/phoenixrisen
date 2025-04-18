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
