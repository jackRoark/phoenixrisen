
tv_side = 'Short'

# given: st (sl00), entry, RRs--------------------------------------------------
f_clOrdID = 'L1B_tp1_ALLO_ppxe_4.464'
price_st  = float(f_clOrdID.rsplit("_", 1)[1])
execPrice = 4.331 # entry

rr_tp1 = 1.1
rr_tp2 = 1.7
rr_sl1 = 0.23 

if tv_side == 'Long':
    # tp=entry + [ (entry-sl) * rr ]
    price_tp1 = execPrice + ( (execPrice-price_st) * rr_tp1 )
    price_tp2 = execPrice + ( (execPrice-price_st) * rr_tp2 )
    price_sl1 = execPrice + ( (execPrice-price_st) * rr_sl1 )
elif tv_side == 'Short':
    # tp=entry - [ (sl-entry) * rr ]
    price_tp1 = execPrice - ( (price_st-execPrice) * rr_tp1 )
    price_tp2 = execPrice - ( (price_st-execPrice) * rr_tp2 )
    price_sl1 = execPrice - ( (price_st-execPrice) * rr_sl1 )
else:
    raise ValueError("error in tv_side")


print(f'''
side::::::::::::{tv_side}
price_tp2:::::::{price_tp2} 
price_tp1:::::::{price_tp1} 
price_sl1:::::::{price_sl1} 
price_s(sl00):::{price_st} 
      ''')