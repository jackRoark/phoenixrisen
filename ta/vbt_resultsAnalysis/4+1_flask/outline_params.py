from flask import Flask, render_template, jsonify
app = Flask(__name__)
import fns_n_1_project as fns
import pandas as pd

# @app.route('/params/<windowName>/<n_1>')
# def fn_displayTemplate_paramsWinnersVsLosers(windowName, n_1=7):
#     list_recordSet = fns.fn_paramsWinnersVsLosers(windowName, n_1)
#     # sql_paramsWinnersVsLosers= fns.fn_paramsWinnersVsLosers(windowName, n_1)

#     # df_queryResults = pd.read_sql_query(sql=text(sql_paramsWinnersVsLosers), con=engine.connect())
#     global df_queryResults
#     df_queryResults = pd.DataFrame(list_recordSet) 
#     # json_df_queryResults = jsonify(df_queryResults)
#     json_df_queryResults = df_queryResults.to_json()
#     print(json_df_queryResults)
#     return json_df_queryResults

# app.run(debug=True, port=5002)


# don't render a template yet, see the df
# graph it

# without fn

coinCountGTE = 0
list_recordSet = fns.fn_paramsWinnersVsLosers('804', 6, tp=7, sl=5, coinCountGTE=coinCountGTE) #  ttE=[9,11], 
# quit()
# sql_paramsWinnersVsLosers= fns.fn_paramsWinnersVsLosers(windowName, n_1)
# df_queryResults = pd.read_sql_query(sql=text(sql_paramsWinnersVsLosers), con=engine.connect())
if coinCountGTE == 0:
    df_queryResults = pd.DataFrame(list_recordSet, columns = ['stratName',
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
    df_queryResults = pd.DataFrame(list_recordSet, columns = [
                                                                'coin',
                                                                'pnl_sum',
                                                                'count_strat_each',
                                                                'sumsum_pnl'
                                                                ]) 
    # see scratch_dataframes3_coinCount.py

print(df_queryResults) 
# asfd = df_queryResults.groupby(['stratToUse']).size()
sumsum = df_queryResults['pnl_sum'].sum()
print('sumsum:::', f'{"$" if sumsum > 0 else "-$"}{abs(sumsum):,.3f}') 


# fuckit I'm using a dashboard for this shit.

# phoenixRisen\ta\vbt_resultsAnalysis\dashboards\dash_params.pyd