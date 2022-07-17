# from signals_aa/py
# for technical analysis in tradingview
# generate coordinates to use in boxes.pine to see past trades
# gotta run third.py first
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
# ~~~~~~~~
print(__file__)
# two ways to query|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
returnAll       = False
howManyReturned = 1000
thisCoin        = "glmr"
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

thisFileName              = 'D:/_/gitRepos/phoenixRisen/ta/boxFiles/box-'   + thisCoin + '.pine'
thisIndicatorTitle        = "box-"   + thisCoin
thisFileName_labels       = 'D:/_/gitRepos/phoenixRisen/ta/labelFiles/label-' + thisCoin + '.pine'
thisIndicatorTitle_labels = "label-" + thisCoin
# indicator(
    # title, shorttitle, overlay, 
    # format, precision, scale, max_bars_back, 
    # timeframe, timeframe_gaps, explicit_plot_zorder, max_lines_count, 
    # max_labels_count, max_boxes_count
    # )
print(
    f'//@version=5\n'
    f'indicator("{thisIndicatorTitle}", "{thisIndicatorTitle}", true, max_boxes_count=500)\n'
    # f'signalID     = "dunnoYet" \n'
    # f'm_sr         = "dunnoYet" \n'
    # f'bandUpper    = "dunnoYet" \n'
    # f'close_       = "dunnoYet" \n'
    # f'bandLower    = "dunnoYet" \n'
    # f'bLeft        = 0\n'
    # f'bTop         = 0.0\n'
    # f'bRight       = 0\n'
    # f'bBottom      = 0.0\n'
    # f'bBorderColor = color.purple\n'
    # f'bBorderWidth = 10\n'
    # f'bBorderStyle = line.style_dotted\n'
    # f'bExtend      = extend.none\n'
    # f'bXloc        = xloc.bar_time\n'
    # f'bBgcolor     = color.new(color.purple, 100)\n'
     , file=open(thisFileName, 'w'))
print(
    f'//@version=5\n'
    f'indicator("{thisIndicatorTitle_labels}", "{thisIndicatorTitle_labels}", true, max_labels_count=500)\n'
     , file=open(thisFileName_labels, 'w'))


counter_s = 1
for signal in signals:  
    #I had done some tests with 24 as the year
    if (
        signal.id[-11:-9]      != "24"     and
        signal.get("m_sr")[:6] == 'passed' #and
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

        this_signalID  = signal.id
        this_m_sr      = signal.get("m_sr")
        this_bandUpper = float(signal.get("bandUpper"))
        this_close     = float(signal.get("close"))
        this_bandLower = float(signal.get("bandLower").replace("x",""))#I accidentally entered an x via insomnia somewhere

        # now for each signal
        # ORDERScREATING DOCS===================================================================
        ocResponses_docs = db.collection("ordersCreated") \
                .where('aa_signalID', '==', signal.id) \
                .get()

        # ORDERScREATING ROWS--------------------------------------------------------
        thisSide  = "dunnoYet"
        thisTP    = "dunnoYet"            
        thisEntry = "dunnoYet"            
        thisSL    = "dunnoYet"   
        thisTimeOpen  = "dunnoYet"       
        thisTimeClose  = "dunnoYet"  
        thisPNL        = "dunnoYet"
        orderResult = "dunnoYet"
        origTP = "dunnoYet"
        origSL = "dunnoYet"

        counter_oc = 1
        for ocResponse_doc in ocResponses_docs:
            ocResponse_dict = ocResponse_doc.to_dict()

            # used outside of here or called more than once
            this_aa_signalID     = ocResponse_dict.get('aa_signalID')
            this_aa_comingFrom   = ocResponse_dict.get('aa_comingFrom')
            this_aa_spacetimeUTC = ocResponse_dict.get('aa_spacetimeUTC')[:21]
            this_cumQty        = ocResponse_dict['info'].get('cumQty')
            this_cumValueEV    = ocResponse_dict['info'].get('cumValueEv')
            this_leavesValueEv = ocResponse_dict['info'].get('leavesValueEv')
            this_orderQty      = ocResponse_dict['info'].get('orderQty')

            orderType = ocResponse_dict['info'].get('orderType')
            ordStatus = ocResponse_dict['info'].get('ordStatus')
            side      = ocResponse_dict['info'].get('side')

            actionTimeNs   = ocResponse_dict['info'].get('actionTimeNs')  
            transactTimeNs = ocResponse_dict['info'].get('transactTimeNs')
            transactTimeMs = int(int(transactTimeNs)/1e6)

            # fn_decimalize(ocResponse_dict['info'].get('cumValueEv'   ), 4, True),
            # avgPrice = (cumValueEv/cumQty)/contractSize
            thisContractSize = fn_contractSize(phemexSymbol)
            averagePrice = fn_decimalize(float(this_cumValueEV)/int(this_cumQty)/thisContractSize,      4, True) if this_cumQty   != "0" else "x"
            # fn_decimalize(ocResponse_dict['info'].get('leavesValueEv'), 4, True),
            leavesValue = fn_decimalize(float(this_leavesValueEv)/int(this_orderQty)/thisContractSize, 4, True) if this_orderQty != "0" else "x"
            priceEp = fn_decimalize(ocResponse_dict['info'].get('priceEp'      ), 4, True)
            stopLossEp = fn_decimalize(ocResponse_dict['info'].get('stopLossEp'   ), 4, True)             

            # from Stop (Untriggered, Filled, Deactivated)
            stopPxEp = fn_decimalize(ocResponse_dict['info'].get('stopPxEp'     ), 4, True)
            # from Limit and Stop, actually
            closedPnlEv = fn_decimalize(ocResponse_dict['info'].get('closedPnlEv'), 2, True)

            # old
            # ocResponse_doc.id[:4],
            id = ocResponse_dict.get('id')
            
            # common-----------------------------------------------------------------
            if orderType == "Market" and ordStatus == "Filled":
                thisSide      = side 
                thisEntry     = averagePrice
                # thisSL        = stopLossEp
                origSL        = stopLossEp
                thisTimeOpen = transactTimeMs

            # orig tp  
            if orderType == "Limit" and ordStatus == "Created":
                origTP = priceEp

            # # orig sl   
            # if orderType == "Stop" and ordStatus == "Untriggered":
            #     origSL = stopPxEp
            # # subsequent oc responses are 'none' ex SOL_220527-1640

            # long, won--------------------------------------------------------------
            if orderType == "Limit" and ordStatus == "Filled":
                thisTP        = averagePrice
                thisSL        = "n/a (didn't lose)"
                thisPNL       = closedPnlEv
                thisTimeClose = transactTimeMs
                orderResult= "won"

            # long, lost--------------------------------------------------------------
            if orderType == "Stop" and ordStatus == "Filled":
                # overwrites the one from Market
                thisSL        = averagePrice
                thisTP        = "n/a (didn't win)"
                thisPNL       = closedPnlEv
                thisTimeClose = transactTimeMs
                orderResult= "lost"
           
            # long, lost--------------------------------------------------------------

            counter_oc += 1

        # end of ocs for this signal
        # either a limit or a stop would have to have been filled and the market as 
        # well before that (not a "position-already-exists" error)
        if (orderResult == "won" or orderResult == "lost") and thisEntry != "dunnoYet":
            # print(
            #         f'signal #        :: {counter_s}       \n'
            #         f'oc #            :: {counter_oc}      \n'
            #         f'this_aa_signalID:: {this_aa_signalID}\n\n'

            #         f'thisSide :: {thisSide}               \n\n'

            #         f'origTP   :: {origTP}                 \n'
            #         f'thisTP   :: {thisTP }                \n'
            #         f'thisEntry:: {thisEntry}              \n'
            #         f'thisSL   :: {thisSL}                 \n'
            #         f'origSL   :: {origSL}                 \n\n'

            #         f'thisTimeOpen :: {thisTimeOpen}      \n'
            #         f'thisTimeClose:: {thisTimeClose }     \n'
            #         f'thisPNL      :: {thisPNL      }      \n\n\n'
            #     )

            bLeft        = thisTimeOpen
            bTop         = origTP if origTP > origSL else origSL
            bRight       = thisTimeClose
            bBottom      = origSL if origTP > origSL else origTP

            if thisSide == "Buy":
                bBorderColor = "color.lime"
                thisLabelStyle = "label.style_label_upper_right"
                thisY          = bBottom
            elif thisSide == "Sell":
                bBorderColor = "color.red"
                thisLabelStyle = "label.style_label_lower_right"
                thisY          = bTop
            else:
                bBorderColor = "color.white"

            bBorderWidth = 1
            bBorderStyle = "line.style_dashed"
            bExtend      = "extend.none"    
            bXloc        = "xloc.bar_time"

            if thisSide == "Buy" and orderResult == "won":
                bBgcolor = "color.new(color.green, 90)"  
            elif thisSide == "Buy" and orderResult == "lost":
                bBgcolor = "color.new(color.maroon, 90)"
            elif thisSide == "Sell" and orderResult == "won":
                bBgcolor = "color.new(color.maroon, 90)"
            elif thisSide == "Sell" and orderResult == "lost":
                bBgcolor = "color.new(color.green, 90)"  
            else:
                bBgcolor = "error bgcolor"

            thisLabelText = f'"~~~~~~~~{this_signalID}~~~~~~~~\\nsum:  {summary_recomm} (B:{summary_buy}, S:{summary_sell}, N:{summary_neutral}) \\nosc : {oscillators_recomm} (B:{oscillators_buy}, S:{oscillators_sell}, N:{oscillators_neutral}) \\nmov: {moving_averages_recomm} (B:{moving_averages_buy}, S:{moving_averages_sell}, N:{moving_averages_neutral})"'
                             
            thisToolTip = "tool tip"

            # print(
            #     f'{this_signalID} orderResult:{orderResult} thisEntry:{thisEntry} \n'
            #     )
            # print(thisLabelText)
            # quit()
            print(
                # f'\n'
                # f'//signalID     := "{this_signalID}"  \n'
                # f'//m_sr         := "{this_m_sr}"      \n'
                # f'//bandUpper    := "{this_bandUpper}" \n'
                # f'//close_       := "{this_close}"     \n'
                # f'//bandLower    := "{this_bandLower}" \n'
                # f'    //summary        : {summary_recomm}       (B:{summary_buy},S:{summary_sell},N:{summary_neutral}) \n',
                # f'   //oscillators    : {oscillators_recomm}    (B:{oscillators_buy},S:{oscillators_sell},N:{oscillators_neutral}) \n',
                # f'   //moving_averages: {moving_averages_recomm}(B:{moving_averages_buy},S:{moving_averages_sell},N:{moving_averages_neutral}) \n'
                # f'//                                 \n'
                # f'//bLeft        := {bLeft}          \n'
                # f'//bTop         := {bTop}           \n'
                # f'//bRight       := {bRight}         \n'
                # f'//bBottom      := {bBottom}        \n'
                # f'//                                 \n'
                # f'//bBorderColor := {bBorderColor}   \n'
                # f'//                                 \n'
                # f'//bBorderWidth := {bBorderWidth}   \n'
                # f'//bBorderStyle := {bBorderStyle}   \n'
                # f'//bExtend      := {bExtend}        \n'
                # f'//bXloc        := {bXloc}          \n'
                # f'//                                 \n'
                # f'//bBgcolor     := {bBgcolor}       \n'
                f'box{counter_s}   = box.new({bLeft},{bTop},{bRight},{bBottom},border_color={bBorderColor},border_width={bBorderWidth},border_style={bBorderStyle},extend={bExtend},xloc={bXloc},bgcolor={bBgcolor})\n'
                 , file=open(thisFileName, 'a')
                 )
            print(
                f'label{counter_s} = label.new({bLeft}, {thisY}, {thisLabelText}, xloc.bar_time, yloc.price, color.black, {thisLabelStyle}, color.silver, size.normal, text.align_left, "{thisToolTip}")'
                 , file=open(thisFileName_labels, 'a')
                 )
        else:
            a = 1
            # print(
            #     f'{this_signalID} orderResult:{orderResult} thisEntry:{thisEntry} \n'
            #     )
            
        # print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")
    counter_s += 1                       

print(f'howManyReturned was: {howManyReturned}\n'
      f'counter_s was: {counter_s}\n'
      )

