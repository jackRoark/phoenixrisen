

print("pf.total_return()vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv") #ok
pf.total_return().sort_values() #ok
print(pf.total_return()) #ok
print("'pf.stats(metrics=['total_return', 'win_rate'], column=1)'") #ok
print(pf.stats(metrics=['total_return', 'win_rate'], column=1)) #ok
print(pf.stats(column=1)) #ok
print(pf.stats()) #ok
pf.plot_trades(column=0)
pf.plot(column=0).show() #nope
pf.plot_orders(column=1).show() #nope
pf.plot(column=0).show() # Columns only: Make sure to treat this object as a Series of columns rather than a DataFrame
pf.plot(column=0, groupby='vc_coin'['dp_close']).show() #nope


print(pf.entry_trades.records_readable) #ok
print(pf.exit_trades.records_readable) #ok
print(pf.positions.records_readable) #ok
print(pf.orders.records_readable) #ok
pf[0].qs.plot_snapshot(column=0)
pf.trades.plot_pnl().show()

print(pf.total_return().idxmax())
pf[pf.total_return().idxmax()].plot_trades().show() #ok
print("pf.total_return().idxmax())vvvvvvv")#ok
print(pf.total_return().idxmax())#ok


figure = price.vbt.plot(trace_names=['Price'], width=1280, height=720)
figure.show()