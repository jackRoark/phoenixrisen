import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd


windowName = '923'
n_1          = '5'

# list_recordSetWinners = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=1)
# list_recordSetLoserds = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=0)
list_recordSetBothhhh = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=2)

# df_queryResultsWinners = pd.DataFrame(list_recordSetWinners, columns = ['stratName',
#                                                                 'pnl_sum',
#                                                                 'coin',
#                                                                 'stratToUse',
#                                                                 'TP',
#                                                                 'SL',
#                                                                 'wr',
#                                                                 'rt',
#                                                                 'pf',
#                                                                 'tt',
#                                                                 'tl']) 
# df_queryResultsLoserds = pd.DataFrame(list_recordSetLoserds, columns = ['stratName',
                                                                # 'pnl_sum',
                                                                # 'coin',
                                                                # 'stratToUse',
                                                                # 'TP',
                                                                # 'SL',
                                                                # 'wr',
                                                                # 'rt',
                                                                # 'pf',
                                                                # 'tt',
                                                                # 'tl']) 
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

sr_groupby_strat_count = df_queryResultsAllNull.groupby(['stratToUse']).size().rename('strat_count_sum')
sr_groupby_strat_retrn = df_queryResultsAllNull.groupby(by='stratToUse')['rt'].sum().rename('strat_return_sum')
sr_groupby_strat_winrt = df_queryResultsAllNull.groupby(by='stratToUse')['wr'].sum().rename('strat_winrte_sum')
df_strat_return = pd.concat([
                        sr_groupby_strat_count,
                        sr_groupby_strat_retrn,
                        sr_groupby_strat_winrt
                        ], axis=1)
df_strat_return = df_strat_return.assign(strat_retrn_avg = (df_strat_return.strat_return_sum / df_strat_return.strat_count_sum).map('{:,.2f}'.format),
                                         strat_winrt_avg = (df_strat_return.strat_winrte_sum / df_strat_return.strat_count_sum).map('{:,.2f}'.format),
                                         )
df_strat_return_ = df_strat_return[['strat_count_sum', 
                                    'strat_return_sum', 'strat_retrn_avg', 
                                    'strat_winrte_sum', 'strat_winrt_avg']].copy()
print(df_strat_return_)     
quit()   
df_quadTrio = df_quadTrio.fillna(0)                    
df_quadTrio = df_quadTrio.assign(quadTrioPnl_WL = df_quadTrio.quadTrioPnl_W + df_quadTrio.quadTrioPnl_L)
print(df_quadTrio)        

df_quadTrio = df_quadTrio.replace([0], 1)
# df_quadTrio['quadTrioPnl_L'] = df_quadTrio['quadTrioPnl_L'].replace([0], 1)

sumsum_eachCol = df_quadTrio[['quadTrioCount_W','quadTrioCount_L']].sum()
sumsum_sumBoth = df_quadTrio[['quadTrioCount_W','quadTrioCount_L']].sum().sum()
print(sumsum_eachCol)
print(sumsum_sumBoth)
#                  quadTrioCount_W  quadTrioCount_L  quadTrioPnl_W  quadTrioPnl_L  quadTrioPnl_WL
# stratToUse
# quad_long_gggg                29             11.0      20.710410     -25.932595       -5.222185
# quad_long_rggg                13              1.0      17.516926       1.000000       17.516926
# quad_short_rrrr               40             40.0      39.060758    -121.712065      -82.651307
# trio_long_ggg                 36              2.0      35.020668      -7.505425       27.515243
# trio_long_rgg                 20              9.0      23.666796     -74.240039      -50.573243
# trio_short_grr                32             20.0      30.252973     -53.021519      -22.768546
# trio_short_rrr                78             78.0      95.075609    -173.700664      -78.625055

# 9/18/23 10:51A Monday
# join winners and losers to get KNOWN
# print(df_queryResultsWinners) 
# print(df_queryResultsLoserds)
# df_queryResultsBothNoNulls = pd.concat([df_queryResultsWinners, df_queryResultsLoserds]
#                         # ,
#                         # axis=1
#                         )
# print(df_queryResultsAllNull)