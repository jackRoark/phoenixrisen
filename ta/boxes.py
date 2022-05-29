# from signals_aa/py
# for technical analysis in tradingview
# generate coordinates to use in boxes.pine to see past trades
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
# ~~~~~~~~
print(__file__)
# two ways to query|||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
returnAll       = False
howManyReturned = 80
thisCoin        = "sol"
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



counter_s = 1
for signal in signals:  
    #I had done some tests with 24 as the year
    if (
        signal.id[-11:-9]      != "24"     and
        signal.get("m_sr")[:6] == 'passed' #and 
        # signal.id              == 'SOL_220525-0245' or
        # signal.id              == 'ENJ_220527-1755'  
        ):

        # SIGNAL ROW-----------------------------------------------------------------

        signal.id,
        signal.get("m_sr"),
        float(signal.get("bandUpper")),
        float(signal.get("close")),
        float(signal.get("bandLower").replace("x",""))#I accidentally entered an x via insomnia somewhere

        # now for each signal
        # ORDERScREATING DOCS===================================================================
        ocResponses_docs = db.collection("ordersCreated") \
                .where('aa_signalID', '==', signal.id) \
                .get()

        # ORDERScREATING ROWS--------------------------------------------------------
        thisSide = "dunnoYet"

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

            # fn_decimalize(ocResponse_dict['info'].get('cumValueEv'   ), 4, True),
            # avgPrice = (cumValueEv/cumQty)/contractSize
            averagePrice = fn_decimalize(float(this_cumValueEV)/int(this_cumQty)/fn_contractSize(thisCoin),      4, True) if this_cumQty   != "0" else "x"
            # fn_decimalize(ocResponse_dict['info'].get('leavesValueEv'), 4, True),
            leavesValue = fn_decimalize(float(this_leavesValueEv)/int(this_orderQty)/fn_contractSize(thisCoin), 4, True) if this_orderQty != "0" else "x"
            priceEp = fn_decimalize(ocResponse_dict['info'].get('priceEp'      ), 4, True)
            stopLossEp = fn_decimalize(ocResponse_dict['info'].get('stopLossEp'   ), 4, True)             

            # from Stop (Untriggered, Filled, Deactivated)
            stopPxEp = fn_decimalize(ocResponse_dict['info'].get('stopPxEp'     ), 4, True)
            # from Limit and Stop, actually
            closedPnlEv = fn_decimalize(ocResponse_dict['info'].get('closedPnlEv'), 2, True)

            # old
            # ocResponse_doc.id[:4],
            id = ocResponse_dict.get('id')
            
            if orderType == "Market" and ordStatus == "Filled":
                thisSide      = side 
                thisEntry     = averagePrice
                thisSL        = stopPxEp
                thisTimeCOpen = transactTimeNs
            else:
                thisSide = "dunnoYet"
                continue


            if orderType == "Limit" and ordStatus == "Filled":
                thisTP        = averagePrice
                thisPNL       = closedPnlEv
                thisTimeClose = transactTimeNs

            elif orderType == "Stop" and ordStatus == "Filled":
                # overwrites the one from Market
                thisTP        = averagePrice
                thisPNL       = closedPnlEv
                thisTimeClose = transactTimeNs

            print(
                    # f'len ocResponse_dict      :: {len(ocResponse_dict)}       \n'
                    # f'ocResponse_dict          :: {ocResponse_dict}       \n'
                    f'this_aa_signalID      :: {this_aa_signalID}                        \n'
                    f'thisSide              :: {thisSide}                        \n'
            #         f'thisTP        :: {thisTP }                       \n'
            #         f'thisEntry     :: {thisEntry}                         \n'
            #         f'thisSL        :: {thisSL}                      \n'
                    f'thisTimeCOpen         :: {thisTimeCOpen}                             \n'
            #         f'thisPNL       :: {thisPNL      }                             \n'
            #         f'thisTimeClose :: {thisTimeClose }                              \n'
            #         f'\n'
                )

  
            
            # # **********************************************
            # # if you need to print-to-file the json
            # thisName = signal.id + "__" + this_aa_comingFrom
            # fn_jsonResultsToFile(thisName, ocResponse_dict)
            # # **********************************************

        if thisSide != "dunnoYet":
            print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")


