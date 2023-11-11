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
#region: sidebar fixes css
st.markdown(f'<style>' +
            f'P{{font-size: 13px}}                                       ' +
            f'div[data-testid="stVerticalBlock"]{{   gap:0px;      }}    ' +
            f'</style>'
, unsafe_allow_html=True) 
# endregion

# st.write("sessionState top of page::", st.session_state)

if 'ss_showForm_left' not in st.session_state: st.session_state.ss_showForm_left = False
if 'ss_showForm_rght' not in st.session_state: st.session_state.ss_showForm_rght = False
if 'ss_showDF_left'   not in st.session_state: st.session_state.ss_showDF_left   = True
if 'ss_showDF_rght'   not in st.session_state: st.session_state.ss_showDF_rght   = True
# if 'ss_tt_left'       not in st.session_state: st.session_state.ss_tt_left      = []
# if 'ss_tt_rght'       not in st.session_state: st.session_state.ss_tt_rght      = []
# if 'ss_df_results_ohnePf_left' not in st.session_state: st.session_state.ss_df_results_ohnePf_left   = 'waitingOnDf_left'
# if 'ss_df_results_ohnePf_rght' not in st.session_state: st.session_state.ss_df_results_ohnePf_rght   = 'waitingOnDf_rght'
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
                                                wr=[], rt=-50, pf=0, 
                                                tp=[], sl=[], ttGTE=0, ttE=0, 
                                                tl=-6, wl=2, 
                                                stratGroup=[], coinCountGTE=0, 
                                                coins=[]):
    # get recordSet from sql query 
    list_results = fns.fn_paramsWinnersVsLosers(windowName, n_1,  #<--2 req here
                                                wr=wr, rt=-50, pf=0, 
                                                tp=tp, sl=sl, ttGTE=0, ttE=ttE, 
                                                tl=-6, wl=2, 
                                                stratGroup=stratGroup, coinCountGTE=0, 
                                                whichOne=whichOne, whichColumn=whichColumn, 
                                                coins=coins)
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
    sr_wr         = df_results_ohnePf['wr'        ].drop_duplicates().sort_values()
    sr_tp         = df_results_ohnePf['TP'        ].drop_duplicates().sort_values()
    sr_sl         = df_results_ohnePf['SL'        ].drop_duplicates().sort_values()
    sr_tt         = df_results_ohnePf['tt'        ].drop_duplicates().sort_values()
    sr_stratGroup = df_results_ohnePf['stratToUse'].drop_duplicates().sort_values()
    sr_coins      = df_results_ohnePf['coin'      ].drop_duplicates().sort_values()

    # lift the veil on corresponding col
    if whichColumn == 'left':
        st.session_state.ss_windowName_left         = windowName
        st.session_state.ss_n_1_left                = n_1
        st.session_state.ss_df_results_ohnePf_left  = df_results_ohnePf
        st.session_state.ss_pnl_sumsum_left         = df_results_ohnePf['pnl_sum'].sum()
        st.session_state.ss_pnl_sumsum_left_refined = df_results_ohnePf['pnl_sum'].sum()
        st.session_state.ss_pnl_size___left         = df_results_ohnePf['pnl_sum'].size
        st.session_state.ss_pnl_size___left_refined = df_results_ohnePf['pnl_sum'].size

        st.session_state.ss_wr_left         = sr_wr

        st.session_state.ss_tp_left         = sr_tp
        st.session_state.ss_sl_left         = sr_sl
        st.session_state.ss_tt_left         = sr_tt

        st.session_state.ss_stratGroup_left = sr_stratGroup
        st.session_state.ss_coins_left      = sr_coins
        st.session_state.ss_showForm_left   = True
        st.session_state.ss_showDF_left     = True
    elif whichColumn == 'rght':
        st.session_state.ss_windowName_rght        = windowName
        st.session_state.ss_n_1_rght               = n_1
        st.session_state.ss_df_results_ohnePf_rght = df_results_ohnePf

        st.session_state.ss_wr_rght         = sr_wr

        st.session_state.ss_tp_rght         = sr_tp
        st.session_state.ss_sl_rght         = sr_sl
        st.session_state.ss_tt_rght         = sr_tt 

        st.session_state.ss_stratGroup_rght = sr_stratGroup
        st.session_state.ss_showForm_rght   = True
        st.session_state.ss_showDF_rght     = True
    else:
        return 'error left rght'

# a second fn coming from within the 'showForm = true' block ======================================= 
# change the dataframe
def fn_refineResults(whichOne, whichColumn, windowName, n_1, #<--4 req here
                                                wr=[], rt=-50, pf=0, 
                                                tp=[], sl=[], ttGTE=0, ttE=0, 
                                                tl=-6, wl=2, 
                                                stratGroup=[], coinCountGTE=0, 
                                                coins=[]):
    list_results = fns.fn_paramsWinnersVsLosers(windowName, n_1,  #<--2 req here
                                                wr=wr, rt=rt, pf=pf, 
                                                tp=tp, sl=sl, ttGTE=ttGTE, ttE=ttE, 
                                                tl=tl, wl=wl, 
                                                stratGroup=stratGroup, coinCountGTE=coinCountGTE, 
                                                whichOne=whichOne, whichColumn=whichColumn,
                                                coins=coins)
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
    # https://github.com/streamlit/streamlit/issues/5864#issuecomment-1357203059
    df_results_ohnePf["rt"] = pd.to_numeric(df_results_ohnePf["rt"])
    # REFINED data for dataframe -------------------------------------------------------------------
    st.session_state.ss_df_results_ohnePf_left  = df_results_ohnePf
    st.session_state.ss_pnl_sumsum_left_refined = df_results_ohnePf['pnl_sum'].sum()
    st.session_state.ss_pnl_size___left_refined = df_results_ohnePf['pnl_sum'].size
    # show the df again
    if whichColumn == 'left':
        st.session_state.ss_showDF_left = True
    elif whichColumn == 'rght':
        st.session_state.ss_showDF_rght = True



def fn_hideForm(col):
    if col == 'left':
        st.session_state.ss_showForm_left = False
    elif col == 'rght':
        st.session_state.ss_showForm_rght = False
def fn_hideDF(col):
    if col == 'left':
        st.session_state.ss_showDF_left = False
    elif col == 'rght':
        st.session_state.ss_showDF_rght = False
# select params ====================================================================================
# first select window/n1 in order to populate the rest
selectbox_windowN1_left = st.selectbox(label='window, n_1', options=fns.fn_windowsNames_from_tb_aps_list('left'), on_change=fn_hideForm, args=('left',))
st.button(label=str(selectbox_windowN1_left), on_click=fn_resultsForThisWindowN1, args=selectbox_windowN1_left, key='button_window_n1_left') 

if st.session_state.ss_showForm_left:
    # then show/populate the rest of the params
    # numberInput_col1_coinCountMin = st.number_input(label="coinCount min", key='"key_col1_coinCount"', value=1, min_value=0, ma, on_change=fn_hideDFx_value=205, step=4)
    multiselect_tt         = st.multiselect('TTs',         st.session_state.ss_tt_left,         key='multiselect_tt_left'        , on_change=fn_hideDF, args=('left',))
    multiselect_tp         = st.multiselect('TPs',         st.session_state.ss_tp_left,         key='multiselect_tp_left'        , on_change=fn_hideDF, args=('left',))
    multiselect_sl         = st.multiselect('SLs',         st.session_state.ss_sl_left,         key='multiselect_sl_left'        , on_change=fn_hideDF, args=('left',))
    multiselect_wr         = st.multiselect('WRs',         st.session_state.ss_wr_left,         key='multiselect_wr_left'        , on_change=fn_hideDF, args=('left',))
    multiselect_stratGroup = st.multiselect('stratGroups', st.session_state.ss_stratGroup_left, key='multiselect_stratGroup_left', on_change=fn_hideDF, args=('left',))
    multiselect_coins      = st.multiselect('coins',       st.session_state.ss_coins_left,      key='multiselect_coin_left'      , on_change=fn_hideDF, args=('left',))
    button_submit = st.button(label='submit all', on_click=fn_refineResults, 
                              args=('refineLeft', 'left', st.session_state.ss_windowName_left, st.session_state.ss_n_1_left), 
                              kwargs=dict(ttE=multiselect_tt, tp=multiselect_tp, sl=multiselect_sl, wr=multiselect_wr, stratGroup=multiselect_stratGroup, coins=multiselect_coins), 
                              key='key_button_submit')
    
    # show sumsums before and after `````````````````````````````````````````````````````````````````````
    sumsum_before_int = st.session_state.ss_pnl_sumsum_left
    sumsum_before = f'{"$" if sumsum_before_int >= 0 else "-$"}{abs(sumsum_before_int):,.3f}'      
    sumsum_after_int  = st.session_state.ss_pnl_sumsum_left_refined 
    sumsum_after  = f'{"$" if sumsum_after_int >= 0 else "-$"}{abs(sumsum_after_int):,.3f}'      
    st.caption(f"sumsum before: {':green' if sumsum_before_int > 0 else ':red'}[{sumsum_before}] ({st.session_state.ss_pnl_size___left        }) "
                      f"_after: {':green' if sumsum_after_int >  0 else ':red'}[{sumsum_after}]  ({st.session_state.ss_pnl_size___left_refined}) "
                    #   f"# trades {st.session_state.ss_pnl_size___left}  afdter{st.session_state.ss_pnl_size___left_refined}"
              )
    
    # show dataframe ```````````````````````````````````````````````````````````````````````````````
    if st.session_state.ss_showDF_left:
       st.session_state.ss_df_results_ohnePf_left










# st.write("sessionState bottom of page::", st.session_state)





# colLeft, colrght = st.columns(2)
# with colLeft:    
#     pass
#     colLeft_1, colLeft_2, colLeft_3 = st.columns(3)
#     with colLeft_1: 
#         pass
#     with colLeft_2:
#         pass
#     with colLeft_3:
#         pass
# with colrght:
#     colrght_1, colrght_2, colrght_3 = st.columns(3)
#     with colrght_1:
#         selectbox_windowN1_col2 = st.selectbox(label='window, n_1', options=fns.fn_windowsNames_from_tb_aps_list('2'))
#         pass
#     with colrght_2:
#         st.caption('click!')
#         st.button(label=str(selectbox_windowN1_col2), on_click=fn_resultsForThisWindowN1, args=selectbox_windowN1_col2, key='button_window_n1_col2') 
#         pass
#     with colrght_3:
#         pass
