import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd


windowName = '804'
n_1          = '7'

list_recordSetWinners = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=1)
list_recordSetLoserds = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=0)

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

sr_groupby_quadTrio_W_count = df_queryResultsWinners.groupby(['stratToUse']).size().rename('quadTrioCount_W')
sr_groupby_quadTrio_L_count = df_queryResultsLoserds.groupby(['stratToUse']).size().rename('quadTrioCount_L')
sr_groupby_quadTrioPnl_W_sum  = df_queryResultsWinners.groupby(by='stratToUse')['pnl_sum'].sum().rename('quadTrioPnl_W')
sr_groupby_quadTrioPnl_L_sum  = df_queryResultsLoserds.groupby(by='stratToUse')['pnl_sum'].sum().rename('quadTrioPnl_L')

df_quadTrio = pd.concat([
                        sr_groupby_quadTrio_W_count ,
                        sr_groupby_quadTrio_L_count ,
                        sr_groupby_quadTrioPnl_W_sum,
                        sr_groupby_quadTrioPnl_L_sum],
                        axis=1)
print(df_quadTrio)        
df_quadTrio = df_quadTrio.fillna(0)                    
df_quadTrio = df_quadTrio.assign(quadTrioPnl_WL = df_quadTrio.quadTrioPnl_W + df_quadTrio.quadTrioPnl_L)
print(df_quadTrio)        

# look on tradingview to see why all the shorts made it