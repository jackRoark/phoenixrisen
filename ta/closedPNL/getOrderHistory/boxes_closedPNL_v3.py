# from boxes_closedPNL_v2.py

# from ta\boxes_closedPNL.py, which was using a pgsql table created with the cvs
# exported/downloaded from phemex: Contract History> PNL Details > Closed PNL > 
# Generate Contract Trading Closed PNL Report
# # here we'll do with a dataframe
# 1.) update line 19 df_closedPNL = pd.read_csv(...
# 2.) update line 26 thisCoin = ...
# run
# 3.) open existing "box" pine script in tv and turn off
# 4.) replace that code with this output in /phoenixRisen/ta/boxFiles/
# 5.) to view, adjust scale manually first, then turn on
# # and now v3 will be directly from api

####
# wait, I'm moving this to compact, so ABORT
see bottom of ta\closedPNL\closedPNL_I_compact.py
#### 

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[3] / 'commonToAll'))
from myFunctions import *
sys.path.append(str(Path(__file__).resolve().parents[3] / 'gcf_aroon_v3'))
from fns_ccxt import *
import pandas as pd

df_closedPNL = pd.read_csv('D:/_/gitRepos/phoenixRisen/ta/closedPNL/getOrderHistory/CONTRACT_PNL_2025-01-07.csv')
df_closedPNL['Open Time (UTC)' ] = df_closedPNL['Open Time (UTC)' ].apply(fn_epochIso)
df_closedPNL['Close Time (UTC)'] = df_closedPNL['Close Time (UTC)'].apply(fn_epochIso)
# print(df_closedPNL);quit()

# filenames and indicator top ==========================================================================================
# thisCoin                  =  df_trades.iloc[0]['column'].replace('USD', '') see 'coin' below
thisCoin                  =  '250107_164937'
thisFileName_box_as       = 'D:/_/gitRepos/phoenixRisen/ta/boxFiles/box-'   + thisCoin + '_closedPNL_v3.pine'
thisIndicatorTitle_box_as = "box-cPNL-"   + thisCoin

# create pine file======================================================================================================
print(    
    f'//@version=6\n'
    f'indicator("{thisIndicatorTitle_box_as}", "{thisIndicatorTitle_box_as}", true, max_boxes_count=500)'
    , file=open(thisFileName_box_as, 'w')
)
counter_s = 1
for i in range(0, len(df_closedPNL)):
    # all you need is: dates entered/exit; upper/lower; won/lost--; short/long 
    dateEntered = df_closedPNL.iloc[i]['Open Time (UTC)' ]
    dateExited  = df_closedPNL.iloc[i]['Close Time (UTC)']
    priceUpper  = df_closedPNL.iloc[i]['Open Price' ]
    priceLower  = df_closedPNL.iloc[i]['Close Price']
    outcomeWon  = df_closedPNL.iloc[i]['ROI'][0] != '-'
    outcomeLost = df_closedPNL.iloc[i]['ROI'][0] == '-'
    sideLong    = df_closedPNL.iloc[i]['Total Size'] > 0
    sideShort   = df_closedPNL.iloc[i]['Total Size'] < 0
    coin        = df_closedPNL.iloc[i]['Symbol'].replace('USDT USDT-Margin', '')
    coin        = coin.replace(' ', '_')
    roiP        = df_closedPNL.iloc[i]['ROI']
    pnl         = df_closedPNL.iloc[i]['Realised PNL']
    print('coin::', coin, 'outcomeWon::', outcomeWon, 'roi::', df_closedPNL.iloc[i]['ROI'][0],
          'pnl::', pnl)

    bLeft        = dateEntered
    bTop         = priceUpper
    bRight       = dateExited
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
    print(
        f'box_{coin}_{fn_nameFromDate(str(fn_epochIso(dateEntered)))} = '
        f'box.new('
        f'{bLeft},{bTop},{bRight},{bBottom},'
        f'border_color={bBorderColor},border_width=1,'
        f'border_style={bBorderStyle},extend=extend.none,xloc=xloc.bar_time,bgcolor=color(na),' 
        f'text_color=color.white,'
        f'text="{coin}\\n{roiP}\\n{pnl}"'
        f')'
        , 
        file=open(thisFileName_box_as, 'a')
         )
    counter_s += 1                       
