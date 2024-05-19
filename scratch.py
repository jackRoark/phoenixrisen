dict_editOrder = {
    "info": {
        "bizError": "0",
        "orderID": "",
        "clOrdID": "",
        "symbol": "UNSPECIFIED",
        "side": "None",
        "actionTimeNs": "0",
        "transactTimeNs": "0",
        "orderType": "UNSPECIFIED",
        "priceRp": "",
        "orderQtyRq": "",
        "displayQtyRq": "",
        "timeInForce": "UNSPECIFIED",
        "closedPnlRv": "",
        "closedSizeRq": "",
        "cumQtyRq": "",
        "cumValueRv": "",
        "leavesQtyRq": "",
        "leavesValueRv": "",
        "stopDirection": "UNSPECIFIED",
        "stopPxRp": "",
        "trigger": "UNSPECIFIED",
        "pegOffsetValueRp": "",
        "pegOffsetProportionRr": "",
        "execStatus": "Init",
        "pegPriceType": "UNSPECIFIED",
        "ordStatus": "Created",
        "execInst": "None",
        "takeProfitRp": "",
        "stopLossRp": "",
        "slPxRp": "",
        "tpPxRp": ""
    },

    
}

print(dict_editOrder['info'].get('bizError'))