import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd

windowName = '804'
n_1          = '6'
coinCountGTE = 0
list_ttE = [0,0]

if list_ttE[0] == 0 and list_ttE[1] == 0:
    ttE = 0
else:
    ttE = list_ttE
list_recordSetBothhhh = fns.fn_paramsWinnersVsLosers(windowName, n_1, ttE=ttE, coinCountGTE=coinCountGTE) # tp=3, sl=6, 
# going to get them all, but filter out later
list_coinCountAllSome = fns.fn_paramsWinnersVsLosers(windowName, n_1, ttE=ttE, coinCountGTE=0) # tp=3, sl=6, 

if coinCountGTE == 0:
    df_queryResults = pd.DataFrame(list_recordSetBothhhh, columns = [
                                                                'stratName',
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
    # first make new df with only ones I need (and not pf which is crashing it becasue of infinity?)-----------------------------------
    df_coinCountAllSome = df_queryResults[['coin', 'pf', 'pnl_sum']].copy()
    print(df_coinCountAllSome)
    # then get only coins from most prevalent
    sumsum_int = df_queryResults['pnl_sum'].sum()
    print('sumsum:::', f'{"$" if sumsum_int > 0 else "-$"}{abs(sumsum_int):,.3f}') 
else:
    df_queryResults = pd.DataFrame(list_recordSetBothhhh, columns = [
                                                                'coin',
                                                                'pnl_sum',
                                                                'coinCount'
                                                                ]) 
    print(df_queryResults)
    df_queryResults.rename(columns={'count_strat_each': 'count'}, inplace=True)
    print(df_queryResults)
    df_just3coinCount = df_queryResults[['coin', 'coinCount', 'pnl_sum']].copy()
    sumsum_int = df_just3coinCount['pnl_sum'].sum() # sum it while it's an int
    df_just3coinCount['pnl_sum'] = df_just3coinCount['pnl_sum'].apply('{:.2f}'.format)
    print(df_just3coinCount) #now it's a str
    print('sumsum:::', f'{"$" if sumsum_int > 0 else "-$"}{abs(sumsum_int):,.3f}') #do this while it's an int