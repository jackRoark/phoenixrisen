import re
price_limTrig = '0.0.0.05875'
price_limTrig = float(re.sub(r'^(0\.)+', '0.', price_limTrig))
print(price_limTrig)