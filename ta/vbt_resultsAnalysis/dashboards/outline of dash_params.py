outline of dash_params.py

# initialize these vars because...
if 'ss_showGraph_col1' not in st.session_state: st.session_state.ss_showGraph_col1     = False
if 'ss_showGraph_col2' not in st.session_state: st.session_state.ss_showGraph_col2     = False
if 'ss_showGraph_col3' not in st.session_state: st.session_state.ss_showGraph_col3     = False
if 'ss_fig1u_col1' not in st.session_state: st.session_state.ss_fig1u_col1 = False
if 'ss_fig1u_col2' not in st.session_state: st.session_state.ss_fig1u_col2 = False
if 'ss_fig1u_col3' not in st.session_state: st.session_state.ss_fig1u_col3 = False
...

# called from clicked button =======================================================================
def showCharts(whichOne, whichColumn, windowName, n_1):
    # ...you're not actually *showing* the charts--you're changing their 
    # *session_state* so that 'the veil is lifted', so that they're displayed
    # below the buttons where they're waiting. 
    # you're setting showgraph to True, but you also gotta replace the dummy var
    # with the fig var you just created
    if whichColumn == '1':
        st.session_state.ss_showGraph_col1 = True
        ...
    ...

# a second fn coming from within the 'showgraph = true' block
def fn_coinCount_dfAndSumsum(windowName, n_1, ttE=0, stratGroup=0, coinCountGTE=0, 
                             whichOne='whichOne_fnCoin', whichColumn='whichColumn_fnCoin'):


# button columns -- st.button ======================================================================

# graph columns -- st.plotly_chart(), st.number_input(), st.dataframe() ============================
col1, col2, col3 = st.columns(3)
with col1:
    if st.session_state.ss_showGraph_col1:
        st.plotly_chart(st.session_state.ss_fig1_col1, use_container_width=True)   
        # you can't say "st.plotly_chart(*fig1*..." because the fig1 var doesn't 
        # exist yet. it's in the fn showGraph() ;
        # that's why we use a session var that can be anything, like an int or a 
        # bool or a string like 'noFigAssignedYet', but you can't assign it a 
        # var that doesn't exist yet

        # and then you don't even have to use
        #   st.plotl_chart(fig1)
        # you can just write
        #   fig1
        # (with dataframes, booleans, strings, anything that's had something 
        # assigned to it I guess)

    
    # then you can add further functionality by calling this other function which
    # will display stuff right here (because the funtion writes it)
    fn_coinCount_dfAndSumsum(st.session_state.ss_windowName_col1, st.session_state.ss_n_1_col1, 
                             ttE=list_col1_ttE, stratGroup='quad_short_rrrr', c
                             oinCountGTE=numberInput_col1_coinCountMin, 
                             whichOne='graph columns1', whichColumn='graph columns1')