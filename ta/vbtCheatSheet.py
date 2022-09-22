pf.total_return().sort_values()

pf.entry_trades.records_readable
pf.exit_trades.records_readable
pf.positions.records_readable
pf.orders.records_readable

pf.trades.winning.count()
pf.orders.buy.count()

pf.stats(metrics=['sharpe_ratio', 'sortino_ratio'], column=10)
pf.stats(column=0)

help(vbt.MA.run)

pf[pf.total_return().idxmax()].plot().show()

pf[pf.total_return().idxmax()].plot_trades().show() #ok
pf[pf.total_return().idxmax()].plot_orders().show() #ok

df.to_csv
pf.stats(agg_func=None) ? combine all coins?-->no, LIST all coins/param combinations


Portfolio.from_signals(
    close,
    
    entries=None,       # open long    bool  
    exits=None,         # close long   bool    
    short_entries=None, #          
    short_exits=None,   #      

    # size=None,                                                           
    # size_type=None,                                                           
    # price=None,                                                           
    fixed_fees=None,                                                           
    accumulate=None,                                                           
                                                               
    upon_long_conflict=None,                                                           
    upon_short_conflict=None,                                                           
    upon_dir_conflict=None,                                                           
    upon_opposite_entry=None,                                                           
                                                           
    direction=None,         # Takes only effect if short_entries and short_exits are not set.                                                        
    open=None,              # Used solely for stop signals.
    high=None,              # Used solely for stop signals.
    low=None,               # Used solely for stop signals.
                                                           
    sl_stop=None,           # percentage below/above the acquisition price (0.01 = 1% )                                                
    sl_trail=None,          # Whether sl_stop should be trailing.                                                   
    tp_stop=None,           # percentage below/above the acquisition price (0.01 = 1% )
    
    adjust_sl_func_nb=no_adjust_sl_func_nb,
    adjust_sl_args=(),
    adjust_tp_func_nb=no_adjust_tp_func_nb,
    adjust_tp_args=(),

# direction
# https://github.com/polakowo/vectorbt/blob/master/vectorbt/portfolio/base.py#L2391
