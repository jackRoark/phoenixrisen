

# import re


# column = "('revs_long', 15, 2.0, 'WOOUSDT')"

# tpsl  = re.findall("\('[a-z_]*', (.+),\s", column)
# tp    = re.findall("\('[a-z_]*', (.*),\s\d\.\d,\s", column)
# sl    = re.findall(",\s(\d\.0),\s'"     , column)
# coin  = re.findall(",\s'(.*)USDT"       , column)
# strat = re.findall("\('(.*)', "         , column)
# text_box = f'{tp[0]},{sl[0]}'

# print(tpsl)
# print(tp)
# print(sl)
# print(coin)
# print(strat)
# print(text_box)
import time
import datetime
print(time.localtime())
print(time.localtime().tm_isdst)
date_pattern = '%Y-%m-%d %H:%M:%S'# how it's coming from tb
spacetime  = '2023-12-05 00:00:00'
spacetime2 = '2023-12-05 00:01:00'
asdf = time.strptime(spacetime , date_pattern)
print(asdf)
print("tm_isdst:::", asdf.tm_isdst)

isit = spacetime < spacetime2
print(isit)