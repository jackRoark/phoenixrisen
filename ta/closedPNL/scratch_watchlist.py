losers = [
    "JOEUSDT",
    "ONEUSDT",
    "ETHWUSDT",
    "STXUSDT",
    "XVGUSDT",
    "DUSKUSDT",
    "FLMUSDT",
    "ACEUSDT",
    "MANAUSDT",
    "HIGHUSDT",
    "OGNUSDT"
]
print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in losers))
