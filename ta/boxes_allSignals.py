# from boxes.py
# for technical analysis in tradingview
# generate coordinates to use in box-xyz.pine (and label-xyz.pine) to see past signals
# don't have to run third.py first
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 500)
pd.set_option('display.width', 1000)
pd.set_option('display.max_colwidth', 150)
import re
import firebase_admin, json
from firebase_admin import credentials
from firebase_admin import firestore
cred = credentials.Certificate('D:/_/gitRepos/phoenixRisen/ordersCreating/keysFirestore/pid--mothers-day-firebase-adminsdk-kzuf4-26b1009db0.json')
firebase_admin.initialize_app(cred)
db = firestore.client()
import sys
sys.path.append('D:/_/gitRepos/phoenixRisen/commonToAll')
from myFunctions import *
sys.path.append('D:/_/gitRepos/phoenixRisen/ordersCreating/gcf_mothersDay')
from fns_misc import *
import time
# ~~~~~~~~
print(__file__)
# two ways to query|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
returnAll       = False
howManyReturned = 2400
thisCoin        = "movr"
phemexSymbol    = fn_phemexSymbolFromTVsymbol(thisCoin)
# SIGNAL DOCS===================================================================================
if returnAll:
    signals = db.collection("signals") \
        .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
        .limit(howManyReturned) \
        .get()
else:
    thisTicker = thisCoin.upper() + "USDPERP"
    signals = db.collection("signals") \
        .where('ticker', '==', thisTicker) \
        .order_by('thisTimeBarClose', direction=firestore.Query.DESCENDING) \
        .limit(howManyReturned) \
        .get()

thisFileName_box_as       = 'D:/_/gitRepos/phoenixRisen/ta/boxFiles/box-'   + thisCoin + '.pine'
thisIndicatorTitle_box_as = "box-as--"   + thisCoin
thisFileName_labels       = 'D:/_/gitRepos/phoenixRisen/ta/labelFiles/label-' + thisCoin + '.pine'
thisIndicatorTitle_labels = "label-" + thisCoin

# top part of printout``````````````````````````````````````````````````````````````````````````
# indicator(
    # title, shorttitle, overlay, 
    # format, precision, scale, max_bars_back, 
    # timeframe, timeframe_gaps, explicit_plot_zorder, max_lines_count, 
    # max_labels_count, max_boxes_count
    # )
print(
    f'//@version=5\n'
    f'indicator("{thisIndicatorTitle_box_as}", "{thisIndicatorTitle_box_as}", true, max_boxes_count=500)'
     , file=open(thisFileName_box_as, 'w'))
print(
    f'//@version=5\n'
    f'indicator("{thisIndicatorTitle_labels}", "{thisIndicatorTitle_labels}", true, max_labels_count=500)'
     , file=open(thisFileName_labels, 'w'))

# signal and tvRcecomm data`````````````````````````````````````````````````````````````````````
counter_s = 1
for signal in signals:  
    if (
        signal.id[-11:-9]      != "24"    #and
        # signal.get("m_sr")[:6] == 'passed' #and
            # (
            # signal.id[-7:-6]       == "3"      #and #thirty-something (it's the 3 in tens digit of the day)
            # or  
            # signal.id[-7:-6]       == "2"      #and #twenty-something (it's the 2 in tens digit of the day)
            # or  
            # signal.id[-8:-7]       == "6"      #month of june
            # )
        # signal.id              == 'SOL_220525-0245' or
        # signal.id              == 'SOL_220527-1640'  
        ):

        # SIGNAL ROW-----------------------------------------------------------------
        this_signalID  = signal.id
        this_m_sr      = signal.get("m_sr")
        this_bandUpper = signal.get("bandUpper")
        this_close     = signal.get("close")
        this_bandLower = signal.get("bandLower").replace("x","") #I accidentally entered an x via insomnia somewhere

        this_thisTimeBarClose            = signal.get('thisTimeBarClose')
        #                                "2022.06.16 14:15:00" # how I'm making it come from tradingview
        this_thisTimeBarClose_pattern    = '%Y.%m.%d %H:%M:%S'
        this_thisTimeBarClose_epoch      = int(time.mktime(time.strptime(this_thisTimeBarClose, this_thisTimeBarClose_pattern))-4*60*60)*1000
                                                                                                                            # subtract 4 hours (in seconds), then turn into milliseconds
        this_thisTimeBarClose_min15added = this_thisTimeBarClose_epoch + 15*60 * 1000

       
        # tvRecomm, if there---------------------------------------------------------
        signal_dict = signal.to_dict()
        if signal_dict.get('tvRecomm') is not None:

            summary_recomm          = signal_dict['tvRecomm']['summary'].get('RECOMMENDATION')
            summary_buy             = signal_dict['tvRecomm']['summary'].get('BUY')
            summary_sell            = signal_dict['tvRecomm']['summary'].get('SELL')
            summary_neutral         = signal_dict['tvRecomm']['summary'].get('NEUTRAL')
                
            oscillators_recomm      = signal_dict['tvRecomm']['oscillators'].get('RECOMMENDATION')
            oscillators_buy         = signal_dict['tvRecomm']['oscillators'].get('BUY')
            oscillators_sell        = signal_dict['tvRecomm']['oscillators'].get('SELL')
            oscillators_neutral     = signal_dict['tvRecomm']['oscillators'].get('NEUTRAL')

            moving_averages_recomm  = signal_dict['tvRecomm']['moving_averages'].get('RECOMMENDATION')
            moving_averages_buy     = signal_dict['tvRecomm']['moving_averages'].get('BUY')
            moving_averages_sell    = signal_dict['tvRecomm']['moving_averages'].get('SELL')
            moving_averages_neutral = signal_dict['tvRecomm']['moving_averages'].get('NEUTRAL')
        else:
            summary_recomm          = None 
            summary_buy             = None
            summary_sell            = None
            summary_neutral         = None
            oscillators_recomm      = None
            oscillators_buy         = None
            oscillators_sell        = None
            oscillators_neutral     = None
            moving_averages_recomm  = None
            moving_averages_buy     = None
            moving_averages_sell    = None
            moving_averages_neutral = None

        bLeft        = this_thisTimeBarClose_epoch
        bTop         = float(this_bandUpper)
        bRight       = this_thisTimeBarClose_min15added
        bBottom      = float(this_bandLower)

        if "passedLong" in this_m_sr:
            bBorderColor = "color.lime"
            bBorderStyle = "line.style_dashed"
            thisLabelStyle = "label.style_label_upper_right"
            thisY          = bBottom
        elif "passedShort" in this_m_sr:
            bBorderColor = "color.red"
            bBorderStyle = "line.style_dashed"
            thisLabelStyle = "label.style_label_lower_right"
            thisY          = bTop
        elif "failedLong" in this_m_sr:
            bBorderColor = "color.blue"
            bBorderStyle = "line.style_dotted"
            thisLabelStyle = "label.style_label_upper_right"
            thisY          = bBottom
        elif "failedShort" in this_m_sr:
            bBorderColor = "color.fuchsia"
            bBorderStyle = "line.style_dotted"
            thisLabelStyle = "label.style_label_lower_right"
            thisY          = bTop
        else:
            a = "WTF"

        thisLabelText = f'"~~~~~~~~{this_signalID}~~~~~~~~\\nsum:  {summary_recomm} (B:{summary_buy}, S:{summary_sell}, N:{summary_neutral}) \\nosc : {oscillators_recomm} (B:{oscillators_buy}, S:{oscillators_sell}, N:{oscillators_neutral}) \\nmov: {moving_averages_recomm} (B:{moving_averages_buy}, S:{moving_averages_sell}, N:{moving_averages_neutral})"'
        thisToolTip = "tool tip"
                      
        # debug``````````````````````````````````````````````````````````````````````
        # print(
        #     f'\n'
        #     f'signalID     "{this_signalID}"  \n'
        #     f'm_sr         "{this_m_sr}"      \n'
        #     f'bandUpper    "{this_bandUpper}" \n'
        #     f'close_       "{this_close}"     \n'
        #     f'bandLower    "{this_bandLower}" \n'
        #     f'   oscillators    : {oscillators_recomm}    (B:{oscillators_buy},S:{oscillators_sell},N:{oscillators_neutral}) \n',
        #     f'   moving_averages: {moving_averages_recomm}(B:{moving_averages_buy},S:{moving_averages_sell},N:{moving_averages_neutral}) \n'
        #     f'                                 \n'
        #     f'bLeft        {bLeft}          \n'
        #     f'bTop         {bTop}           \n'
        #     f'bRight       {bRight}         \n'
        #     f'bBottom      {bBottom}        \n'
        #     # f'                                 \n'
        #     f'bBorderColor {bBorderColor}   \n'
        #     # f'bBorderWidth {bBorderWidth}   \n'
        #     f'bBorderStyle {bBorderStyle}   \n'
        #     # f'bExtend      {bExtend}        \n'
        #     # f'bXloc        {bXloc}          \n'
        #     # f'                                 \n'
        #     # f'bBgcolor     {bBgcolor}       \n'
        #     )
        # box.new(
        #          left, top, right, bottom, 
        #          border_color, border_width, border_style, 
        #         extend, xloc, bgcolor
        #          )
        

        print(
            f'box{counter_s}   = box.new({bLeft},{bTop},{bRight},{bBottom},border_color={bBorderColor},border_width=1,border_style={bBorderStyle},extend=extend.none,xloc=xloc.bar_time,bgcolor=color(na))'
             , file=open(thisFileName_box_as, 'a')
             )
        # labels`````````````````````````````````````````````````````````````````````
        print(
            f'label{counter_s} = label.new({bLeft}, {thisY}, {thisLabelText}, xloc.bar_time, yloc.price, color.black, {thisLabelStyle}, color.silver, size.normal, text.align_left, "{thisToolTip}")'
             , file=open(thisFileName_labels, 'a')
             )

    counter_s += 1                       

print(f'howManyReturned was: {howManyReturned}\n'
      f'counter_s was: {counter_s}\n'
      )

