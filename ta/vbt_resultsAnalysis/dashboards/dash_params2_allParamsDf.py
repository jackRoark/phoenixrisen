# see notes: outline of dash_params.py
import sys
from pathlib import Path
sys.path.append(str(Path(__file__).resolve().parents[1] / '4+1_flask')) #sql includes
import fns_n_1_project as fns
import pandas as pd
import streamlit as st
st.set_page_config(layout="wide")
import plotly.graph_objects as go
from plotly.subplots import make_subplots

# st.write("sessionState top of page::", st.session_state)

if 'ss_showForm_left' not in st.session_state: st.session_state.ss_showForm_left = False
if 'ss_showForm_rght' not in st.session_state: st.session_state.ss_showForm_rght = False
# if 'ss_tt_left'       not in st.session_state: st.session_state.ss_tt_left      = []
# if 'ss_tt_rght'       not in st.session_state: st.session_state.ss_tt_rght      = []
if 'ss_df_results_ohnePf_left' not in st.session_state: st.session_state.ss_df_results_ohnePf_left   = 'waitingOnDf_left'
if 'ss_df_results_ohnePf_rght' not in st.session_state: st.session_state.ss_df_results_ohnePf_rght   = 'waitingOnDf_rght'
# if 'ss_stratGroup_left' not in st.session_state: st.session_state.ss_stratGroup    = 'waitingOnDf_left'
# if 'ss_stratGroup_rght' not in st.session_state: st.session_state.ss_stratGroup    = 'waitingOnDf_rght'

if 'ss_windowName_left' not in st.session_state: st.session_state.ss_windowName_left = 'waitingOn_windowName_left'
if 'ss_windowName_rght' not in st.session_state: st.session_state.ss_windowName_rght = 'waitingOn_windowName_rght'
if 'ss_n_1_left'        not in st.session_state: st.session_state.ss_n_1_left        = 'waitingOn_n_1_left'
if 'ss_n_1_rght'        not in st.session_state: st.session_state.ss_n_1_rght        = 'waitingOn_n_1_rght'
# if 'ss_tt_left_REFINE'  not in st.session_state: st.session_state.ss_tt_left_REFINE = [7,8]

# first, called from clicked button ================================================================
# show the form elements wiht the options for this window/n1
def fn_resultsForThisWindowN1(whichOne, whichColumn, windowName, n_1, #<--4 req here
                                                wr=0, rt=-50, pf=0, 
                                                tp=[], sl=[], ttGTE=0, ttE=0, 
                                                tl=-6, wl=2, 
                                                stratGroup=0, coinCountGTE=0):
    # get recordSet from sql query 
    list_results = fns.fn_paramsWinnersVsLosers(windowName, n_1,  #<--2 req here
                                                wr=0, rt=-50, pf=0, 
                                                tp=tp, sl=sl, ttGTE=0, ttE=ttE, 
                                                tl=-6, wl=2, 
                                                stratGroup=0, coinCountGTE=0, 
                                                whichOne=whichOne, whichColumn=whichColumn)
    # assign col names to all that were returned
    df_results = pd.DataFrame(list_results, columns = [ 'stratName',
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
    # get only columns you want, in order you want
    df_results_ohnePf = df_results[['coin', 'stratToUse', 'TP', 'SL', 'pnl_sum', 'tt', 'wr', 'rt', 'tl']].copy()

    # ORIGINAL data for form elements --------------------------------------------------------------
    sr_tt         = df_results_ohnePf['tt'        ].drop_duplicates().sort_values()
    sr_stratGroup = df_results_ohnePf['stratToUse'].drop_duplicates().sort_values()
    sr_tp         = df_results_ohnePf['TP'        ].drop_duplicates().sort_values()
    sr_sl         = df_results_ohnePf['SL'        ].drop_duplicates().sort_values()

    # lift the veil on corresponding col
    if whichColumn == 'left':
        st.session_state.ss_tt_left         = sr_tt
        st.session_state.ss_stratGroup_left = sr_stratGroup
        st.session_state.ss_tp_left         = sr_tp
        st.session_state.ss_sl_left         = sr_sl
        st.session_state.ss_windowName_left = windowName
        st.session_state.ss_n_1_left        = n_1
        st.session_state.ss_showForm_left   = True
    elif whichColumn == 'right':
        st.session_state.ss_tt_rght         = sr_tt 
        st.session_state.ss_stratGroup_rght = sr_stratGroup
        st.session_state.ss_tp_rght         = sr_tp
        st.session_state.ss_sl_rght         = sr_sl
        st.session_state.ss_windowName_rght = windowName
        st.session_state.ss_n_1_rght        = n_1
        st.session_state.ss_showForm_rght   = True
    else:
        return 'error left right'
    whichColumn

# a second fn coming from within the 'showForm = true' block ======================================= 
# change the dataframe
def fn_refineResults(whichOne, whichColumn, windowName, n_1, #<--4 req here
                                                wr=0, rt=-50, pf=0, 
                                                tp=[], sl=[], ttGTE=0, ttE=0, 
                                                tl=-6, wl=2, 
                                                stratGroup=0, coinCountGTE=0):
    list_results = fns.fn_paramsWinnersVsLosers(windowName, n_1,  #<--2 req here
                                                wr=wr, rt=rt, pf=pf, 
                                                tp=tp, sl=sl, ttGTE=ttGTE, ttE=ttE, 
                                                tl=tl, wl=wl, 
                                                stratGroup=stratGroup, coinCountGTE=coinCountGTE, 
                                                whichOne=whichOne, whichColumn=whichColumn)
    df_results = pd.DataFrame(list_results, columns = [ 'stratName',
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
    df_results_ohnePf = df_results[['coin', 'stratToUse', 'TP', 'SL', 'pnl_sum', 'tt', 'wr', 'rt', 'tl']].copy()
    # REFINED data for dataframe -------------------------------------------------------------------
    st.session_state.ss_df_results_ohnePf_left = df_results_ohnePf

def fn_hideForm():
    st.session_state.ss_showForm_left = False
    st.session_state.ss_showForm_rght = False

# select params ====================================================================================
# first select window/n1 in order to populate the rest
selectbox_windowN1_left = st.selectbox(label='window, n_1', options=fns.fn_windowsNames_from_tb_aps_list('left'), on_change=fn_hideForm)
st.button(label=str(selectbox_windowN1_left), on_click=fn_resultsForThisWindowN1, args=selectbox_windowN1_left, key='button_window_n1_left') 

if st.session_state.ss_showForm_left:
    # then show/populate the rest of the params
    # numberInput_col1_coinCountMin = st.number_input(label="coinCount min", key='"key_col1_coinCount"', value=1, min_value=0, max_value=205, step=4)
    multiselect_tt = st.multiselect('TTs', st.session_state.ss_tt_left, key='multiselect_tt_left')
    multiselect_tp = st.multiselect('TPs', st.session_state.ss_tp_left, key='multiselect_tp_left')
    multiselect_sl = st.multiselect('SLs', st.session_state.ss_sl_left, key='multiselect_sl_left')
    button_submit = st.button(label='submit all', on_click=fn_refineResults, 
                              args=('refineLeft', 'left', st.session_state.ss_windowName_left, st.session_state.ss_n_1_left), 
                              kwargs=dict(ttE=multiselect_tt, tp=multiselect_tp, sl=multiselect_sl), 
                              key='key_button_submit')

    # show dataframe LEFT ``````````````````````````````````````````````````````````````````````````
    st.session_state.ss_df_results_ohnePf_left










# st.write("sessionState bottom of page::", st.session_state)





# colLeft, colRight = st.columns(2)
# with colLeft:    
#     pass
#     colLeft_1, colLeft_2, colLeft_3 = st.columns(3)
#     with colLeft_1: 
#         pass
#     with colLeft_2:
#         pass
#     with colLeft_3:
#         pass
# with colRight:
#     colRight_1, colRight_2, colRight_3 = st.columns(3)
#     with colRight_1:
#         selectbox_windowN1_col2 = st.selectbox(label='window, n_1', options=fns.fn_windowsNames_from_tb_aps_list('2'))
#         pass
#     with colRight_2:
#         st.caption('click!')
#         st.button(label=str(selectbox_windowN1_col2), on_click=fn_resultsForThisWindowN1, args=selectbox_windowN1_col2, key='button_window_n1_col2') 
#         pass
#     with colRight_3:
#         pass
