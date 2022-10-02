AdjustSLContext(
    i,             # Index of the current row.
    col,           # Current column.
    position_now,  # Latest position
    val_price_now, # Latest valuation price.              ||closePrice_now
    init_i,        # Index of the row of the initial stop
    init_price,    # Price of the initial stop.           ||stopPrice_orig 

                curr_i,     # Index of the row of the updated stop      
                curr_price, # Current stop price.         ||stopPrice_now

    curr_stop,     # Current stop value.                  ||stopPercentIncreaseDecrease_now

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
        adjust_sl_args=(2,)).order_records,
        np.array([
            (0, 0, 0, 10.0, 10.0, 0.0, 0), (1, 0, 4, 10.0, 10.0, 0.0, 1)
        ], dtype=order_dt)
)        