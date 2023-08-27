
# tv_strat        =       jsonFromTV.get("thisTimeBarClose")
tv_strat        =       'quad_short_rrrr'
# coin = tv_ticker.replace("USDT.P", "")
coin = 'SSVssss'

thisCoin  = coin
thisStrat = tv_strat

exec(open('ordersCreating\elephant\inc_tp_sl_subAcct.py').read())
thisTP           = records_tp_sl_subAcct[0][0]
thisSL           = records_tp_sl_subAcct[0][1]
thisSubAcct      = records_tp_sl_subAcct[0][2]
f
print(f'thisTP     :::{thisTP     }')
print(f'thisSL     :::{thisSL     }')
print(f'thisSubAcct:::{thisSubAcct}')


coinStratIsAvail = thisTP == thisSL == thisSubAcct
print(type(coinStratIsAvail))
print(coinStratIsAvail)