# from boxes_vbtTrades.py
# queries tb_txsClosedPNL_[sub-acct]
# first adjust FROM and WHERE in tb_closedPNL__boxes.pgsql, then run this
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)
import re
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *
import time
import config_ta
import datetime
import calendar
# ~~~~~~~~
print(__file__)

# query ================================================================================================================
f = open("tb_closedPNL__boxes.pgsql") 
psSql_queryFile = f.read()
f.close()
sql                   = psSql_queryFile
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
df_trades  = pd.read_sql_query(sql, connection_SQLAlchemy)#, parse_dates='ms', index_col='in_spacetime'

# filenames and indicator top ==========================================================================================
thisCoin                  =  df_trades.iloc[0]['column'].replace('USD', '')
thisFileName_box_as       = 'D:/_/gitRepos/phoenixRisen/ta/boxFiles/box-'   + thisCoin + '_closedPNL.pine'
thisIndicatorTitle_box_as = "box-cPNL-"   + thisCoin

# template - top part of printout 
# indicator(
    # title, shorttitle, overlay, 
    # format, precision, scale, max_bars_back, 
    # timeframe, timeframe_gaps, explicit_plot_zorder, max_lines_count, 
    # max_labels_count, max_boxes_count
    # )
print(    
    f'//@version=5\n'
    f'indicator("{thisIndicatorTitle_box_as}", "{thisIndicatorTitle_box_as}", true, max_boxes_count=500)'
    , file=open(thisFileName_box_as, 'w')
)

# get values from dataframe of query results ===========================================================================
counter_s = 1
for i in range(0, len(df_trades)):
    # all you need is: dates entered/exit; upper/lower; won/lost--; short/long 
    dateEntered = df_trades.iloc[i]['entry_timestamp']
    dateExited  = df_trades.iloc[i]['exit_timestamp']
    priceUpper  = df_trades.iloc[i]['avg_entry_price']
    priceLower  = df_trades.iloc[i]['avg_exit_price']
    outcomeWon  = df_trades.iloc[i]['pnl'] >  0
    outcomeLost = df_trades.iloc[i]['pnl'] <= 0
    # sideLong    = df_trades.iloc[i]['direction'] == 'Long'
    # sideShort   = df_trades.iloc[i]['direction'] == 'Short'

    # was a long if ......entry      < exit       and won
    sideLong    = True if priceUpper < priceLower and outcomeWon  else False
    # was a long if ......entry      > exit       and lost
    sideLong    = True if priceUpper > priceLower and outcomeLost else sideLong

    # was a short if......entry      > exit       and won
    sideShort   = True if priceUpper > priceLower and outcomeWon  else False
    # was a short if......entry      < exit       and lost 
    sideShort   = True if priceUpper < priceLower and outcomeLost else sideShort
    # ^^^ you could've avoided all this shit by using in_totalsize, which is 
    # either positive or negative!

    # date & time ``````````````````````````````````````````````````````````````
    # from pandas to string 
    dateEntered_str = str(dateEntered)
    dateExited__str = str(dateExited )
    # no seconds
    dateEntered_str_noSecs =  dateEntered_str[:16]
    dateExited__str_noSecs =  dateExited__str[:16]
    # from string to time object
    format_ = '%Y-%m-%d %H:%M'
    dateEntered_timeObject = time.strptime(dateEntered_str_noSecs, format_)
    dateExited__timeObject = time.strptime(dateExited__str_noSecs, format_)    
    # from time object to epoch
    dateEntered_epoch = calendar.timegm(dateEntered_timeObject)
    dateExited__epoch = calendar.timegm(dateExited__timeObject)
    # to milli for pine scripts
    dateEntered_epoch_milli =  dateEntered_epoch * 1000
    dateExited__epoch_milli =  dateExited__epoch * 1000
    # template - box ```````````````````````````````````````````````````````````
    # box.new(
    #          left, top, right, bottom, 
    #          border_color, border_width, border_style, 
    #         extend, xloc, bgcolor
    #          )    
    bLeft        = dateEntered_epoch_milli
    bTop         = priceUpper
    bRight       = dateExited__epoch_milli
    bBottom      = priceLower

    # # if "passedLong" in this_m_sr:           
    if outcomeWon and sideLong:
        bBorderColor = "color.lime"
        bBorderStyle = "line.style_dashed"
        thisLabelStyle = "label.style_label_upper_right"
        thisY          = bBottom
    # elif "passedShort" in this_m_sr:         
    elif outcomeWon and sideShort:
        bBorderColor = "color.red"
        bBorderStyle = "line.style_dashed"
        thisLabelStyle = "label.style_label_lower_right"
        thisY          = bTop
    # elif "failedLong" in this_m_sr:
    elif  outcomeLost and sideLong:
        bBorderColor = "color.blue"
        bBorderStyle = "line.style_dotted"
        thisLabelStyle = "label.style_label_upper_right"
        thisY          = bBottom
    # elif "failedShort" in this_m_sr:
    elif outcomeLost and sideShort:
        bBorderColor = "color.fuchsia"
        bBorderStyle = "line.style_dotted"
        thisLabelStyle = "label.style_label_lower_right"
        thisY          = bTop
    else:
        a = "WTF"
                  
    # # debug``````````````````````````````````````````````````````````````````````
    # print(
    #      f'\n'
    #      f'bLeft        {bLeft}          \n'
    #      f'bTop         {bTop}           \n'
    #      f'bRight       {bRight}         \n'
    #      f'bBottom      {bBottom}        \n'
    #      f'                                 \n'
    #      f'bBorderColor {bBorderColor}   \n'
    #      f'bBorderStyle {bBorderStyle}   \n'

    #      )
     # template - box ``````````````````````````````````````````````````````````
     # box.new(
     #          left, top, right, bottom, 
     #          border_color, border_width, border_style, 
     #         extend, xloc, bgcolor
     #          )    
    print(
        f'box_{thisCoin}_{fn_nameFromDate(dateEntered_str)} = '
        f'box.new({bLeft},{bTop},{bRight},{bBottom},'
        f'border_color={bBorderColor},border_width=1,'
        f'border_style={bBorderStyle},extend=extend.none,xloc=xloc.bar_time,bgcolor=color(na))'
        , 
        file=open(thisFileName_box_as, 'a')
         )


    counter_s += 1                       

