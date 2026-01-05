# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$
# main.py in gcf--pSAR
# $$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$$



def fn_pSAR_openClose(request):
    # tradingview vars 
    jsonFromTV = request.get_json()   
    tv_orderAction  = jsonFromTV.get("order_action")
    tv_side         = jsonFromTV.get("side")  
    tv_close        = jsonFromTV.get("price_close", 0.0)
    tv_ticker       = jsonFromTV.get("ticker")  
    tv_timeBarClose = jsonFromTV.get("timeClose")  
    print('this print is INSIDE of fn_pSAR_openClose(request)')
    
    someSTring = (f"fn_pSAR_openClose(request) just runded receiving this request object::{jsonFromTV}\n" +
                  f"tv_close::{tv_close}"
                )
    return someSTring

print("this print is outside of fn_pSAR_openClose(request)")




{
    "order_action": "order_open",
    "side": "long",
    "price_close": 0.02852,
    "ticker": "4USDT.P",
    "timeClose": "2026.01.05 13:40:00"
}


{
    "order_action": "order_close",
    "side": "short",
    "ticker": "LYNUSDT.P",
    "timeClose": "2026.01.05 13:37:00"
}