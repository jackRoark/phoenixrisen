import json

def fn_test_cross21200(request):
    jsonFromTV = request.get_json()
#     jsonFromTV = {
#     "bandUpper": "0.455",
#     "close"    : "0.372",
#     "bandLower": str(1235),
#     "thisTimeBarClose": "2024.06.22 20:31:00",
#     "ticker": "100SLPUSDPERP",
#     "m_sr": "passedShort-sr"
# }

    # tv_ticker     = jsonFromTV.get("ticker")  
    # coin          = tv_ticker.replace("USDPERP", "")
    # tv_bandUpper  = jsonFromTV.get("bandUpper")
    # tv_bandLower  = jsonFromTV.get("bandLower") 
    # close         = str(jsonFromTV.get("close"))
    # close2 = str(close)
    # tv_cross21200 = jsonFromTV.get("cross21200")
    # thisTimeBarClose = jsonFromTV.get("thisTimeBarClose")
    
    dict_jsonFromTV = json.dumps(jsonFromTV, indent=4, sort_keys=False)

    # test = type(tv_bandUpper)

    # tv_cross21200_mitQuotes  = "True" 
    # tv_cross21200_ohneQuotes = True


    # tv_cross21200       = bool(jsonFromTV.get("thisCross21200"))
    tv_timeBarCloseUnix = int(jsonFromTV.get("thisTimeBarCloseUnix"))
    tv_ticker2           = jsonFromTV.get("ticker")

    tv_cross21200       = True if jsonFromTV.get("thisCross21200") ==  'true' else False

    dict_test = {
                "tv_cross21200": tv_cross21200, 
                "tv_timeBarCloseUnix": tv_timeBarCloseUnix,
                "tv_ticker2": tv_ticker2
                }

    # return dict_jsonFromTV #works too
    # return tv_cross21200 #works too
    # return jsonFromTV #works too
    return str(tv_cross21200)

# print(fn_orderCreate_response("asfd"))

# truePlain  = True  
# trueQuote  = 'true'  
# falsePlain = False 
# falseQuote = 'False'  

# print("truePlain ", bool(truePlain) )
# print("trueQuote ", bool(trueQuote) )
# print("falsePlain", bool(falsePlain))
# print("falseQuote", bool(falseQuote))