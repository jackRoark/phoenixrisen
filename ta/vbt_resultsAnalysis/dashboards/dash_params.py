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
if 'ss_fig1_col1'      not in st.session_state: st.session_state.ss_ss_fig1_col1   = False
if 'ss_fig1_col2'      not in st.session_state: st.session_state.ss_ss_fig1_col2   = False
if 'ss_fig1_col3'      not in st.session_state: st.session_state.ss_ss_fig1_col3   = False

def showCharts(whichOne, whichColumn, windowName, n_1):
    list_recordSetWinners = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=1)
    # if you run the sql in the pd.DataFrame
    # sql_paramsWinnersVsLosers= fns.fn_paramsWinnersVsLosers(windowName, n_1) 
    list_recordSetLosers = fns.fn_paramsWinnersVsLosers(windowName, n_1, wl=0)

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
    # print(type(df_groupedDF_tt_W))
    df_groupedDF_tt_W.columns = ['tt_W']
    # print(f'804_____df_groupedDF_tt_W:::\n\n{df_groupedDF_tt_W}')

    df_groupedDF_tt_L = df_queryResultsLosers.groupby(['tt']).size()
    df_groupedDF_tt_L.columns = [ 'tt_L']
    # print('804_____df_groupedDF_tt_L:::\n\n', df_groupedDF_tt_L)

    df_both = pd.concat([df_groupedDF_tt_W, df_groupedDF_tt_L], axis=1)
    # df_both.set_index([pd.Index([0, 1, 2, 3, 4, 5, 6])])
    df_both.columns = ['tt_W', 'tt_L']
    # print(df_both.tt_W)
    # print(df_both.tt_L)
    # print(df_both)
    # print(df_both.index)

    xValue_start = df_both.index.min()
    xValue_end   = df_both.index.max()
    xValue_all   = range(xValue_start, xValue_end+1, 1)
    list_xValues = []
    for i in xValue_all:
        list_xValues.append(i)
    # print(list_xValues)
    fig1 = go.Figure(
        data=[
            go.Bar(
                name = 'winners', 
                x = list_xValues, 
                y = df_both.tt_W, 
                marker = (dict(color = 'green'))
            ), 
            go.Bar(
                name = 'loserds', 
                x = list_xValues, 
                y = df_both.tt_L, 
                marker = (dict(color = 'red'))
            )
        ]
    )
    fig1.update_layout(
        title=f'{windowName}, {n_1}+1',
        xaxis_title='"Total Trades" (tt) per strat in this window',
        yaxis_title="# of strats having this many tt",
        # legend_title=f'lt {windowName}', 
        yaxis={"dtick":1} #force all x labels to show
    )
    # in order to write "plotly_chart(fig)" before this funciton is called in the 
    # if statement outside of this fn, below, let it be a session var first
    if whichColumn == '1':
        st.session_state.ss_showGraph_col1 = True
        st.session_state.ss_fig1_col1 = fig1
    elif whichColumn == '2':
        st.session_state.ss_showGraph_col2 = True
        st.session_state.ss_fig1_col2 = fig1
    elif whichColumn == '3':
        st.session_state.ss_showGraph_col3 = True
        st.session_state.ss_fig1_col3 = fig1

# button columns
col1, col2, col3 = st.columns(3)
with col1:
    st.button(label='725,7', on_click=showCharts, args=('whichOne', '1', '725', '7'), key='725_7_col1') 
    st.button(label='814,7', on_click=showCharts, args=('whichOne', '1', '804', '7'), key='804_7_col1')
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
with col2:
    if st.session_state.ss_showGraph_col2:
        st.plotly_chart(st.session_state.ss_fig1_col2, use_container_width=True)
with col3:
    if st.session_state.ss_showGraph_col3:
        st.plotly_chart(st.session_state.ss_fig1_col3, use_container_width=True)
