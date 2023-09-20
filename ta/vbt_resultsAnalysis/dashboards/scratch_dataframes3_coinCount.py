import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd





windowName = '725'
n_1          = '7'
coinCountGTE = 10
list_ttEs = [9,11]
list_recordSetBothhhh = fns.fn_paramsWinnersVsLosers(windowName, n_1, ttE=list_ttEs, coinCountGTE=coinCountGTE) # tp=3, sl=6, 

if coinCountGTE == 0:
    df_queryResults = pd.DataFrame(list_recordSetBothhhh, columns = ['stratName',
                                                                'pnl_sum',
                                                                'coin',
                                                                'stratToUse',
                                                                'TP',
                                                                'SL',
                                                                'wr',
                                                                'rt',
                                                                'pf',
                                                                'tt',
                                                                'tl']) 
else:
    df_queryResults = pd.DataFrame(list_recordSetBothhhh, columns = [
                                                                'coin',
                                                                'pnl_sum',
                                                                'count_strat_each',
                                                                'sumsum_pnl'
                                                                ]) 
    print(df_queryResults)
    df_queryResults.rename(columns={'count_strat_each': 'count'}, inplace=True)
    print(df_queryResults)
    df_just3coinCount = df_queryResults[['coin', 'count', 'pnl_sum']].copy()
    sumsum_int = df_just3coinCount['pnl_sum'].sum()
    df_just3coinCount['pnl_sum'] = df_just3coinCount['pnl_sum'].apply('{:.2f}'.format)
    print(df_just3coinCount)
    print('sumsum:::', f'{"$" if sumsum_int > 0 else "-$"}{abs(sumsum_int):,.3f}') 
    quit()