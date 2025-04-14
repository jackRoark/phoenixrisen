from firebase_functions import https_fn
from firebase_functions.https_fn import CallableRequest

@https_fn.on_request()
def hello_world(req: CallableRequest) -> https_fn.Response:
    print("Cloud Function was triggered!")
    if req.data:
        print(f"Received payload: {req.data}")
    return https_fn.Response("Hello from Firebase!")

# this receives from main.py's cloud tasks