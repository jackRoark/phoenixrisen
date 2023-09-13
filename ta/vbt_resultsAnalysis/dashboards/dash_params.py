import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd
import streamlit as st



# without fn
list_recordSet = fns.fn_paramsWinnersVsLosers('715', '8')
# sql_paramsWinnersVsLosers= fns.fn_paramsWinnersVsLosers(windowName, n_1)

# df_queryResults = pd.read_sql_query(sql=text(sql_paramsWinnersVsLosers), con=engine.connect())
df_queryResults = pd.DataFrame(list_recordSet) 

print(df_queryResults) 
