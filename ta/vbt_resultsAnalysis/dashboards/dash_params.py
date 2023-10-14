# see notes: outline of dash_params.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd
import streamlit as st
st.set_page_config(layout="wide")
# import matplotlib.pyplot as plt
import plotly.graph_objects as go
from plotly.subplots import make_subplots
import numpy as np

if 'ss_showGraph_col1' not in st.session_state: st.session_state.ss_showGraph_col1     = False
if 'ss_showGraph_col2' not in st.session_state: st.session_state.ss_showGraph_col2     = False
if 'ss_showGraph_col3' not in st.session_state: st.session_state.ss_showGraph_col3     = False
if 'ss_fig1u_col1' not in st.session_state: st.session_state.ss_fig1u_col1 = 'noFigAssignedYet'
if 'ss_fig1u_col2' not in st.session_state: st.session_state.ss_fig1u_col2 = 'noFigAssignedYet'
if 'ss_fig1u_col3' not in st.session_state: st.session_state.ss_fig1u_col3 = False
if 'ss_fig1_col1' not in st.session_state: st.session_state.ss_fig1_col1 = False
if 'ss_fig1_col2' not in st.session_state: st.session_state.ss_fig1_col2 = False
if 'ss_fig1_col3' not in st.session_state: st.session_state.ss_fig1_col3 = False
if 'ss_fig2_col1' not in st.session_state: st.session_state.ss_fig2_col1 = False
if 'ss_fig2_col2' not in st.session_state: st.session_state.ss_fig2_col2 = False
if 'ss_fig2_col3' not in st.session_state: st.session_state.ss_fig2_col3 = False
if 'ss_fig3_col1' not in st.session_state: st.session_state.ss_fig3_col1 = False
if 'ss_fig3_col2' not in st.session_state: st.session_state.ss_fig3_col2 = False
if 'ss_fig3_col3' not in st.session_state: st.session_state.ss_fig3_col3 = False
if 'ss_fig4_col1' not in st.session_state: st.session_state.ss_fig4_col1 = False
if 'ss_fig4_col2' not in st.session_state: st.session_state.ss_fig4_col2 = False
if 'ss_fig4_col3' not in st.session_state: st.session_state.ss_fig4_col3 = False
if 'ss_fig_tpsp_col1' not in st.session_state: st.session_state.ss_fig_tpsp_col1 = False
if 'ss_fig_tpsp_col2' not in st.session_state: st.session_state.ss_fig_tpsp_col2 = False
if 'ss_fig_tpsp_col3' not in st.session_state: st.session_state.ss_fig_tpsp_col3 = False
if 'ss_fig_wr_col1'   not in st.session_state: st.session_state.ss_fig_wr_col1 = False
if 'ss_fig_wr_col2'   not in st.session_state: st.session_state.ss_fig_wr_col2 = False
if 'ss_fig_wr_col3'   not in st.session_state: st.session_state.ss_fig_wr_col3 = False


if 'ss_windowName_col1' not in st.session_state: st.session_state.ss_windowName_col1 = 'waitingOn_windowName_col1'
if 'ss_windowName_col2' not in st.session_state: st.session_state.ss_windowName_col2 = 'waitingOn_windowName_col2'
if 'ss_windowName_col3' not in st.session_state: st.session_state.ss_windowName_col3 = 'waitingOn_windowName_col3'
if 'ss_n_1_col1'        not in st.session_state: st.session_state.ss_n_1_col1        = 'waitingOn_n_1_col1'
if 'ss_n_1_col2'        not in st.session_state: st.session_state.ss_n_1_col2        = 'waitingOn_n_1_col2'
if 'ss_n_1_col3'        not in st.session_state: st.session_state.ss_n_1_col3        = 'waitingOn_n_1_col3'







# if 'ss_coinCountGTE_col1'    not in st.session_state: st.session_state.ss_coinCountGTE_col1    = 'waitingOn_coinCountGTE'
# if 'ss_coinCountSumsum_col1' not in st.session_state: st.session_state.ss_coinCountSumsum_col1 = 'waitingOn_coinCountSumsum'

if 'ss_list_xValues_col1' not in st.session_state: st.session_state.ss_list_xValues_col1 = [100,200,300]
if 'ss_list_xValues_col2' not in st.session_state: st.session_state.ss_list_xValues_col2 = [400,500,600]
if 'ss_list_xValues_col3' not in st.session_state: st.session_state.ss_list_xValues_col3 = [700,800,900]

# if 'ss_df_coinCountMitPnl_col1' not in st.session_state: st.session_state.ss_df_coinCountMitPnl_col1 = 'waitingOnDfMitPnl'
# if 'ss_df_coinCountAll_col1'    not in st.session_state: st.session_state.ss_df_coinCountAll_col1    = 'waitingOnDfAll'

# coming from clicked button =======================================================================
def showCharts(whichOne, whichColumn, windowName, n_1):
    print(f'showCharts *&*&*&*&*&*&*&*&*&*& whichOne:::{whichOne}, whichColumn:::{whichColumn}, windowName:::{windowName}, n_1:::{n_1}')
    list_recordSetWinners = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=1, whichOne=whichOne, whichColumn=whichColumn)
    list_recordSetLoserds = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=0, whichOne=whichOne, whichColumn=whichColumn)
    list_recordSetBothhhh = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=2, whichOne=whichOne, whichColumn=whichColumn)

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


#region: fig_wr -v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-v-
    sr_groupby_wr_U_count   = df_queryResultsAllNull.groupby(['wr']).size().rename('wr_count_U')
    sr_groupby_wr_U_pnl_sum = df_queryResultsAllNull.groupby(['wr'])['pnl_sum'].sum().rename('wr_pnl_sum_U')
    df_wr = pd.concat([sr_groupby_wr_U_count,
                    sr_groupby_wr_U_pnl_sum],
                    axis=1)
    sr_cut_wr_count   = df_wr.groupby(pd.cut(df_wr.index, np.arange(50, 101, 2)))['wr_count_U'].sum()
    sr_cut_wr_pnl_sum = df_wr.groupby(pd.cut(df_wr.index, np.arange(50, 101, 2)))['wr_pnl_sum_U'].sum()

    df_wr_oldIndex = sr_cut_wr_count.rename_axis('oldIndex').reset_index()
    df_wr_cut = pd.concat([sr_cut_wr_count  ,
                        sr_cut_wr_pnl_sum
                        ], axis=1)
    df_wr_cut['new_name'] = df_wr_cut.index
    df_wr_cut[['l', 'u']] = [[x.left, x.right] for x in df_wr_cut['new_name']]
    df_wr_cut['newName'] = df_wr_cut['l'].astype(str) + '--' + df_wr_cut['u'].astype(str)
    sr_yaxis      = df_wr_cut['newName']
    sr_wr_count   = df_wr_cut['wr_count_U']
    sr_wr_pnl_sum = df_wr_cut['wr_pnl_sum_U']
    fig_wr = go.Figure( # wr ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        data=[
            go.Bar(
                name = 'wr pnl_sum', 
                y = sr_yaxis, 
                x = [p if p > 0 else -p for p in sr_wr_pnl_sum], 
                marker = (dict(color = ['green' if p > 0 else 'rgba(219, 10, 91, 1)' for p in sr_cut_wr_pnl_sum])),
                # text = [f'{p:.2f}' if p > 0 else '' for p in df_five.pnl_WL],
                # textposition='inside' , #none=off for now
                # textfont_size=24, # doesn't work
                # textfont_color='white' ,
                # textangle=-90, 
                orientation='h',
                xaxis='x',
                offsetgroup=1            
            ), 
            go.Bar(
                name = 'wr counts', 
                y = sr_yaxis, 
                x = sr_wr_count, 
                marker = (dict(color = 'darkcyan')),
                # text = [f'{p:.2f}' if p > 0 else '' for p in df_five.pnl_WL],
                # textposition='inside' , #none=off for now
                # textfont_size=24, # doesn't work
                # textfont_color='white' ,
                # textangle=-90, 
                orientation='h',
                xaxis='x2',
                offsetgroup=2
            )
        ],
        # SO 29046057
        layout={ 
                'xaxis': {
                            'title'     : f'winrate --- pnl_sum W+L (green/red) <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>'},
                'xaxis2': {
                            'title'     : f'winrate --- count W+L (darkcyan) <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>', 
                            'overlaying': 'x', 
                            'side'      : 'top'
                            },
                # 'yaxis': {
                #             'title'     : 'tp, sl'},
        }
    )
    fig_wr.update_layout(
        # title=f'wr <span style="color:darkcyan">KNOWN</span>, wr, pnl_sum --- <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>',
        # xaxis_title='"Total Trades" (tt) per strat in this window',
        # yaxis_title="# of strats having this many tt",
        # legend_title=f'lt {windowName}', 
        # xaxis={"dtick":1}, #force all x labels to show
        yaxis={"dtick":1}, #force all x labels to show
        # title_x=0.3, 
        showlegend = False ,
        # barmode = 'group',
                height = 800
    )
#endregion fig_wr -^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-^-
#region: fig_tpsp vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
    grouped_multiple = df_queryResultsAllNull.groupby(['TP', 
                                                       'SL']).agg({'pnl_sum': ['size', 
                                                                               'sum', 
                                                                               'mean', 
                                                                               'min', 
                                                                               'max']}).sort_values(['TP', 
                                                                                                     'SL'], ascending=[True, True])
    # for the multi/grouped x-axis (which is now the y-axis)
    list_tp = []
    list_sl = []
    for i in grouped_multiple.index:
        list_tp.append(i[0])
        list_sl.append(i[1])
    x_axes = [list_tp, list_sl]
    sr_size = grouped_multiple[grouped_multiple.columns[0]]
    sr_sum = grouped_multiple[grouped_multiple.columns[1]]
    fig_tpsp = go.Figure( # tp/sl ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        data=[
            go.Bar(
                name = 'tp sl pnl_sum', 
                y = x_axes, 
                x = [p if p > 0 else -p for p in sr_sum], 
                marker = (dict(color = ['green' if p > 0 else 'rgba(219, 10, 91, 1)' for p in sr_sum])),
                # text = [f'{p:.2f}' if p > 0 else '' for p in df_five.pnl_WL],
                # textposition='inside' , #none=off for now
                # textfont_size=24, # doesn't work
                # textfont_color='white' ,
                # textangle=-90, 
                orientation='h',
                xaxis='x',
                offsetgroup=1            
            ), 
            go.Bar(
                name = 'tp sl counts', 
                y = x_axes, 
                x = sr_size, 
                marker = (dict(color = 'darkcyan')),
                # text = [f'{p:.2f}' if p > 0 else '' for p in df_five.pnl_WL],
                # textposition='inside' , #none=off for now
                # textfont_size=24, # doesn't work
                # textfont_color='white' ,
                # textangle=-90, 
                orientation='h',
                xaxis='x2',
                offsetgroup=2
            )
        ],
        # SO 29046057
        layout={ 
                'xaxis': {
                            'title'     : f'TP/SP --- pnl_sum W+L (green/red) <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>'},
                'xaxis2': {
                            'title'     : f'TP/SP --- count W+L (darkcyan) <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>', 
                            'overlaying': 'x', 
                            'side'      : 'top'
                            },
                # 'yaxis': {
                #             'title'     : 'tp, sl'},
        }
    )
    fig_tpsp.update_layout(
        # title=f'tt <span style="color:darkcyan">KNOWN</span> --- <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>',
        # xaxis_title='"Total Trades" (tt) per strat in this window',
        # yaxis_title="# of strats having this many tt",
        # legend_title=f'lt {windowName}', 
        # xaxis={"dtick":1}, #force all x labels to show
        yaxis={"dtick":1}, #force all x labels to show
        # title_x=0.3, 
        showlegend = False ,
        # barmode = 'group',
                height = 1000
    )
#endregion fig_tpsp^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
#region: fig1u, fig1, fig2: tt and pnl_sum (see comments in scratch_dataframes.py)------------------
    sr_groupby_tt_W_count = df_queryResultsWinners.groupby(['tt']).size().rename('tt_W')
    sr_groupby_tt_L_count = df_queryResultsLoserds.groupby(['tt']).size().rename('tt_L')
    sr_groupby_tt_U_count = df_queryResultsAllNull.groupby(['tt']).size().rename('tt_U')
    sr_groupby_pnl_W_sum  = df_queryResultsWinners.groupby(by='tt')['pnl_sum'].sum().rename('pnl_W')
    sr_groupby_pnl_L_sum  = df_queryResultsLoserds.groupby(by='tt')['pnl_sum'].sum().rename('pnl_L')
    df_four = pd.concat([sr_groupby_tt_W_count,
                        sr_groupby_tt_L_count,
                        sr_groupby_tt_U_count,
                        sr_groupby_pnl_W_sum ,
                        sr_groupby_pnl_L_sum ],
                        axis=1)
    df_four = df_four.fillna(0)
    df_five = df_four.assign(pnl_WL = df_four.pnl_W + df_four.pnl_L)
    df_five['pnl_W'] = df_five['pnl_W'].replace([0], 1)
    df_five['pnl_L'] = df_five['pnl_L'].replace([0], 1)
    df_five['tt_W'] = df_five['tt_W'].replace([0], 1)
    df_five['tt_L'] = df_five['tt_L'].replace([0], 1)
    df_five['tt_U'] = df_five['tt_U'].replace([0], 1)
    sumsum_fiveWL_int = df_five.pnl_WL.sum()
    sumsum_fiveWL = f'{"$" if sumsum_fiveWL_int >= 0 else "-$"}{abs(sumsum_fiveWL_int):,.3f}'   

    xValue_start = df_five.index.min()
    xValue_end   = df_five.index.max()
    xValue_all   = range(xValue_start, xValue_end+1, 1)
    list_xValues = []
    for i in xValue_all:
        list_xValues.append(i)
    # for coinCount-------------------------------------------
    list_xValuesMit0 = [0] + list_xValues        
    
    fig1u = go.Figure( # tt KNOWN ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        data=[
            go.Bar(
                name = 'KNOWN', 
                x = list_xValues, 
                y = df_five.tt_U, 
                marker = (dict(color = 'darkcyan'))
            )
        ]
    )
    fig1u.update_layout(
        title=f'tt <span style="color:darkcyan">KNOWN</span> --- <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>',
        xaxis_title='"Total Trades" (tt) per strat in this window',
        yaxis_title="# of strats having this many tt",
        # legend_title=f'lt {windowName}', 
        xaxis={"dtick":1}, #force all x labels to show
        # title_x=0.3, 
        showlegend = False
    )
    fig1 = go.Figure( # tt KNOWNS, Winners, Losers ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        data=[
            go.Bar(
                name = 'KNOWN', 
                x = list_xValues, 
                y = df_five.tt_U, 
                marker = (dict(color = 'darkcyan'))
            ),
            go.Bar(
                name = 'winners', 
                x = list_xValues, 
                y = df_five.tt_W, 
                marker = (dict(color = 'green'))
            ), 
            go.Bar(
                name = 'loserds', 
                x = list_xValues, 
                y = df_five.tt_L, 
                marker = (dict(color = 'red'))
            )
        ]
    )
    fig1.update_layout(
        title=f'tt KNOWNS, Winners & Losers counts --- <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>',
        xaxis_title='"Total Trades" (tt) per strat in this window',
        yaxis_title="# of strats having this many tt",
        # legend_title=f'lt {windowName}', 
        xaxis={"dtick":1}, #force all x labels to show
        # title_x=0.3, 
        showlegend = False
    )
    fig2 = go.Figure( # tt KNOWN ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        data=[
            go.Bar(
                name = 'pos pnl', 
                x = list_xValues, 
                y = df_five.pnl_W, 
                marker = (dict(color = 'green')),
                text = [f'{p:.2f}' if p > 0 else '' for p in df_five.pnl_WL],
                textposition='inside' , #none=off for now
                textfont_size=24, # doesn't work
                textfont_color='white' ,
                textangle=-90

            ), 
            go.Bar(
                name = 'neg pnl', 
                x = list_xValues, 
                y = df_five.pnl_L*-1, # to be next to positives
                marker = (dict(color = 'red')),
                text = [f'{p:.2f}' if p < 0 else '' for p in df_five.pnl_WL],
                textposition='inside' ,
                textfont_size=24,
                textfont_color='white' ,
                textangle=-90
            )
        ]
    )
    fig2.update_layout(
        # title=f'pnl_sum: {df_five.pnl_WL.sum():.2f} --- {windowName}, {n_1}+1',
        title=f'pnl_sum: <span style="color:yellow">{sumsum_fiveWL}</span> --- <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>',
        xaxis_title='"Total Trades" (tt) per strat in this window',
        yaxis_title="+/- pnl in each tt group",
        # legend_title=f'lt {windowName}', 
        xaxis={"dtick":1}, #force all x labels to show
        # title_x=0.3, 
        showlegend = False
    )
#endregion fig1, fig2
#region: fig3: quadTrioPnl count only (see comments in scratch_dataframes2_quadTrioPnl_tpSl.py)-----
    # decided to have the pnl seprate in fig4
    sr_groupby_quadTrio_W_count = df_queryResultsWinners.groupby(['stratToUse']).size().rename('quadTrioCount_W')
    sr_groupby_quadTrio_L_count = df_queryResultsLoserds.groupby(['stratToUse']).size().rename('quadTrioCount_L')
    sr_groupby_quadTrio_U_count = df_queryResultsAllNull.groupby(['stratToUse']).size().rename('quadTrioCount_U')
    sr_groupby_quadTrioPnl_W_sum = df_queryResultsWinners.groupby(by='stratToUse')['pnl_sum'].sum().rename('quadTrioPnl_W')
    sr_groupby_quadTrioPnl_L_sum = df_queryResultsLoserds.groupby(by='stratToUse')['pnl_sum'].sum().rename('quadTrioPnl_L')
    df_quadTrio = pd.concat([
                            sr_groupby_quadTrio_W_count ,
                            sr_groupby_quadTrio_L_count ,
                            sr_groupby_quadTrio_U_count ,
                            sr_groupby_quadTrioPnl_W_sum,
                            sr_groupby_quadTrioPnl_L_sum],
                            # axis=1).sort_values(by='quadTrioCount_W', ascending=[True])
                            axis=1).sort_index(ascending=True)
    df_quadTrio = df_quadTrio.fillna(0)                    
    df_quadTrio = df_quadTrio.assign(quadTrioPnl_WL = df_quadTrio.quadTrioPnl_W + df_quadTrio.quadTrioPnl_L)
    df_quadTrio = df_quadTrio.replace([0], 1)
    strat_count_sumsum = df_quadTrio[['quadTrioCount_W','quadTrioCount_L']].sum().sum()
    strat_pnl_sumsum_int   = df_quadTrio.quadTrioPnl_WL.sum()
    strat_pnl_sumsum = f'{"$" if strat_pnl_sumsum_int >= 0 else "-$"}{abs(strat_pnl_sumsum_int):,.3f}'   
    fig3 = go.Figure( # tt strat group count ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        data=[
            go.Bar(
                name = 'KNOWNs',  
                x = df_quadTrio.index, 
                y = df_quadTrio.quadTrioCount_U, 
                marker = (dict(color = 'darkcyan')),
                text = df_quadTrio.quadTrioCount_U,
                textposition='inside' , #none=off for now
                textfont_size=24, # doesn't work
                textfont_color='white' ,
                textangle=-90, 
                showlegend = False
            ), 
            go.Bar(
                name = 'count winners',  
                x = df_quadTrio.index, 
                y = df_quadTrio.quadTrioCount_W, 
                marker = (dict(color = 'darkgreen')),
                text = df_quadTrio.quadTrioCount_W,
                textposition='inside' , #none=off for now
                textfont_size=24, # doesn't work
                textfont_color='white' ,
                textangle=-90, 
                showlegend = False, 
            ), 
            go.Bar(
                name = 'count loserds',  
                x = df_quadTrio.index, 
                y = df_quadTrio.quadTrioCount_L,
                marker = (dict(color = 'darkred')),
                text = df_quadTrio.quadTrioCount_L,
                textposition='inside' ,
                textfont_size=24,
                textfont_color='white' ,
                textangle=-90,
                showlegend = False, 
            ), 
        ],
    )
    fig3.update_layout(
        title=f'strat group count, KNOWNS, Winners, Losers <span style="color:violet">{strat_count_sumsum:,.0f}</span> --- <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>',
        xaxis_title='',
        yaxis_title="strat COUNT quad/trio",
        # legend_title=f'lt {windowName}', 
        # xaxis={"dtick":1}, #force all x labels to show
        # title_x=0.3, 
        showlegend = False,
        # legend=dict( #SO 29046057
        #     # yanchor="bottom",
        #     y=-0.5,
        #     # xanchor="left",
        #     # x=0.0,
        #     orientation="h"
        # ),
        # barmode='group'#SO 29046057
    )
#endregion fig3
#region: fig4: quadTrioPnl pnl only-----------------------------------------------------------------
    fig4 = go.Figure( # strat group pnl_sum ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
        data=[
            go.Bar(
                name = 'pnl winners',  
                x = df_quadTrio.index, 
                y = df_quadTrio.quadTrioPnl_W,
                marker = (dict(color = 'darkgreen')),
                # text = df_quadTrio.quadTrioPnl_W.map("${0:.2f}".format),
                text = [f'{p:.2f}' if p > 0 else '' for p in df_quadTrio.quadTrioPnl_W],
                textposition='inside' ,
                textfont_size=24,
                textfont_color='white' ,
                textangle=-90, 
                showlegend = False,
            ), 
            go.Bar(
                name = 'pnl loserds',  
                x = df_quadTrio.index, 
                y = df_quadTrio.quadTrioPnl_L*-1,
                marker = (dict(color = 'darkred')),
                # text = df_quadTrio.quadTrioPnl_L,
                text = [f'{p:.2f}' if p < 0 else '' for p in df_quadTrio.quadTrioPnl_L],
                textposition='inside' ,
                textfont_size=24,
                textfont_color='white' ,
                textangle=-90,
                showlegend = False
            ), 
        ],
    )
    fig4.update_layout(
        title=f'strat group pnl_sum, Winners & Losers <span style="color:yellow">{strat_pnl_sumsum}</span> --- <span style="color:orange">{windowName}</span>, <span style="color:#6698ff">{n_1}+1</span>',
        xaxis_title='',
        yaxis_title="strat pnl_sum",
    )
#endregion

    # in order to write "plotly_chart(fig)" further below here (# graph columns...), 
    # before this funciton is called, let it be a session var first, with a dummy 
    # value, so that it exists, then replace the dummy with the fig:
    if whichColumn == '1':
        st.session_state.ss_fig_wr_col1 = fig_wr
        st.session_state.ss_fig_tpsp_col1 = fig_tpsp
        st.session_state.ss_fig1u_col1 = fig1u        
        st.session_state.ss_fig1_col1 = fig1
        st.session_state.ss_fig2_col1 = fig2        
        st.session_state.ss_fig3_col1 = fig3
        st.session_state.ss_fig4_col1 = fig4
        st.session_state.ss_windowName_col1   = windowName
        st.session_state.ss_n_1_col1          = n_1
        # st.session_state.ss_coinCountGTE_col1 = coinCountGTE
        st.session_state.ss_list_xValues_col1 = list_xValuesMit0
        st.session_state.ss_showGraph_col1 = True
    elif whichColumn == '2':
        st.session_state.ss_fig_wr_col2 = fig_wr
        st.session_state.ss_fig_tpsp_col2 = fig_tpsp
        st.session_state.ss_fig1u_col2 = fig1u        
        st.session_state.ss_fig1_col2 = fig1
        st.session_state.ss_fig2_col2 = fig2        
        st.session_state.ss_fig3_col2 = fig3
        st.session_state.ss_fig4_col2 = fig4
        st.session_state.ss_windowName_col2   = windowName
        st.session_state.ss_n_1_col2          = n_1
        st.session_state.ss_list_xValues_col2 = list_xValuesMit0
        st.session_state.ss_showGraph_col2 = True
    elif whichColumn == '3':
        st.session_state.ss_fig_wr_col3 = fig_wr
        st.session_state.ss_fig_tpsp_col3 = fig_tpsp
        st.session_state.ss_fig1u_col3 = fig1u
        st.session_state.ss_fig1_col3 = fig1
        st.session_state.ss_fig2_col3 = fig2        
        st.session_state.ss_fig3_col3 = fig3
        st.session_state.ss_fig4_col3 = fig4
        st.session_state.ss_fig_tpsp = fig_tpsp
        st.session_state.ss_windowName_col3   = windowName
        st.session_state.ss_n_1_col3          = n_1
        st.session_state.ss_list_xValues_col3 = list_xValuesMit0
        st.session_state.ss_showGraph_col3 = True

# send whatever the fuck params to the main sql query to get a recordset back ======================
def fn_coinCount_dfAndSumsum(windowName, n_1, 
                             wr=0, rt=-50, pf=0, 
                             tp=2, sl=8, ttGTE=0, ttE=0, 
                             tl=-6, wl=2, 
                             stratGroup=[], coinCountGTE=0, 
                             whichOne='whichOne_fnCoin', whichColumn='whichColumn_fnCoin'):
    print( f'fn_coinCount_dfAndSumsum !@!@!@!@!@!@!@!@!@, '
           f'windowName={windowName}, n_1={n_1}, '
           f'wr={wr}, rt={rt}, pf={0}, '
           f'tp={tp}, sl={sl}, ttGTE={ttGTE}, ttE={ttE}, '
           f'tl={tl}, wl={wl}, '
           f'stratGroup={stratGroup}, coinCountGTE={coinCountGTE} '
           f'whichOne={whichOne}, whichColumn={whichColumn}) '
 )
    # ttE always coming in as list, so if both zero, send a zero to fn
    if ttE[0] == 0 and ttE[1] == 0:
        ttE = 0

    # (a) get both, first this one for coinCount...
    list_coinCountsMitPnl = fns.fn_paramsWinnersVsLosers(windowName, n_1, ttE=ttE, stratGroup=stratGroup, coinCountGTE=coinCountGTE, whichOne=whichOne, whichColumn=whichColumn)
    df_coinCountMitPnl = pd.DataFrame(list_coinCountsMitPnl, columns = [
                                                                'coin',
                                                                'coinCount',
                                                                'pnl_sum'
                                                                ]) 
    sumsum_int = df_coinCountMitPnl['pnl_sum'].sum()
    sumsum = f'{"$" if sumsum_int >= 0 else "-$"}{abs(sumsum_int):,.3f}'                                          

    # ...then (3 steps) this one with *coinCountGTE=0* to get all, but then 
    # after apply filter to just get with prevalent coins and these ttEs
    list_coinCountsAll = fns.fn_paramsWinnersVsLosers(windowName, n_1, ttE=ttE, stratGroup=[], coinCountGTE=0, whichOne=whichOne, whichColumn=whichColumn)
    # 1/3 get all---------------------------------------------------------------
    df_coinCountAll = pd.DataFrame(list_coinCountsAll, columns = [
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
    # 2/3 get only columns you want---------------------------------------------
    df_coinCountAll_just = df_coinCountAll[['stratToUse', 'coin', 'TP', 'SL', 'tt', 'pnl_sum', 'wr', 'rt', 'tl']].copy()
    sumsum_allJust_int = df_coinCountAll_just['pnl_sum'].sum()
    sumsum_allJust = f'{"$" if sumsum_allJust_int >= 0 else "-$"}{abs(sumsum_allJust_int):,.3f}'   
    # (b) 3/3 filter to just get ones with prevalent coins, SO 17071871-------------
    df_coinCount_justPrevalent = df_coinCountAll_just.loc[df_coinCountAll_just['coin'].isin(df_coinCountMitPnl['coin'])]
    sumsum_justPrevalent_int = df_coinCount_justPrevalent['pnl_sum'].sum()
    sumsum_justPrevalent = f'{"$" if sumsum_justPrevalent_int > 0 else "-$"}{abs(sumsum_justPrevalent_int):,.3f}'   
    # (a) 
    st.caption(f"sumsum: {':green' if sumsum_int > 0 else ':red'}[{sumsum}]  _sumCoinCounts: :green[{df_coinCountMitPnl['coinCount'].sum()}] _unique coins: :blue[{len(df_coinCountMitPnl.index)}]")
    df_coinCountMitPnl
    # hide for now:
    # # (b) 3/3
    # st.caption(f"individual trades for above :green[{df_coinCount_justPrevalent.shape}], _sumsum {':green' if sumsum_justPrevalent_int > 0 else ':red'}[{sumsum_justPrevalent}]")
    # df_coinCount_justPrevalent
    # # 2/3
    # st.caption(f'all coins for these tts :green[{df_coinCountAll_just.shape}], _sumsum :violet[{sumsum_allJust}] :hibiscus:')
    # df_coinCountAll_just

def fn_hideCharts(col):
    if col == '1':
        st.session_state.ss_showGraph_col1 = False
    elif col == '2':
        st.session_state.ss_showGraph_col2 = False
    elif col == '3':
        st.session_state.ss_showGraph_col3 = False

# selectbox/button columns -- st.button, st.selectbox ============================================== selectbox/buttons
# selectbox sends (whichOne, whichColumn, windowName, n_1) to showCharts(). the first one, 'whichOne', isn't being used right now
col1, col2, col3 = st.columns(3)
with col1:
    selectbox_windowN1_col1 = st.selectbox(label='window, n_1', options=fns.fn_windowsNames_from_tb_aps_list('1'), on_change=fn_hideCharts, args=('1',))
    st.button(label=str(selectbox_windowN1_col1), on_click=showCharts, args=selectbox_windowN1_col1, key='button_window_n1_col1') 
with col2:
    selectbox_windowN1_col2 = st.selectbox(label='window, n_1', options=fns.fn_windowsNames_from_tb_aps_list('2'), on_change=fn_hideCharts, args=('2',))
    st.button(label=str(selectbox_windowN1_col2), on_click=showCharts, args=selectbox_windowN1_col2, key='button_window_n1_col2') 
with col3:
    selectbox_windowN1_col3 = st.selectbox(label='window, n_1', options=fns.fn_windowsNames_from_tb_aps_list('3'), on_change=fn_hideCharts, args=('3',))
    st.button(label=str(selectbox_windowN1_col3), on_click=showCharts, args=selectbox_windowN1_col3, key='button_window_n1_col3') 

# graph columns -- st.plotly_chart(), st.number_input(), st.dataframe() ============================ graphs
col1, col2, col3 = st.columns(3)
with col1:
    if st.session_state.ss_showGraph_col1:
        # by the time these fn are called, the session var has already been assigned the fig value
        st.plotly_chart(st.session_state.ss_fig_wr_col1, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig_tpsp_col1, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig1u_col1, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig1_col1, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig2_col1, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig3_col1, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig4_col1, use_container_width=True)

        # 3 columns within this column for 3 horizontal inputs------------------
        # changing one reloads the page, hence the fn, with the new value
        st.markdown(f':gray[Most Prevalent Coins, tt1/tt2 --- ]:orange[{st.session_state.ss_windowName_col1}], :blue[{st.session_state.ss_n_1_col1}+1]')
        col1_1, col1_2, col1_3 = st.columns(3)
        with col1_1:
            numberInput_col1_coinCountMin = st.number_input(label="coinCount min", key='"key_col1_coinCount"', value=1, min_value=0, max_value=205, step=4)
        with col1_2:
            selectbox_col1_ttE1 = st.selectbox(label='tt 1', key='key_col1_tt1', options=st.session_state.ss_list_xValues_col1, index=0)
        with col1_3:
            selectbox_col1_ttE2 = st.selectbox(label='tt 2', key='key_col1_tt2', options=st.session_state.ss_list_xValues_col1, index=0)

        list_col1_ttE = [selectbox_col1_ttE1, selectbox_col1_ttE2]
        # this fn will spit out the dataframes and sumsum, so no need for session vars
        fn_coinCount_dfAndSumsum(st.session_state.ss_windowName_col1, st.session_state.ss_n_1_col1, ttE=list_col1_ttE, stratGroup=[], coinCountGTE=numberInput_col1_coinCountMin, whichOne='graph columns1', whichColumn='graph columns1')

with col2:
    if st.session_state.ss_showGraph_col2:
        st.plotly_chart(st.session_state.ss_fig_wr_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig_tpsp_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig1u_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig1_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig2_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig3_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig4_col2, use_container_width=True)
        
        st.markdown(f':gray[Most Prevalent Coins, tt1/tt2 --- ]:orange[{st.session_state.ss_windowName_col2}], :blue[{st.session_state.ss_n_1_col2}+1]')
        # 3 columns within this column for 3 horizontal inputs------------------
        col2_1, col2_2, col2_3 = st.columns(3)
        with col2_1:
            numberInput_col2_coinCountMin = st.number_input(label="coinCount min", key='"key_col2_coinCount"', value=1, min_value=0, max_value=205, step=9)
        with col2_2:
            selectbox_col2_ttE1 = st.selectbox(label='tt 1', key='key_col2_tt1', options=st.session_state.ss_list_xValues_col2, index=0)
        with col2_3:
            selectbox_col2_ttE2 = st.selectbox(label='tt 2', key='key_col2_tt2', options=st.session_state.ss_list_xValues_col2, index=0)

        list_col2_ttE = [selectbox_col2_ttE1, selectbox_col2_ttE2]
        # this fn will spit out the dataframes and sumsum, so no need for session vars
        fn_coinCount_dfAndSumsum(st.session_state.ss_windowName_col2, st.session_state.ss_n_1_col2, ttE=list_col2_ttE, stratGroup=[], coinCountGTE=numberInput_col2_coinCountMin, whichOne='graph columns2', whichColumn='graph columns2')

with col3:
    if st.session_state.ss_showGraph_col3:
        st.plotly_chart(st.session_state.ss_fig_wr_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig_tpsp_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig1u_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig1_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig2_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig3_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig4_col3, use_container_width=True)
        
        st.markdown(f':gray[Most Prevalent Coins, tt1/tt2 --- ]:orange[{st.session_state.ss_windowName_col3}], :blue[{st.session_state.ss_n_1_col3}+1]')
        # 3 columns within this column for 3 horizontal inputs------------------
        col3_1, col3_2, col3_3 = st.columns(3)
        with col3_1:
            numberInput_col3_coinCountMin = st.number_input(label="coinCount min", key='"key_col3_coinCount"', value=1, min_value=0, max_value=205, step=9)
        with col3_2:
            selectbox_col3_ttE1 = st.selectbox(label='tt 1', key='key_col3_tt1', options=st.session_state.ss_list_xValues_col3, index=0)
        with col3_3:
            selectbox_col3_ttE2 = st.selectbox(label='tt 2', key='key_col3_tt2', options=st.session_state.ss_list_xValues_col3, index=0)

        list_col3_ttE = [selectbox_col3_ttE1, selectbox_col3_ttE2]
        # this fn will spit out the dataframes and sumsum, so no need for session vars
        fn_coinCount_dfAndSumsum(st.session_state.ss_windowName_col3, st.session_state.ss_n_1_col3, ttE=list_col3_ttE, stratGroup=[], coinCountGTE=numberInput_col3_coinCountMin, whichOne='graph columns3', whichColumn='graph columns3')
st.markdown("<a target='_top'>top</div>", unsafe_allow_html=True) 