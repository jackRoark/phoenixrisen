# from boxes_allSignals.py
# instead of creating these boxes from signals, we're creating from vbt trades
# whichever coin was the winner in vbt_rsi3atr3.py (see bottom)
# it queries tb_trades, which gets created when vbt_rsi3atr3.py run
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
# ~~~~~~~~
# print(__file__)

# query ========================================================================================
f = open("tb_trades__boxes.pgsql") 
psSql_queryFile = f.read()
f.close()
sql                   = psSql_queryFile
connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
df_trades  = pd.read_sql_query(sql, connection_SQLAlchemy)#, parse_dates='ms', index_col='in_spacetime'

# filenames and indicator top ==================================================================
coin  = re.findall(",\s'(.*)USDT"       , df_trades.iloc[0]['column'])[0]
thisFileName_box_as       = f'D:/_/gitRepos/phoenixRisen/ta/boxFiles/box-' + coin + '.pine'
thisIndicatorTitle_box_as = "box-vbt--" + coin

# print(
#     f'this'
# )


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
def fn_boxNameFromDate(dateString):
    boxNameFromDateEntry = (dateString[2:4] + 
                            dateString[5:7] + 
                            dateString[8:10] + 
                            '_' +
                            dateString[11:13] + 
                            dateString[14:16] )
    return boxNameFromDateEntry 


counter_s = 1
for i in range(0, len(df_trades)):
    # all you need is: dates entered/exit; upper/lower; won/lost; short/long 
    dateEntered = df_trades.iloc[i]['entry_timestamp']
    dateExited  = df_trades.iloc[i]['exit_timestamp']
    priceUpper  = df_trades.iloc[i]['avg_entry_price']
    priceLower  = df_trades.iloc[i]['avg_exit_price']
    outcomeWon  = df_trades.iloc[i]['pnl'] >  0
    outcomeLost = df_trades.iloc[i]['pnl'] <= 0
    sideLong    = df_trades.iloc[i]['direction'] == 'Long'
    sideShort   = df_trades.iloc[i]['direction'] == 'Short'
  
    list_tp    = re.findall("\('[a-z_]*', (.*),\s\d\.\d,\s", df_trades.iloc[i]['column'])
    list_sl    = re.findall(",\s(\d\.\d),\s'"              , df_trades.iloc[i]['column'])
    list_strat = re.findall("\('(.*)', "                   , df_trades.iloc[i]['column'])
    tp         = list_tp[0]
    sl         = list_sl[0].replace('.', '')
    strat      = list_strat[0]
    text_box = f'"{list_tp[0]},{list_sl[0]}"'
    if sl == '30':
        box_valign = 'text.align_top'
    elif sl == '15':
        box_valign = 'text.align_bottom'
    else:
        box_valign = 'text.align_center'

    # strptime (from-string-parse-time) requires a string and the format the =======================
    # string is coming in as
    date_pattern    = '%Y-%m-%d %H:%M:%S'# how it's coming from tb    
    # Daylight saving time: Sun, Mar 12, 2023 – Sun, Nov 5, 2023
    if dateEntered < '2023-11-05 02:00:00':
        # it's timeZoneOffset, so -4
        timeZoneOffset = 4
    else:
        # it's not DST, so -5
        timeZoneOffset = 5
    dateEntry_epoch = int(time.mktime(time.strptime(dateEntered, date_pattern))-timeZoneOffset*60*60)*1000 # subtract [4|5] hours (in seconds), then turn into milliseconds
    dateExit_epoch  = int(time.mktime(time.strptime(dateExited , date_pattern))-timeZoneOffset*60*60)*1000 # subtract 4 hours (in seconds), then turn into milliseconds
    # ^^^why do we even need to fuck with daylight savings time?^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^


     # template - box ``````````````````````````````````````````````````````````
     # box.new(
     #          left, top, right, bottom, 
     #          border_color, border_width, border_style, 
     #         extend, xloc, bgcolor
     #          )    
    bLeft        = dateEntry_epoch
    bTop         = priceUpper
    bRight       = dateExit_epoch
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
     #          lseft, top, right, bottom, 
     #          border_color, border_width, border_style, 
     #         extend, xloc, bgcolor
     #          )    
     
    print(
        f'box_{coin}_{strat}_{tp}_{sl}_{fn_boxNameFromDate(dateEntered)} = '
        f'box.new({bLeft},{bTop},{bRight},{bBottom},'
        f'border_color={bBorderColor},border_width=1,'
        f'border_style={bBorderStyle},extend=extend.none,xloc=xloc.bar_time,bgcolor=color(na),'
        f'text={text_box},text_color=color.yellow,text_size=size.normal,text_valign={box_valign})'
        
        , 
        file=open(thisFileName_box_as, 'a')
         )
    counter_s += 1                       

print(f'{thisFileName_box_as} printed')
