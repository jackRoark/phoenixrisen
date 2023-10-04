import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd
import numpy as np

windowName = '804'
n_1          = '5'

list_recordSetWinners = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=1)
list_recordSetLoserds = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=0)
list_recordSetBothhhh = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=2)

# df_queryResultsWinners = pd.read_sql_query(sql=text(sql_paramsWinnersVsLoserds), con=engine.connect())
df_queryResultsWinners = pd.DataFrame(list_recordSetWinners, columns = ['stratName',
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
df_queryResultsLoserds = pd.DataFrame(list_recordSetLoserds, columns = ['stratName',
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
df_queryResultsAllNull = pd.DataFrame(list_recordSetBothhhh, columns = ['stratName',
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
# print(df_queryResultsWinners.shape)
# print(df_queryResultsLoserds)
# print(df_queryResultsAllNull.shape)
# quit()
sr_groupby_wr_count_W_count = df_queryResultsWinners.groupby(['wr']).size().rename('wr_count_W')
sr_groupby_wr_count_L_count = df_queryResultsLoserds.groupby(['wr']).size().rename('wr_count_L')
# sr_groupby_wr_U_count = df_queryResultsAllNull.groupby(['wr']).size().rename('wr_U')
# print(sr_groupby_wr_count_W_count)
# print(sr_groupby_wr_count_L_count)
# quit()#what percentage of 
# group the wr (ie 8, 9, 10, 11, etc) then get the pnl_sum of each group:
sr_groupby_wr_pnl_W_sum = df_queryResultsWinners.groupby(by='wr')['pnl_sum'].sum().rename('wr_pnl_W')
sr_groupby_pnl_L_sum    = df_queryResultsLoserds.groupby(by='wr')['pnl_sum'].sum().rename('wr_pnl_L')
# print(sr_groupby_wr_pnl_W_sum)
# print(sr_groupby_pnl_L_sum) 
df_four = pd.concat([sr_groupby_wr_count_W_count,
                     sr_groupby_wr_count_L_count,
                     sr_groupby_wr_pnl_W_sum ,
                     sr_groupby_pnl_L_sum ],
                      axis=1)
# # NaNs exist:                      
# print("\n\n1\n", df_four)
# # these treat NaNs as 0
# print("\n\n2w\n", df_four.wr_pnl_W.sum())
# print("\n\n2L\n", df_four.pnl_L.sum())
# print("\n\n2w+2L\n", df_four.wr_pnl_W.sum() + df_four.pnl_L.sum())
# print("\n\n2w+l\n", df_four.wr_pnl_W.sum() + df_four.pnl_L.sum())
# print("\n\nsumsum\n", df_four[['wr_pnl_W','wr_pnl_L']].sum().sum())
# # this, however, does: number + NaN = NaN
# df_five = df_four.assign(wr_pnl_WL = df_four.wr_pnl_W + df_four.pnl_L)
# print("\n\n3\n", df_five)
#  so replace NaN with 0 before creating new column                
df_four = df_four.fillna(0)                    
df_five = df_four.assign(wr_pnlAvgCnt_W = df_four.wr_pnl_W / df_four.wr_count_W)
df_sixx = df_five.assign(wr_pnlAvgCnt_L = df_four.wr_pnl_L / df_four.wr_count_L)
df_sevn = df_sixx.assign(wr_pnlDiff     = df_four.wr_pnl_W + df_four.wr_pnl_L)
# print("\n\n3b\n", df_five.wr_pnl_WL)
# print("\n\n3c\n", df_five.wr_pnl_WL.sum())
# print(df_sevn[['wr_pnl_W', 'wr_count_W', 'wr_pnlAvgCnt_W', 'wr_pnl_L', 'wr_count_L', 'wr_pnlAvgCnt_L', 'wr_pnlDiff']])
print('\n\nless:::')
df_less = df_sevn[['wr_pnl_W', 'wr_count_W', 'wr_pnl_L', 'wr_count_L', 'wr_pnlDiff']]
print(df_less)
# then replace 0s with 1s to for a bar placeholder (wr_pnl_W, pnl_L only)
# sr_fiveMitEins = df_five['wr_pnl_W'].replace([0], 1)
# print('\n\nsr_fiveMitEins:::')
# print(type(sr_fiveMitEins))
# print(sr_fiveMitEins)
df_five['wr_pnl_W'] = df_five['wr_pnl_W'].replace([0], 1)
df_five['wr_pnl_L'] = df_five['wr_pnl_L'].replace([0], 1)

df_fiveMitEins = df_less.replace([0], 0.1)
df_fiveMitEins = df_fiveMitEins.fillna(0.2)                    

sr_cutUp = df_less.groupby(pd.cut(df_less.index, np.arange(50, 101, 2)))['wr_pnlDiff'].sum()
print(sr_cutUp)
sr_cutU2 = df_less.groupby(pd.cut(df_less.index, np.arange(50, 101, 2)))['wr_count_W'].sum()
print(sr_cutU2)


# df_five = df_four.assign(wr_pnl_WL = df_four.wr_pnl_W + df_four.pnl_L)
# print("\n\n4\n", df_five)
# print("\n\n5\n", df_four.wr_pnl_W.sum())
# print("\n\n6\n", df_four.pnl_L.sum())
# df_five = df_four.assign(wr_pnl_WL = df_four.wr_pnl_W + df_four.pnl_L)
# print("\n\n7\n", df_five.wr_pnl_WL)
# print("\n\n8\n", df_five.wr_pnl_WL.sum())


