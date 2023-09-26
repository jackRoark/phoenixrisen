import fns_n_1_project as fns
import pandas as pd

coinCountGTE = 0
list_recordSet = fns.fn_paramsWinnersVsLosers(windowName='804', n_1=6, 
                                              wr=80, rt=-50, pf=0, 
                                              tp=3, sl=6, ttGTE=0, ttE=[], 
                                              tl=-6, wl=2, 
                                              stratGroup=0, coinCountGTE=coinCountGTE, #'quad_short_rrrr'
                                              whichOne=74, whichColumn=32)
if coinCountGTE == 0:
    df_queryResults = pd.DataFrame(list_recordSet, 
                                   columns = ['stratName',
                                                                'pnl_sum',
                                                                'coin',
                                                                'stratToUse',
                                                                'TP',
                                                                'SL',
                                                                'wr',
                                                                'rt',
                                                                'pf',
                                                                'tt',
                                                                'tl']
                                                                ) 
else:
    df_queryResults = pd.DataFrame(list_recordSet, columns = [
                                                                'coin',
                                                                'pnl_sum',
                                                                'count_strat_each',
                                                                # 'sumsum_pnl'
                                                                ]
                                                                ) 
    # see scratch_dataframes3_coinCount.py

print(df_queryResults) 
sumsum = df_queryResults['pnl_sum'].sum()
print('sumsum:::', f'{"$" if sumsum > 0 else "-$"}{abs(sumsum):,.3f}') 
