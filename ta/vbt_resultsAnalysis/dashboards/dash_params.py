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


if 'ss_windowName_col1'      not in st.session_state: st.session_state.ss_windowName_col1      = 'waitingOn_windowName'
if 'ss_n_1_col1'             not in st.session_state: st.session_state.ss_n_1_col1             = 'waitingOn_n_1'
# if 'ss_coinCountGTE_col1'    not in st.session_state: st.session_state.ss_coinCountGTE_col1    = 'waitingOn_coinCountGTE'
if 'ss_coinCountSumsum_col1' not in st.session_state: st.session_state.ss_coinCountSumsum_col1 = 'waitingOn_coinCountSumsum'

if 'ss_list_xValues' not in st.session_state: st.session_state.ss_list_xValues = [1,2,3]

# if 'ss_df_coinCountMitPnl_col1' not in st.session_state: st.session_state.ss_df_coinCountMitPnl_col1 = 'waitingOnDfMitPnl'
# if 'ss_df_coinCountAll_col1'    not in st.session_state: st.session_state.ss_df_coinCountAll_col1    = 'waitingOnDfAll'


def showCharts(whichOne, whichColumn, windowName, n_1):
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

#region: fig1, fig2: tt and pnl_sum (see comments in scratch_dataframes.py)-------------------------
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

    xValue_start = df_five.index.min()
    xValue_end   = df_five.index.max()
    xValue_all   = range(xValue_start, xValue_end+1, 1)
    list_xValues = []
    for i in xValue_all:
        list_xValues.append(i)
    # for coinCount
    list_xValuesMit0 = [0] + list_xValues    
    st.session_state.ss_list_xValues = list_xValuesMit0
    
    fig1u = go.Figure(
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
        title=f'tt KNOWN - {windowName}, {n_1}+1',
        xaxis_title='"Total Trades" (tt) per strat in this window',
        yaxis_title="# of strats having this many tt",
        # legend_title=f'lt {windowName}', 
        xaxis={"dtick":1}, #force all x labels to show
        # title_x=0.3, 
        showlegend = False
    )
    fig1 = go.Figure(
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
        title=f'tt - {windowName}, {n_1}+1',
        xaxis_title='"Total Trades" (tt) per strat in this window',
        yaxis_title="# of strats having this many tt",
        # legend_title=f'lt {windowName}', 
        xaxis={"dtick":1}, #force all x labels to show
        # title_x=0.3, 
        showlegend = False
    )
    fig2 = go.Figure(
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
        title=f'pnl_sum: {df_five.pnl_WL.sum():.2f} --- {windowName}, {n_1}+1',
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
                            axis=1)
    df_quadTrio = df_quadTrio.fillna(0)                    
    df_quadTrio = df_quadTrio.assign(quadTrioPnl_WL = df_quadTrio.quadTrioPnl_W + df_quadTrio.quadTrioPnl_L)
    df_quadTrio = df_quadTrio.replace([0], 1)
    strat_count_sumsum = df_quadTrio[['quadTrioCount_W','quadTrioCount_L']].sum().sum()
    strat_pnl_sumsum   = df_quadTrio.quadTrioPnl_WL.sum()
    fig3 = go.Figure(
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
                # yaxis='y', #SO 29046057
                # offsetgroup=1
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
                # yaxis='y2', 
                # offsetgroup=3
            ), 
        ],
        # SO 29046057
        # layout={ 
        #         'yaxis': {
        #                     'title': 'strat COUNT quad/trio'},
        #         'yaxis2': {
        #                     'title': 'strat pnl_sum', 
        #                     'overlaying': 'y', 
        #                     'side': 'right'
        #                     }
        # }
    )
    fig3.update_layout(
        title=f'strat group count ({strat_count_sumsum:.0f})  --- {windowName}, {n_1}+1',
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
    fig4 = go.Figure(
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
        title=f'strat group pnl_sum (${strat_pnl_sumsum:.2f}) --- {windowName}, {n_1}+1',
        xaxis_title='',
        yaxis_title="strat pnl_sum",
    )

#endregion

    # in order to write "plotly_chart(fig)" further below here (# graph columns...), 
    # before this funciton is called, let it be a session var first, with a dummy 
    # value, so that it exists, then replace the dummy with the fig:
    if whichColumn == '1':
        st.session_state.ss_fig1u_col1 = fig1u        
        st.session_state.ss_fig1_col1 = fig1
        st.session_state.ss_fig2_col1 = fig2        
        st.session_state.ss_fig3_col1 = fig3
        st.session_state.ss_fig4_col1 = fig4
        st.session_state.ss_windowName_col1   = windowName
        st.session_state.ss_n_1_col1          = n_1
        # st.session_state.ss_coinCountGTE_col1 = coinCountGTE
        st.session_state.ss_showGraph_col1 = True
    elif whichColumn == '2':
        st.session_state.ss_showGraph_col2 = True
        st.session_state.ss_fig1u_col2 = fig1u        
        st.session_state.ss_fig1_col2 = fig1
        st.session_state.ss_fig2_col2 = fig2        
        st.session_state.ss_fig3_col2 = fig3
        st.session_state.ss_fig4_col2 = fig4
    elif whichColumn == '3':
        st.session_state.ss_showGraph_col3 = True
        st.session_state.ss_fig1u_col3 = fig1u        
        st.session_state.ss_fig1_col3 = fig1
        st.session_state.ss_fig2_col3 = fig2        
        st.session_state.ss_fig3_col3 = fig3
        st.session_state.ss_fig4_col3 = fig4





def fn_coinCount_dfAndSumsum(windowName, n_1, ttE=0, coinCountGTE=0):
    
    # ttE always coming in as list, so if both zero, send a zero to fn
    if ttE[0] == 0 and ttE[1] == 0:
        ttE = 0

    # get both, first this one for coinCount...
    list_coinCountsMitPnl = fns.fn_paramsWinnersVsLosers(windowName, n_1, ttE=ttE, coinCountGTE=coinCountGTE)
    df_coinCountMitPnl = pd.DataFrame(list_coinCountsMitPnl, columns = [
                                                                'coin',
                                                                'coinCount',
                                                                'pnl_sum'
                                                                ]) 
    st.write('sumsum:', df_coinCountMitPnl['pnl_sum'].sum(), '___sumCoinCounts:', 
                        df_coinCountMitPnl['coinCount'].sum(), '___shape', df_coinCountMitPnl.shape)
    
    df_coinCountMitPnl

    # ...then (3 steps )this one with coinCountGTE=0 to get all, but then after apply filter
    # to just get with prevalent coins and these ttEs
    list_coinCountsAll = fns.fn_paramsWinnersVsLosers(windowName, n_1, ttE=ttE, coinCountGTE=0)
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
    df_coinCountAll_just = df_coinCountAll[['stratToUse', 'coin', 'TP', 'SL', 'pnl_sum', 'tt', 'wr', 'rt', 'tl']].copy()
    st.write('rows of all:::', df_coinCountAll_just.shape, '____sumsum', df_coinCountAll_just['pnl_sum'].sum())
    df_coinCountAll_just

    # 3/3 filter to just get ones with prevalent coins--------------------------
    # list_coinCountsAll.query 
    # the coins to filter by: 
    # st.write("df_coinCountMitPnl['coin']", df_coinCountMitPnl['coin'])
    # st.write("df_coinCountMitPnl['coin'].tolist()", df_coinCountMitPnl['coin'].tolist())
    list_prevalentCoins = df_coinCountMitPnl['coin'].tolist()
    # df                  .loc[df                   ['column_name'].isin(some_values)]
    df_coinCountAll_just.loc[df_coinCountAll_just['coin'].isin(list_prevalentCoins)]
    # df_coinCountAll_just = df_coinCountAll_just in df_coinCountMitPnl['coin']
    st.write('rows of all:::', df_coinCountAll_just.shape, '____sumsum', df_coinCountAll_just['pnl_sum'].sum())

    # # st.session_state.ss_coinCountSumsum_col1 = sumsum_coinCount_int
    # # # print(df_coinCountMitPnl['coin'])
    # # # return df_coinCountMitPnl['coin']
    # # st.session_state.ss_coinCountSumsum_col1
    # # st.session_state.ss_df_coinCountMitPnl_col1
    # # # print(type(st.session_state.ss_df_coinCountAll_col1))
    # sumsum--------------------------------------------------------------------
    # df_coinCountMitPnl['pnl_sum'].sum()
    # coinCount-----------------------------------------------------------------
    # df_coinCountMitPnl
    # all of prevalent coins only-----------------------------------------------




# button columns -- st.button
col1, col2, col3 = st.columns(3)
with col1:
    # tt
    st.button(label='725,6', on_click=showCharts, args=('whichOne', '1', '725', '6'), key='725_6_col1') 
    st.button(label='804,6', on_click=showCharts, args=('whichOne', '1', '804', '6'), key='804_6_col1')
    st.button(label='814,6', on_click=showCharts, args=('whichOne', '1', '814', '6'), key='814_6_col1')
with col2:
    st.button(label='725,6', on_click=showCharts, args=('whichOne', '2', '725', '6'), key='725_6_col2') 
    st.button(label='804,6', on_click=showCharts, args=('whichOne', '2', '804', '6'), key='804_6_col2')
    st.button(label='814,6', on_click=showCharts, args=('whichOne', '2', '814', '6'), key='814_6_col2')
with col3:
    st.button(label='725,6', on_click=showCharts, args=('whichOne', '3', '725', '6'), key='725_6_col3') 
    st.button(label='804,6', on_click=showCharts, args=('whichOne', '3', '804', '6'), key='804_6_col3')
    st.button(label='814,6', on_click=showCharts, args=('whichOne', '3', '814', '6'), key='814_6_col3')


# graph columns -- st.plotly_chart(), st.number_input(), st.dataframe()
col1, col2, col3 = st.columns(3)
with col1:
    st.session_state.ss_showGraph_col1
    if st.session_state.ss_showGraph_col1:
        # st.plotly_chart(st.session_state.ss_fig1u_col1, use_container_width=True)
        # st.plotly_chart(st.session_state.ss_fig1_col1, use_container_width=True)        
        # st.plotly_chart(st.session_state.ss_fig2_col1, use_container_width=True)
        # st.plotly_chart(st.session_state.ss_fig3_col1, use_container_width=True)
        # st.plotly_chart(st.session_state.ss_fig4_col1, use_container_width=True)

        # 3 columns within this column for 3 horizontal inputs------------------
        col1_1, col1_2, col1_3 = st.columns(3)
        with col1_1:
            numberInput_coinCountMin = st.number_input("coinCount min", key="key_coinCount", 
                                                        value=1, 
                                                        min_value=0, max_value=None, step=2, 
                                                        label_visibility="visible", 
                                                        on_change=None)
        with col1_2:
            selectbox_ttE1 = st.selectbox(label='tt 1', 
                                            options=st.session_state.ss_list_xValues, index=0, on_change=None)#

        with col1_3:
            numberInput_ttE2 = st.number_input("tt 2", key="key_ttE2", 
                                                        value=0, 
                                                        min_value=0, max_value=None, step=1, 
                                                        label_visibility="visible", 
                                                        on_change=None)

        list_ttE = [selectbox_ttE1, numberInput_ttE2]
        # this fn will spit out the dataframes and sumsum, so no need for session vars
        fn_coinCount_dfAndSumsum(st.session_state.ss_windowName_col1, st.session_state.ss_n_1_col1, 
                                    ttE=list_ttE, coinCountGTE=numberInput_coinCountMin)


with col2:

    if st.session_state.ss_showGraph_col2:
        st.plotly_chart(st.session_state.ss_fig1u_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig1_col2, use_container_width=True)        
        st.plotly_chart(st.session_state.ss_fig2_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig3_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig4_col2, use_container_width=True)
with col3:
    if st.session_state.ss_showGraph_col3:
        st.plotly_chart(st.session_state.ss_fig1u_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig1_col3, use_container_width=True)        
        st.plotly_chart(st.session_state.ss_fig2_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig3_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig4_col3, use_container_width=True)