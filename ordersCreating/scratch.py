
jsonFromTV = {
    "bandLower": "0.6161542996",
    "deltaMA21_08bars_percent": "0.5507221984",
    "tf2": "0.6542",
    "thisTimeBarClose": "2022.05.10 13:40:00",
    "tf2[5]": "0.6542",
    "side": "long",
    "tf1": "0.5661",
    "origin": "tv",
    "tf1[5]": "0.5661",
    "bandUpper": "0.6640457004",
    "close": "0.6401",
    "deltaMA21_13bars_percent": "1.4409743408",
    "m_sr": "failedLong-sr",
    "ticker": "ALGOUSDPERP"
}


coin = jsonFromTV.get("ticker").replace("USDPERP", "")
signalID = coin + "_" + jsonFromTV.get("thisTimeBarClose").replace(".", "").replace(" ", "-").replace(":", "")[2:-2]
coinn = signalID.split("_")[0]
print(coin, signalID, coinn)