outline of dash_april15th_noFunctionUSDT.py

# list of tables to select strats from (on page load)
def db_tb_aps_ALL():
# list of strats
def db_tb_aps(dfBelow='dontShow'):
# list of trades for dataframe above charts (coming from clicked button)============================
def db_tb_ta(leftOrRght):

# coming from clicked button========================================================================
def showCharts(strat, tp, sl, coin, zbuttonName):
    # build the chart and turn it on
    # 1.) define the chants
    # 2.) st.session_state.ss_showGraph = True

# after a param is changed, gotta reload charts with new strat from new strat 
# list, so the current displayed ones become stale
def hideCharts():

# enable tt slider only after table is SELECTed, and avg/max gotten (at the 
# second part of db_tb_aps() above)
def enableTTslider():    
    # and incidentally, hide charts since table changed
    hideCharts()
def disableTTslider():

# COLUMNS ===================================================================================
if st.session_state.ss_showGraph:
    col1, col2 = st.columns(2)
    with col1:
        st.plotly_chart
    with col2:
        st.plotly_chart

# BUTTONS====================================================================================
st.sidebar.button(label=buttonName, on_click=showCharts, args=(this_strat, this_tp, this_sl, this_coin, buttonName))
