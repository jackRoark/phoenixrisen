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
list_recordSet = fns.fn_paramsWinnersVsLosers('814', 5)
# sql_paramsWinnersVsLosers= fns.fn_paramsWinnersVsLosers(windowName, n_1)

# df_queryResults = pd.read_sql_query(sql=text(sql_paramsWinnersVsLosers), con=engine.connect())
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
print(df_queryResults) 
asfd = df_queryResults.groupby(['stratToUse']).size()
print(asfd) 

# fuckit I'm using a dashboard for this shit.

# phoenixRisen\ta\vbt_resultsAnalysis\dashboards\dash_params.py