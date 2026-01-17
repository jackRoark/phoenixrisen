import re
price_limTrig = 'asf'
mark = 292
tv_side = 'long'

if price_limTrig == 'auto':
    # trigger either slightly away from mark
    # price_limTrig = mark * (0.99779 if tv_side == 'long' else 1.00221) # if long, gotta be under to be maker
    price_limTrig = mark * (1.00221 if tv_side == 'long' else 0.99779 if tv_side == 'short' else 'ERROR__tv_side') # if long StopLimit, gotta be above to be maker
else:
    try:
        float(float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig)))
        price_limTrig  = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig))
    except (ValueError, TypeError):
        price_limTrig = 'ERROR__price_limTrig'
        


# elif float(price_limTrig):
#     # or trigger as defined
#     price_limTrig  = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig))
# else:
#     price_limTrig = 'ERROR__price_limTrig'
# '''
print(f'''
price_limTrig::{price_limTrig}
''')



# vvv prices start vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
# trigger is either slightly away from mark or trigger defined... 
if price_limTrig == 'auto':
    # if long StopLimit long, gotta be above to be maker
    price_limTrig = mark * (1.00221 if tv_side == 'long' else 0.99779 if tv_side == 'short' else 'ERROR__tv_side')
else:
    try:
        float(float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig)))
        price_limTrig  = float((m.group(1) if (m := re.match(r'^.*?\.([^\.]*\.[^\.]*)$', price_limTrig)) else price_limTrig))
    except (ValueError, TypeError):
        price_limTrig = 'ERROR__price_limTrig'

# ...then limit price is slightly away from trigger
price_limPrice = price_limTrig * (0.99779 if tv_side == 'long' else 1.00221) # if long, gotta be under to be maker

# finally tp/sl based on limit price--------------------------------------------
sign     = 1 if tv_side == 'long' else -1
price_tp = price_limPrice * (1 + sign * (deltaPNL / 100))
price_sl = price_limPrice * (1 - sign * (deltaPNL / 100))
# ^^^ prices end ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^