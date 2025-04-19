# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in gcf--place-order-loop
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$

import json 

def fn_placeOrderLoop(request):
    dict_data = json.loads(request.data.decode())
    list_toSend = dict_data.get('list_toSend')

    print(f"$$--placeOrderLoop::list_toSend::[{len(list_toSend)}]::{list_toSend}")

    return 'fn_placeOrderLoop returned'