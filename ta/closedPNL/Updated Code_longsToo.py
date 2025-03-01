from datetime import datetime

# Simulated API response data (first JSON - trades)
api_trades_response = [
    {
        "info": {
            "createdAt": "1740604848333",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "1",
            "tradeType": "1",
            "execQtyRq": "87.4",
            "execPriceRp": "1.1308",
            "side": "2",
            "orderQtyRq": "87.4",
            "priceRp": "1.0996",
            "execValueRv": "98.83192",
            "feeRateRr": "0.0006",
            "execFeeRv": "0.05929915",
            "ordType": "1",
            "execId": "7a5ed83",
            "execStatus": "7",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "7a5ed83",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740604848333,
        "datetime": "2025-02-26T21:20:48.333Z",
        "order": None,
        "type": "market",
        "side": "sell",
        "takerOrMaker": None,
        "price": 1.1308,
        "amount": 87.4,
        "cost": 98.83192,
        "fee": {
            "cost": 0.05929915,
            "rate": 0.0006,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.05929915,
                "rate": 0.0006,
                "currency": "USDT"
            }
        ]
    },
    {
        "info": {
            "createdAt": "1740604870172",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "1",
            "tradeType": "1",
            "execQtyRq": "87.4",
            "execPriceRp": "1.1374",
            "side": "1",
            "orderQtyRq": "87.4",
            "priceRp": "1.4217",
            "execValueRv": "99.40876",
            "feeRateRr": "0.0006",
            "execFeeRv": "0.05964526",
            "ordType": "3",
            "execId": "d8bf020",
            "execStatus": "7",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "d8bf020",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740604870172,
        "datetime": "2025-02-26T21:21:10.172Z",
        "order": None,
        "type": None,
        "side": "buy",
        "takerOrMaker": None,
        "price": 1.1374,
        "amount": 87.4,
        "cost": 99.40876,
        "fee": {
            "cost": 0.05964526,
            "rate": 0.0006,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.05964526,
                "rate": 0.0006,
                "currency": "USDT"
            }
        ]
    },
    {
        "info": {
            "createdAt": "1740604877308",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "1",
            "tradeType": "1",
            "execQtyRq": "84.1",
            "execPriceRp": "1.1373",
            "side": "2",
            "orderQtyRq": "84.1",
            "priceRp": "1.1053",
            "execValueRv": "95.64693",
            "feeRateRr": "0.0006",
            "execFeeRv": "0.05738816",
            "ordType": "1",
            "execId": "f2424db",
            "execStatus": "7",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "f2424db",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740604877308,
        "datetime": "2025-02-26T21:21:17.308Z",
        "order": None,
        "type": "market",
        "side": "sell",
        "takerOrMaker": None,
        "price": 1.1373,
        "amount": 84.1,
        "cost": 95.64693,
        "fee": {
            "cost": 0.05738816,
            "rate": 0.0006,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.05738816,
                "rate": 0.0006,
                "currency": "USDT"
            }
        ]
    },
    {
        "info": {
            "createdAt": "1740604919136",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "3",
            "tradeType": "1",
            "execQtyRq": "84.1",
            "execPriceRp": "1.1356",
            "side": "1",
            "orderQtyRq": "84.1",
            "priceRp": "1.1356",
            "execValueRv": "95.50396",
            "feeRateRr": "0.0001",
            "execFeeRv": "0.0095504",
            "ordType": "2",
            "execId": "203fbeb",
            "execStatus": "6",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "203fbeb",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740604919136,
        "datetime": "2025-02-26T21:21:59.136Z",
        "order": None,
        "type": "limit",
        "side": "buy",
        "takerOrMaker": None,
        "price": 1.1356,
        "amount": 84.1,
        "cost": 95.50396,
        "fee": {
            "cost": 0.0095504,
            "rate": 0.0001,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.0095504,
                "rate": 0.0001,
                "currency": "USDT"
            }
        ]
    },
    {
        "info": {
            "createdAt": "1740606631209",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "1",
            "tradeType": "1",
            "execQtyRq": "92.4",
            "execPriceRp": "1.1294",
            "side": "2",
            "orderQtyRq": "92.4",
            "priceRp": "1.0962",
            "execValueRv": "104.35656",
            "feeRateRr": "0.0006",
            "execFeeRv": "0.06261394",
            "ordType": "1",
            "execId": "70f2183",
            "execStatus": "7",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "70f2183",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740606631209,
        "datetime": "2025-02-26T21:50:31.209Z",
        "order": None,
        "type": "market",
        "side": "sell",
        "takerOrMaker": None,
        "price": 1.1294,
        "amount": 92.4,
        "cost": 104.35656,
        "fee": {
            "cost": 0.06261394,
            "rate": 0.0006,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.06261394,
                "rate": 0.0006,
                "currency": "USDT"
            }
        ]
    },
    {
        "info": {
            "createdAt": "1740606632208",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "1",
            "tradeType": "1",
            "execQtyRq": "14.8",
            "execPriceRp": "1.1293",
            "side": "2",
            "orderQtyRq": "92.4",
            "priceRp": "1.0967",
            "execValueRv": "16.71364",
            "feeRateRr": "0.0006",
            "execFeeRv": "0.01002818",
            "ordType": "1",
            "execId": "1422a91",
            "execStatus": "7",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "1422a91",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740606632208,
        "datetime": "2025-02-26T21:50:32.208Z",
        "order": None,
        "type": "market",
        "side": "sell",
        "takerOrMaker": None,
        "price": 1.1293,
        "amount": 14.8,
        "cost": 16.71364,
        "fee": {
            "cost": 0.01002818,
            "rate": 0.0006,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.01002818,
                "rate": 0.0006,
                "currency": "USDT"
            }
        ]
    },
    {
        "info": {
            "createdAt": "1740606632208",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "1",
            "tradeType": "1",
            "execQtyRq": "77.6",
            "execPriceRp": "1.1294",
            "side": "2",
            "orderQtyRq": "92.4",
            "priceRp": "1.0967",
            "execValueRv": "87.64144",
            "feeRateRr": "0.0006",
            "execFeeRv": "0.05258486",
            "ordType": "1",
            "execId": "168b682",
            "execStatus": "7",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "168b682",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740606632208,
        "datetime": "2025-02-26T21:50:32.208Z",
        "order": None,
        "type": "market",
        "side": "sell",
        "takerOrMaker": None,
        "price": 1.1294,
        "amount": 77.6,
        "cost": 87.64144,
        "fee": {
            "cost": 0.05258486,
            "rate": 0.0006,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.05258486,
                "rate": 0.0006,
                "currency": "USDT"
            }
        ]
    },
    {
        "info": {
            "createdAt": "1740607165233",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "1",
            "tradeType": "1",
            "execQtyRq": "14.8",
            "execPriceRp": "1.1474",
            "side": "1",
            "orderQtyRq": "184.8",
            "priceRp": "1.4341",
            "execValueRv": "16.98152",
            "feeRateRr": "0.0006",
            "execFeeRv": "0.01018891",
            "ordType": "3",
            "execId": "393d308",
            "execStatus": "7",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "393d308",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740607165233,
        "datetime": "2025-02-26T21:59:25.233Z",
        "order": None,
        "type": None,
        "side": "buy",
        "takerOrMaker": None,
        "price": 1.1474,
        "amount": 14.8,
        "cost": 16.98152,
        "fee": {
            "cost": 0.01018891,
            "rate": 0.0006,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.01018891,
                "rate": 0.0006,
                "currency": "USDT"
            }
        ]
    },
    {
        "info": {
            "createdAt": "1740607165233",
            "symbol": "OPUSDT",
            "currency": "USDT",
            "action": "1",
            "tradeType": "1",
            "execQtyRq": "170",
            "execPriceRp": "1.1473",
            "side": "1",
            "orderQtyRq": "184.8",
            "priceRp": "1.4341",
            "execValueRv": "195.041",
            "feeRateRr": "0.0006",
            "execFeeRv": "0.1170246",
            "ordType": "3",
            "execId": "3c16a81",
            "execStatus": "7",
            "posSide": "2",
            "ptFeeRv": "0",
            "ptPriceRp": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0"
        },
        "id": "3c16a81",
        "symbol": "OP/USDT:USDT",
        "timestamp": 1740607165233,
        "datetime": "2025-02-26T21:59:25.233Z",
        "order": None,
        "type": None,
        "side": "buy",
        "takerOrMaker": None,
        "price": 1.1473,
        "amount": 170.0,
        "cost": 195.041,
        "fee": {
            "cost": 0.1170246,
            "rate": 0.0006,
            "currency": "USDT"
        },
        "fees": [
            {
                "cost": 0.1170246,
                "rate": 0.0006,
                "currency": "USDT"
            }
        ]
    }
]

# Simulated API response data (second JSON - orders)
api_orders_response = [
    {
        "info": {
            "createdAt": "1740604848328",
            "symbol": "OPUSDT",
            "orderQtyRq": "87.4",
            "displayQtyRq": "0",
            "side": "2",
            "posSide": "2",
            "priceRp": "1.0996",
            "execQtyRq": "87.4",
            "leavesQtyRq": "0",
            "execPriceRp": "1.1308",
            "orderValueRv": "98.83192",
            "leavesValueRv": "0",
            "cumValueRv": "98.83192",
            "stopDirection": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0",
            "stopPxRp": "0",
            "trigger": "0",
            "actionBy": "1",
            "execFeeRv": "0.05929915",
            "ordType": "1",
            "ordStatus": "7",
            "clOrdId": "Se OP_250226-2120_five_counterTxt_1740604839.220897",
            "orderId": "174026f6-7b69-40bb-851e-42594dd44c66",
            "execStatus": "7",
            "bizError": "0",
            "totalPnlRv": None,
            "avgTransactPriceRp": None,
            "orderDetailsVos": None,
            "tradeType": "1",
            "updatedAt": "1740604848333"
        },
        "id": "174026f6-7b69-40bb-851e-42594dd44c66",
        "clientOrderId": "Se OP_250226-2120_five_counterTxt_1740604839.220897",
        "datetime": "2025-02-26T21:20:48.328Z",
        "timestamp": 1740604848328,
        "lastTradeTimestamp": None,
        "symbol": "OP/USDT:USDT",
        "type": None,
        "timeInForce": None,
        "postOnly": False,
        "reduceOnly": None,
        "side": "sell",
        "price": 1.0996,
        "stopPrice": None,
        "triggerPrice": None,
        "takeProfitPrice": None,
        "stopLossPrice": None,
        "amount": 87.4,
        "filled": 87.4,
        "remaining": 0.0,
        "cost": 98.83192,
        "average": 1.1308,
        "status": "closed",
        "fee": None,
        "trades": [],
        "fees": [],
        "lastUpdateTimestamp": None
    },
    {
        "info": {
            "createdAt": "1740604870164",
            "symbol": "OPUSDT",
            "orderQtyRq": "87.4",
            "displayQtyRq": "0",
            "side": "1",
            "posSide": "2",
            "priceRp": "1.4217",
            "execQtyRq": "87.4",
            "leavesQtyRq": "0",
            "execPriceRp": "1.1374",
            "orderValueRv": "99.40876",
            "leavesValueRv": "0",
            "cumValueRv": "99.40876",
            "stopDirection": "1",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0",
            "stopPxRp": "1.1365",
            "trigger": "1",
            "actionBy": "4",
            "execFeeRv": "0.05964526",
            "ordType": "3",
            "ordStatus": "7",
            "clOrdId": "46470010003_OPUSDT_2_SL",
            "orderId": "2973859c-b32a-44ab-939c-a0f54bc5266e",
            "execStatus": "7",
            "bizError": "0",
            "totalPnlRv": None,
            "avgTransactPriceRp": None,
            "orderDetailsVos": None,
            "tradeType": "1",
            "updatedAt": "1740604870172"
        },
        "id": "2973859c-b32a-44ab-939c-a0f54bc5266e",
        "clientOrderId": "46470010003_OPUSDT_2_SL",
        "datetime": "2025-02-26T21:21:10.164Z",
        "timestamp": 1740604870164,
        "lastTradeTimestamp": None,
        "symbol": "OP/USDT:USDT",
        "type": None,
        "timeInForce": None,
        "postOnly": False,
        "reduceOnly": None,
        "side": "buy",
        "price": 1.4217,
        "stopPrice": 1.1365,
        "triggerPrice": 1.1365,
        "takeProfitPrice": None,
        "stopLossPrice": None,
        "amount": 87.4,
        "filled": 87.4,
        "remaining": 0.0,
        "cost": 99.40876,
        "average": 1.1374,
        "status": "closed",
        "fee": None,
        "trades": [],
        "fees": [],
        "lastUpdateTimestamp": None
    },
    {
        "info": {
            "createdAt": "1740604877304",
            "symbol": "OPUSDT",
            "orderQtyRq": "84.1",
            "displayQtyRq": "0",
            "side": "2",
            "posSide": "2",
            "priceRp": "1.1053",
            "execQtyRq": "84.1",
            "leavesQtyRq": "0",
            "execPriceRp": "1.1373",
            "orderValueRv": "95.64693",
            "leavesValueRv": "0",
            "cumValueRv": "95.64693",
            "stopDirection": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0",
            "stopPxRp": "0",
            "trigger": "0",
            "actionBy": "1",
            "execFeeRv": "0.05738816",
            "ordType": "1",
            "ordStatus": "7",
            "clOrdId": "Se OP_250226-2120_five_counterTxt_1740604867.126145",
            "orderId": "519f7f71-0c8e-4ecd-8a18-beaf574909be",
            "execStatus": "7",
            "bizError": "0",
            "totalPnlRv": None,
            "avgTransactPriceRp": None,
            "orderDetailsVos": None,
            "tradeType": "1",
            "updatedAt": "1740604877308"
        },
        "id": "519f7f71-0c8e-4ecd-8a18-beaf574909be",
        "clientOrderId": "Se OP_250226-2120_five_counterTxt_1740604867.126145",
        "datetime": "2025-02-26T21:21:17.304Z",
        "timestamp": 1740604877304,
        "lastTradeTimestamp": None,
        "symbol": "OP/USDT:USDT",
        "type": None,
        "timeInForce": None,
        "postOnly": False,
        "reduceOnly": None,
        "side": "sell",
        "price": 1.1053,
        "stopPrice": None,
        "triggerPrice": None,
        "takeProfitPrice": None,
        "stopLossPrice": None,
        "amount": 84.1,
        "filled": 84.1,
        "remaining": 0.0,
        "cost": 95.64693,
        "average": 1.1373,
        "status": "closed",
        "fee": None,
        "trades": [],
        "fees": [],
        "lastUpdateTimestamp": None
    },
    {
        "info": {
            "createdAt": "1740604891924",
            "symbol": "OPUSDT",
            "orderQtyRq": "84.1",
            "displayQtyRq": "0",
            "side": "1",
            "posSide": "2",
            "priceRp": "1.1356",
            "execQtyRq": "84.1",
            "leavesQtyRq": "0",
            "execPriceRp": "1.1356",
            "orderValueRv": "95.50396",
            "leavesValueRv": "0",
            "cumValueRv": "95.50396",
            "stopDirection": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0",
            "stopPxRp": "0",
            "trigger": "3",
            "actionBy": "0",
            "execFeeRv": "0.0095504",
            "ordType": "2",
            "ordStatus": "7",
            "clOrdId": "St OP_250226-2120_five_counterTxt_1740604867.126145",
            "orderId": "d03d83ba-331d-4954-98b7-653eb3cef3de",
            "execStatus": "6",
            "bizError": "0",
            "totalPnlRv": None,
            "avgTransactPriceRp": None,
            "orderDetailsVos": None,
            "tradeType": "1",
            "updatedAt": "1740604919136"
        },
        "id": "d03d83ba-331d-4954-98b7-653eb3cef3de",
        "clientOrderId": "St OP_250226-2120_five_counterTxt_1740604867.126145",
        "datetime": "2025-02-26T21:21:31.924Z",
        "timestamp": 1740604891924,
        "lastTradeTimestamp": None,
        "symbol": "OP/USDT:USDT",
        "type": None,
        "timeInForce": None,
        "postOnly": False,
        "reduceOnly": None,
        "side": "buy",
        "price": 1.1356,
        "stopPrice": None,
        "triggerPrice": None,
        "takeProfitPrice": None,
        "stopLossPrice": None,
        "amount": 84.1,
        "filled": 84.1,
        "remaining": 0.0,
        "cost": 95.50396,
        "average": 1.1356,
        "status": "closed",
        "fee": None,
        "trades": [],
        "fees": [],
        "lastUpdateTimestamp": None
    },
    {
        "info": {
            "createdAt": "1740606631202",
            "symbol": "OPUSDT",
            "orderQtyRq": "92.4",
            "displayQtyRq": "0",
            "side": "2",
            "posSide": "2",
            "priceRp": "1.0962",
            "execQtyRq": "92.4",
            "leavesQtyRq": "0",
            "execPriceRp": "1.1294",
            "orderValueRv": "104.35656",
            "leavesValueRv": "0",
            "cumValueRv": "104.35656",
            "stopDirection": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0",
            "stopPxRp": "0",
            "trigger": "0",
            "actionBy": "1",
            "execFeeRv": "0.06261394",
            "ordType": "1",
            "ordStatus": "7",
            "clOrdId": "Se OP_250226-2150_five_counterTxt_1740606622.532903",
            "orderId": "1df3bb13-a63e-4d6d-ac33-5dbfc83bae30",
            "execStatus": "7",
            "bizError": "0",
            "totalPnlRv": None,
            "avgTransactPriceRp": None,
            "orderDetailsVos": None,
            "tradeType": "1",
            "updatedAt": "1740606631209"
        },
        "id": "1df3bb13-a63e-4d6d-ac33-5dbfc83bae30",
        "clientOrderId": "Se OP_250226-2150_five_counterTxt_1740606622.532903",
        "datetime": "2025-02-26T21:50:31.202Z",
        "timestamp": 1740606631202,
        "lastTradeTimestamp": None,
        "symbol": "OP/USDT:USDT",
        "type": None,
        "timeInForce": None,
        "postOnly": False,
        "reduceOnly": None,
        "side": "sell",
        "price": 1.0962,
        "stopPrice": None,
        "triggerPrice": None,
        "takeProfitPrice": None,
        "stopLossPrice": None,
        "amount": 92.4,
        "filled": 92.4,
        "remaining": 0.0,
        "cost": 104.35656,
        "average": 1.1294,
        "status": "closed",
        "fee": None,
        "trades": [],
        "fees": [],
        "lastUpdateTimestamp": None
    },
    {
        "info": {
            "createdAt": "1740606632202",
            "symbol": "OPUSDT",
            "orderQtyRq": "92.4",
            "displayQtyRq": "0",
            "side": "2",
            "posSide": "2",
            "priceRp": "1.0967",
            "execQtyRq": "92.4",
            "leavesQtyRq": "0",
            "execPriceRp": "1.1293",
            "orderValueRv": "104.35508",
            "leavesValueRv": "0",
            "cumValueRv": "104.35508",
            "stopDirection": "0",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0",
            "stopPxRp": "0",
            "trigger": "0",
            "actionBy": "1",
            "execFeeRv": "0.01002818",
            "ordType": "1",
            "ordStatus": "7",
            "clOrdId": "Se OP_250226-2150_five_counterTxt_1740606621.844233",
            "orderId": "06ee5a7c-6aa7-4dd3-b955-4150625b5137",
            "execStatus": "7",
            "bizError": "0",
            "totalPnlRv": None,
            "avgTransactPriceRp": None,
            "orderDetailsVos": None,
            "tradeType": "1",
            "updatedAt": "1740606632208"
        },
        "id": "06ee5a7c-6aa7-4dd3-b955-4150625b5137",
        "clientOrderId": "Se OP_250226-2150_five_counterTxt_1740606621.844233",
        "datetime": "2025-02-26T21:50:32.202Z",
        "timestamp": 1740606632202,
        "lastTradeTimestamp": None,
        "symbol": "OP/USDT:USDT",
        "type": None,
        "timeInForce": None,
        "postOnly": False,
        "reduceOnly": None,
        "side": "sell",
        "price": 1.0967,
        "stopPrice": None,
        "triggerPrice": None,
        "takeProfitPrice": None,
        "stopLossPrice": None,
        "amount": 92.4,
        "filled": 92.4,
        "remaining": 0.0,
        "cost": 104.35508,
        "average": 1.1293839826839827,
        "status": "closed",
        "fee": None,
        "trades": [],
        "fees": [],
        "lastUpdateTimestamp": None
    },
    {
        "info": {
            "createdAt": "1740607165226",
            "symbol": "OPUSDT",
            "orderQtyRq": "184.8",
            "displayQtyRq": "0",
            "side": "1",
            "posSide": "2",
            "priceRp": "1.4341",
            "execQtyRq": "184.8",
            "leavesQtyRq": "0",
            "execPriceRp": "1.1474",
            "orderValueRv": "212.02252",
            "leavesValueRv": "0",
            "cumValueRv": "212.02252",
            "stopDirection": "1",
            "pegPriceType": "0",
            "pegOffsetValueRp": "0",
            "stopPxRp": "1.1463",
            "trigger": "1",
            "actionBy": "4",
            "execFeeRv": "0.01018891",
            "ordType": "3",
            "ordStatus": "7",
            "clOrdId": "46470010003_OPUSDT_2_SL",
            "orderId": "b8bf8138-ff2c-4782-b1fa-9987570eff20",
            "execStatus": "7",
            "bizError": "0",
            "totalPnlRv": None,
            "avgTransactPriceRp": None,
            "orderDetailsVos": None,
            "tradeType": "1",
            "updatedAt": "1740607165233"
        },
        "id": "b8bf8138-ff2c-4782-b1fa-9987570eff20",
        "clientOrderId": "46470010003_OPUSDT_2_SL",
        "datetime": "2025-02-26T21:59:25.226Z",
        "timestamp": 1740607165226,
        "lastTradeTimestamp": None,
        "symbol": "OP/USDT:USDT",
        "type": None,
        "timeInForce": None,
        "postOnly": False,
        "reduceOnly": None,
        "side": "buy",
        "price": 1.4341,
        "stopPrice": 1.1463,
        "triggerPrice": 1.1463,
        "takeProfitPrice": None,
        "stopLossPrice": None,
        "amount": 184.8,
        "filled": 184.8,
        "remaining": 0.0,
        "cost": 212.02252,
        "average": 1.1473080086580087,
        "status": "closed",
        "fee": None,
        "trades": [],
        "fees": [],
        "lastUpdateTimestamp": None
    }
]

# Process orders
symbol = 'OP/USDT:USDT'
sorted_orders = sorted(api_orders_response, key=lambda x: x['timestamp'])

current_open_qty = 0
position_opens = []
position_closes = []
position_count = 0
results = []
position_type = None

print("\nProcessing OP orders:")
for order in sorted_orders:
    qty = float(order['filled'])
    ord_type = order['info'].get('ordType', '')
    side = order['side']
    timestamp = order['timestamp']
    action = ""

    # Determine position type if not set
    if position_type is None and ord_type == '1':
        if side == 'sell':
            position_type = 'Short'
        elif side == 'buy':
            position_type = 'Long'
        if position_type:
            if current_open_qty == 0:
                action = "Created new position"
                position_count += 1
            else:
                action = "Added to existing position"
            position_opens.append(order)
            current_open_qty += qty
            status = "Open"
    elif position_type == 'Short':
        if side == 'sell' and ord_type == '1':  # Open Short
            if current_open_qty == 0:
                action = "Created new position"
                position_count += 1
            else:
                action = "Added to existing position"
            position_opens.append(order)
            current_open_qty += qty
            status = "Open"
        elif side == 'buy' and ord_type in ['2', '3']:  # Close Short
            position_closes.append(order)
            current_open_qty -= qty
            if current_open_qty <= 0:
                action = "Closed position"
                status = "Closed"
                
                # Calculate PNL
                total_open_qty = sum(float(o['filled']) for o in position_opens)
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                
                if total_open_qty == total_close_qty and total_open_qty > 0:
                    open_trades = [t for t in api_trades_response if t['symbol'] == symbol and t['side'] == 'sell' and any(abs(t['timestamp'] - o['timestamp']) < 1000 for o in position_opens)]
                    close_trades = [t for t in api_trades_response if t['symbol'] == symbol and t['side'] == 'buy' and any(abs(t['timestamp'] - c['timestamp']) < 1000 for c in position_closes)]
                    
                    if open_trades and close_trades:
                        print("  Open Trades:")
                        for t in open_trades:
                            print(f"    Qty: {t['amount']}, Price: {t['price']}, Fee: {t['fee']['cost']}")
                        print("  Close Trades:")
                        for t in close_trades:
                            print(f"    Qty: {t['amount']}, Price: {t['price']}, Fee: {t['fee']['cost']}")
                        
                        open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                        close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                        total_fee = (sum(float(t['fee']['cost']) for t in open_trades) +
                                     sum(float(t['fee']['cost']) for t in close_trades))
                        gross_pnl = (open_avg - close_avg) * total_open_qty
                        
                        print(f"  Open Avg Price: {open_avg:.5f}")
                        print(f"  Close Avg Price: {close_avg:.5f}")
                        print(f"  Total Fee: {total_fee:.5f}")
                        print(f"  Gross PNL: {gross_pnl:.5f}")
                        
                        pnl = gross_pnl - total_fee
                        results.append({
                            'order_size': total_open_qty,
                            'pnl': pnl,
                            'position_type': position_type
                        })
                
                # Reset for next position
                position_opens = []
                position_closes = []
                current_open_qty = 0
                position_type = None
            else:
                action = "Partially closed position"
                status = "Open"
    elif position_type == 'Long':
        if side == 'buy' and ord_type == '1':  # Open Long
            if current_open_qty == 0:
                action = "Created new position"
                position_count += 1
            else:
                action = "Added to existing position"
            position_opens.append(order)
            current_open_qty += qty
            status = "Open"
        elif side == 'sell' and ord_type in ['2', '3']:  # Close Long
            position_closes.append(order)
            current_open_qty -= qty
            if current_open_qty <= 0:
                action = "Closed position"
                status = "Closed"
                
                # Calculate PNL
                total_open_qty = sum(float(o['filled']) for o in position_opens)
                total_close_qty = sum(float(c['filled']) for c in position_closes)
                
                if total_open_qty == total_close_qty and total_open_qty > 0:
                    open_trades = [t for t in api_trades_response if t['symbol'] == symbol and t['side'] == 'buy' and any(abs(t['timestamp'] - o['timestamp']) < 1000 for o in position_opens)]
                    close_trades = [t for t in api_trades_response if t['symbol'] == symbol and t['side'] == 'sell' and any(abs(t['timestamp'] - c['timestamp']) < 1000 for c in position_closes)]
                    
                    if open_trades and close_trades:
                        print("  Open Trades:")
                        for t in open_trades:
                            print(f"    Qty: {t['amount']}, Price: {t['price']}, Fee: {t['fee']['cost']}")
                        print("  Close Trades:")
                        for t in close_trades:
                            print(f"    Qty: {t['amount']}, Price: {t['price']}, Fee: {t['fee']['cost']}")
                        
                        open_avg = sum(float(t['price']) * float(t['amount']) for t in open_trades) / total_open_qty
                        close_avg = sum(float(t['price']) * float(t['amount']) for t in close_trades) / total_close_qty
                        total_fee = (sum(float(t['fee']['cost']) for t in open_trades) +
                                     sum(float(t['fee']['cost']) for t in close_trades))
                        gross_pnl = (close_avg - open_avg) * total_open_qty
                        
                        print(f"  Open Avg Price: {open_avg:.5f}")
                        print(f"  Close Avg Price: {close_avg:.5f}")
                        print(f"  Total Fee: {total_fee:.5f}")
                        print(f"  Gross PNL: {gross_pnl:.5f}")
                        
                        pnl = gross_pnl - total_fee
                        results.append({
                            'order_size': total_open_qty,
                            'pnl': pnl,
                            'position_type': position_type
                        })
                
                # Reset for next position
                position_opens = []
                position_closes = []
                current_open_qty = 0
                position_type = None
            else:
                action = "Partially closed position"
                status = "Open"
    else:
        status = "Skipped"
        action = "Invalid order for current state"

    print(f"Order: {side} {ord_type} Qty: {qty}, Timestamp: {timestamp}")
    print(f"  Size: {current_open_qty:.1f}")
    print(f"  Status: {status}")
    print(f"  Action: {action}")
    print(f"  Position Type: {position_type or 'Not Set'}")
    print(f"  Position Count: {position_count}")
    if status == "Closed":
        print(f"  PNL: {pnl:.5f}")
    print("---")

# Output final results
print("\nResults:")
for result in results:
    print(f"OP ({result['position_type']}): Order Size: {result['order_size']}, PNL: {result['pnl']:.5f}")