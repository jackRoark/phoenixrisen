

import re


column = "('revs_long', 15, 2.0, 'WOOUSDT')"

tpsl  = re.findall("\('[a-z_]*', (.+),\s", column)
tp    = re.findall("\('[a-z_]*', (.*),\s\d\.\d,\s", column)
sl    = re.findall(",\s(\d\.0),\s'"     , column)
coin  = re.findall(",\s'(.*)USDT"       , column)
strat = re.findall("\('(.*)', "         , column)
text_box = f'{tp[0]},{sl[0]}'

print(tpsl)
print(tp)
print(sl)
print(coin)
print(strat)
print(text_box)