# scratch_dataframes4.py tp/sl -->aborted/postponed
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd


windowName = '501'
n_1          = '5'

list_recordSetWinners = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=1)
list_recordSetLoserds = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=0)
list_recordSetBothhhh = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=2)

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

sr_groupby_tp_W_count = df_queryResultsWinners.groupby(['TP']).size().rename('tp_Wcount')
sr_groupby_sl_W_count = df_queryResultsWinners.groupby(['SL']).size().rename('sl_Wcount')
sr_groupby_tp_L_count = df_queryResultsLoserds.groupby(['TP']).size().rename('tp_Lcount')
sr_groupby_sl_L_count = df_queryResultsLoserds.groupby(['SL']).size().rename('sl_Lcount')
# group by one column and take the sum of another------------------------------------------------
sr_groupby_tp_W_sum   = df_queryResultsWinners.groupby(by='TP')['pnl_sum'].sum().rename('tp_Wsum')
sr_groupby_sl_W_sum   = df_queryResultsWinners.groupby(by='SL')['pnl_sum'].sum().rename('sl_Wsum')
sr_groupby_tp_L_sum   = df_queryResultsLoserds.groupby(by='TP')['pnl_sum'].sum().rename('tp_Lsum')
sr_groupby_sl_L_sum   = df_queryResultsLoserds.groupby(by='SL')['pnl_sum'].sum().rename('sl_Lsum')
# print(sr_groupby_tp_W_count)
# print(sr_groupby_sl_W_count)
# print(sr_groupby_tp_W_sum)
# print(sr_groupby_sl_W_sum)
df_tpsl = pd.concat([
                sr_groupby_tp_W_count,
                sr_groupby_sl_W_count,
                sr_groupby_tp_L_count,
                sr_groupby_sl_L_count,
                sr_groupby_tp_W_sum  ,
                sr_groupby_sl_W_sum  ,
                sr_groupby_tp_L_sum  ,
                sr_groupby_sl_L_sum 
                ],
                axis=1)
# print(df_tpsl)
df_tpsl = df_tpsl.assign(df_tp_Wavg = df_tpsl.tp_Wsum / df_tpsl.tp_Wcount)
df_tpsl = df_tpsl.assign(df_sl_Lavg = df_tpsl.sl_Lsum / df_tpsl.sl_Lcount)
# print(df_tpsl)
grouped_multiple = df_queryResultsAllNull.groupby(['TP', 'SL']).agg({'pnl_sum': ['size', 'sum', 'mean', 'min', 'max']})
print('\noriginal sort')
print(grouped_multiple)
# the column name has two names (tuple) so I'm using its index
sr_sum = grouped_multiple[grouped_multiple.columns[0]]
print(type(sr_sum))
print(sr_sum)


# the column name has two names csv so I'm using its index
sr_size = grouped_multiple.columns[2]
print(type(sr_size))
print(sr_size)

# quit()

df_gm_sort_inplaceNo = grouped_multiple.sort_values(['TP', 'SL'], ascending=[True, False], inplace=False)
print('\n\df_gm_sort_inplaceNo, but assiged to new var:::')
print(df_gm_sort_inplaceNo)

# inplace, so don't use a new var (otherwise you get None)
grouped_multiple.sort_values(by=['TP', 'SL'], ascending=[False, False], inplace=True)
print('\n\df_gm_sort_inplaceYes:::')
print(grouped_multiple)

# print(grouped_multiple.index[0][0])

list_tp = []
list_sl = []
for i in grouped_multiple.index:
    list_tp.append(i[0])
    list_sl.append(i[1])
list_tp.sort(reverse=True)
print(list_tp)
print(list_sl)
# x_axes = [list_tp, list_sl]
# print(x_axes)
quit()
# count-------------------------------------------------------------------------
df_size = df_queryResultsAllNull.groupby(['TP', 'SL']).agg({'pnl_sum': ['size']})
# print(type(df_size[df_size.columns[0]]))
sr_size = df_size[df_size.columns[0]]
# print(df_size)
# print(type(sr_size))

# pnl_sum-----------------------------------------------------------------------
df_sum = df_queryResultsAllNull.groupby(['TP', 'SL']).agg({'pnl_sum': ['sum']})
# sr_sum = df_sum[df_size.columns[0]]
print(df_sum.index.sort_values(['TP', 'SL'], ascending=[True, False]))