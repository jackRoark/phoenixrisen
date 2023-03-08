import psycopg2
import pandas as pd
import streamlit as st
import numpy as np

# st.title("title from aug 2022")
# st.subheader("subheader:: from aug 2022")
# st.write("regular lorem ipsum")
# st.markdown('<a href="#">some link</a>')
# """
# <a href="#">some link</a>
# """
# st.sidebar.markdown("[Section 1](#section-1)")
# df_exampleRandom = pd.DataFrame(np.random.randn(50,20), columns=('col %d' % i for i in range(20)))
df_exampleRandom = pd.DataFrame(np.random.randn(50,3), columns=('pnl', 'pnl_cum', 'winrate'))
# st.dataframe(df_exampleRandom)
# st.image("https://www.tradingview.com/x/oCKPZarp/")

option = st.sidebar.selectbox('piock date range', ('8/11-1/11', '11/9-3/1'))

# if option == '8/11-1/11':
#     st.write('8/11-1/11 chart goes here')
#     st.line_chart(df_exampleRandom)
# if option == '11/9-3/1':
#     st.write('11/9-3/1 chart goes here')
#     st.bar_chart({"data": [1, 5, 2, 6, 2, 1]})
#     st.line_chart({"data": [5, 2, 6, 2, 1, 7]})
# -----------------------------------------------------------------------------=
def fn_showChart(chartNumber, chartStyle):
    st.header(option)
    st.write(f'will show a {chartStyle} chart # {chartNumber}')

button1Response = st.sidebar.button('label1',                  on_click=fn_showChart, args=(2, 'advanced'), type="secondary", use_container_width=True)
button2Response = st.sidebar.button('label2',                  on_click=fn_showChart, args=(1, 'basic')   , type="primary"  , use_container_width=True)
button3Response = st.sidebar.button('1\n\nNot an ordered list.', on_click=fn_showChart, args=(3, 'cosmic'), type="secondary", use_container_width=True)
st.write(f'button 1 Response: {button1Response}')
st.write(f'button 2 Response: {button2Response}')
st.write(f'button 3 Response: {button3Response}')