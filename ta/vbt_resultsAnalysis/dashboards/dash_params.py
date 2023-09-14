import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd
import streamlit as st
import matplotlib.pyplot as plt


list_recordSetWinners = fns.fn_paramsWinnersVsLosers('814', '5', wl=1)
# sql_paramsWinnersVsLosers= fns.fn_paramsWinnersVsLosers(windowName, n_1)
list_recordSetLosers = fns.fn_paramsWinnersVsLosers('814', '5', wl=0)

# df_queryResultsWinners = pd.read_sql_query(sql=text(sql_paramsWinnersVsLosers), con=engine.connect())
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
df_queryResultsLosers = pd.DataFrame(list_recordSetLosers, columns = ['stratName',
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

# print(df_queryResultsWinners)
# print(df_queryResultsWinners.iloc[:,1]) 
# print(df_queryResultsLosers)

#region: foo
# col_pnl = df_queryResultsWinners.iloc[:,1]
# print(type(col_pnl))
# print(col_pnl)

# df_tpSl = df_queryResultsWinners.iloc[:, [5]]
# df_tpSl = df_queryResultsWinners.loc[:, ['TP']]
# print(type(df_tpSl))
# print(df_tpSl)

# for pnl in df_queryResultsWinners.iloc[:,1]:
#     print(pnl)

# col_pnl.plot()
# plt.show()

# df_tpSl.plot(use_index=True)
# plt.show()

# df_grouped = df_tpSl.groupby(['SL'])['SL'].count()
# df_groupedOneCol = df_tpSl.groupby(['TP'])['TP'].count()
# print('df_groupedOneCol', df_groupedOneCol)

# df_groupedDF_tp = df_queryResultsWinners.groupby(['TP']).size()
# print('df_groupedDF_tp', df_groupedDF_tp)

# df_grouped.plot()
# plt.show()
#endregion

# df_groupedDF_tpSl_W = df_queryResultsWinners.groupby(['TP','SL']).size()
# print('df_groupedDF_tpSl_W:::', df_groupedDF_tpSl_W)
# df_groupedDF_tpSl_L = df_queryResultsLosers.groupby(['TP','SL']).size()
# print('df_groupedDF_tpSl_L:::', df_groupedDF_tpSl_L)

df_groupedDF_tt_W = df_queryResultsWinners.groupby(['tt']).size()
print('df_groupedDF_tt_W:::', df_groupedDF_tt_W)
df_groupedDF_tt_L = df_queryResultsLosers.groupby(['tt']).size()
print('df_groupedDF_tt_L:::', df_groupedDF_tt_L)
