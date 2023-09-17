import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask'))
import fns_n_1_project as fns
import pandas as pd
import streamlit as st
st.set_page_config(layout="wide")
# import matplotlib.pyplot as plt
import plotly.graph_objects as go

# if 'ss_showGraph'       not in st.session_state: st.session_state.ss_showGraph       = False
if 'ss_showGraph_col1' not in st.session_state: st.session_state.ss_showGraph_col1 = False
if 'ss_showGraph_col2' not in st.session_state: st.session_state.ss_showGraph_col2 = False
if 'ss_showGraph_col3' not in st.session_state: st.session_state.ss_showGraph_col3 = False
if 'ss_fig1_col1'      not in st.session_state: st.session_state.ss_fig1_col1   = False
if 'ss_fig1_col2'      not in st.session_state: st.session_state.ss_fig1_col2   = False
if 'ss_fig1_col3'      not in st.session_state: st.session_state.ss_fig1_col3   = False
if 'ss_fig2_col1'      not in st.session_state: st.session_state.ss_fig2_col1   = False
if 'ss_fig2_col2'      not in st.session_state: st.session_state.ss_fig2_col2   = False
if 'ss_fig2_col3'      not in st.session_state: st.session_state.ss_fig2_col3   = False

def showCharts(whichOne, whichColumn, windowName, n_1):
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

    sr_groupby_tt_W_count = df_queryResultsWinners.groupby(['tt']).size().rename('tt_W')
    sr_groupby_tt_L_count = df_queryResultsLoserds.groupby(['tt']).size().rename('tt_L')
    sr_groupby_pnl_W_sum  = df_queryResultsWinners.groupby(by='tt')['pnl_sum'].sum().rename('pnl_W')
    sr_groupby_pnl_L_sum  = df_queryResultsLoserds.groupby(by='tt')['pnl_sum'].sum().rename('pnl_L')
    df_four = pd.concat([sr_groupby_tt_W_count,
                        sr_groupby_tt_L_count,
                        sr_groupby_pnl_W_sum ,
                        sr_groupby_pnl_L_sum ],
                        axis=1)

    # see comments in scratch_dataframes.py
    df_four = df_four.fillna(0)
    df_five = df_four.assign(pnl_WL = df_four.pnl_W + df_four.pnl_L)
    df_five['pnl_W'] = df_five['pnl_W'].replace([0], 1)
    df_five['pnl_L'] = df_five['pnl_L'].replace([0], 1)

    xValue_start = df_five.index.min()
    xValue_end   = df_five.index.max()
    xValue_all   = range(xValue_start, xValue_end+1, 1)
    list_xValues = []
    for i in xValue_all:
        list_xValues.append(i)
    fig1 = go.Figure(
        data=[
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
        title_x=0.3, 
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
        title_x=0.3, 
        showlegend = False
    )
    # in order to write "plotly_chart(fig)" below here, before this funciton is 
    # called, let it be a session var first, so that it exists
    if whichColumn == '1':
        st.session_state.ss_showGraph_col1 = True
        st.session_state.ss_fig1_col1 = fig1
        st.session_state.ss_fig2_col1 = fig2
    elif whichColumn == '2':
        st.session_state.ss_showGraph_col2 = True
        st.session_state.ss_fig1_col2 = fig1
        st.session_state.ss_fig2_col2 = fig2
    elif whichColumn == '3':
        st.session_state.ss_showGraph_col3 = True
        st.session_state.ss_fig1_col3 = fig1
        st.session_state.ss_fig2_col3 = fig2

# button columns
col1, col2, col3 = st.columns(3)
with col1:
    # tt
    st.button(label='725,7', on_click=showCharts, args=('whichOne', '1', '725', '7'), key='725_7_col1') 
    st.button(label='804,7', on_click=showCharts, args=('whichOne', '1', '804', '7'), key='804_7_col1')
    st.button(label='814,7', on_click=showCharts, args=('whichOne', '1', '814', '7'), key='814_7_col1')
with col2:
    st.button(label='725,7', on_click=showCharts, args=('whichOne', '2', '725', '7'), key='725_7_col2') 
    st.button(label='804,7', on_click=showCharts, args=('whichOne', '2', '804', '7'), key='804_7_col2')
    st.button(label='814,7', on_click=showCharts, args=('whichOne', '2', '814', '7'), key='814_7_col2')
with col3:
    st.button(label='725,7', on_click=showCharts, args=('whichOne', '3', '725', '7'), key='725_7_col3') 
    st.button(label='814,7', on_click=showCharts, args=('whichOne', '3', '804', '7'), key='804_7_col3')
    st.button(label='814,7', on_click=showCharts, args=('whichOne', '3', '814', '7'), key='814_7_col3')


# graph columns
col1, col2, col3 = st.columns(3)
with col1:
    if st.session_state.ss_showGraph_col1:
        st.plotly_chart(st.session_state.ss_fig1_col1, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig2_col1, use_container_width=True)
with col2:
    if st.session_state.ss_showGraph_col2:
        st.plotly_chart(st.session_state.ss_fig1_col2, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig2_col2, use_container_width=True)
with col3:
    if st.session_state.ss_showGraph_col3:
        st.plotly_chart(st.session_state.ss_fig1_col3, use_container_width=True)
        st.plotly_chart(st.session_state.ss_fig2_col3, use_container_width=True)
