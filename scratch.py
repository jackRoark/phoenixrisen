AdjustSLContext(
    i,             # Index of the current row.
    col,           # Current column.
    position_now,  # Latest position
    val_price_now, # Latest valuation price.              ||closePrice_now
    init_i,        # Index of the row of the initial stop
    init_price,    # Price of the initial stop.           ||stopPrice_orig 
                   # what you add/subtract to, to get tp/sl
                curr_i,     # Index of the row of the updated stop      
                curr_price, # Current stop price.         ||stopPrice_now

    curr_stop,     # Current stop value.                  ||stopPercent_now

                curr_trail  # Current trailing flag.
)

AdjustTPContext(                                  
    i,              # (see above)            
    col,            #                  
    position_now,   #                           
    val_price_now,  #                            
    init_i,         #                     
    init_price,     #  


    curr_stop       #                       
)
adjust_sl_args=(2,)).order_records,
            np.array([
                (0, 0, 0, 10.0, 10.0, 0.0, 0), (1, 0, 4, 10.0, 10.0, 0.0, 1)
            ]


record_arrays_close(
    from_signals_longonly(
        close=close, 
        entries=entries, 
        exits=exits,
        sl_stop=np.inf, 
        adjust_sl_func_nb=adjust_sl_func_nb, 
        adjust_sl_args=(2,)
        ).order_records,
        np.array(
            [
                (0, 0, 0, 10.0, 10.0, 0.0, 0), 
                (1, 0, 4, 10.0, 10.0, 0.0, 1)
            ], dtype=order_dt
        )
    )        

@njit
def adjust_tp_func_nb(c, *adjust_tp_args):
    tp_orig    = np_tp[c.i, c.col]
    close_orig = np_ohlc_close5m[c.i, c.col]
    high_now   = np_ohlc_high5m[c.i, c.col]
    low_now    = np_ohlc_low5m[c.i, c.col]
    close_now  = c.val_price_now

    if   tp_orig > close_orig:
        tp_adj = tp_orig - (high_now - close_now)
    elif tp_orig < close_orig:
        tp_adj = tp_orig + (close_now - low_now)
    else:
        print('error')
    tp_stop   = abs((tp_adj - close_now)/close_now)

    print(c.i, c.col, 
        '      tp_orig   :::', tp_orig  , 
        '______high_now  :::', high_now , 
        '______close_orig:::', close_orig , 
        '______low_now   :::', low_now  , 
        '______close_now :::', close_now, 
        '______tp_adj    :::', tp_adj,  
        '______tp_stop   :::', tp_stop  
        )
        
    if tp_orig+1 > tp_orig:
        return tp_stop, False
    return c.curr_stop