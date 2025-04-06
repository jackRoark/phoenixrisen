gottaFix = ['UNIUSDT', 'XVGUSDT', 'DYMUSDT', 'XAIUSDT', 'MYROUSDT', 'EGLDUSDT', 'NMRUSDT', 'NTRNUSDT', 'BANDUSDT', 'XTZUSDT', 'PORTALUSDT', 'MANTAUSDT', 'TLMUSDT', 'AIUSDT', 'STGUSDT', 'SSVUSDT']
print(", ".join(f"PHEMEX:{symbol.replace('u1', '1')}.P" for symbol in gottaFix))
