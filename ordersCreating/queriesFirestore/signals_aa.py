# use this to see the order responses for each of the three types of orders: market, 
#                comingFrom              spacetime orderType    ordStatus
#                third_stop  220525_1416_13_285715      Stop  Deactivated<---done
#               third_limit  220525_1416_12_576459     Limit       Filled<---done
#              third_market  220525_1416_11_777681    Market       Filled<---done
# scnd_orderDetails_e_ERROR  220523_1935_14_518000       NaN          NaN
#         scnd_actveCond_tp  220523_1935_08_774130     Limit          New
#         scnd_actveCond_sl  220523_1935_08_441089      Stop  Untriggered
#        first_oc_TPl_short  220523_1935_07_760217     Limit      Created
#   first_oc_EntrySLm_short  220523_1935_07_041088    Market      Created
# see sheets:statuses from responses and drawings:order/position flow 
# after this you would do third.py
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
#                  ||||||||||||||||||||||||||||||||||||||||||||| don't forget to look at != 24
returnAll       = True
howManyReturned = 100
thisCoin        = "tomo"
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



counter_s = 1
for signal in signals:  
    #I had done some tests with 24 as the year
    if (
        # 2 > 1
        signal.id[-11:-9]      != "24"    
        # and
        # signal.get("m_sr")[:6] == 'passed' 
            # and
            # (
            # signal.id[-7:-6] == "3"  #and #thirty-something (it's the 3 in tens digit of the day)
            # or  
            # signal.id[-7:-6] == "2"  #and #twenty-something (it's the 2 in tens digit of the day)
            # signal.id[-7:-5] == '22' #the 20th of the month
        # signal.id              == 'NEAR_202207-2905'
            # )
        # signal.id              == 'MANA_220624-1735' #or
        # signal.id              == 'ASTR_240622-0351' or  
        # signal.id[-8:-7]       == "9"      #month of june
        ):
        # SIGNAL HEADERS-------------------------------------------------------------
        df_signals = pd.DataFrame(columns = [
            'signalID', 
            'm_sr', 
            'bandUpper',
            'close',
            'bandLower',
            'summary',
            'oscillators',
            'moving_averages',
            'leverage'
            ])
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

        if signal_dict.get('leverage') is not None:
            lev = signal_dict.get('leverage')
        else:
            lev = None

        df_signals.loc[counter_s] = [
            signal.id,
            # signal.get("m_sr"), 
            float(signal.get("bandUpper")),
            float(signal.get("bandUpper")),
            float(signal.get("close")),
            float(signal.get("bandLower").replace("x","")), #I accidentally entered an x via insomnia somewhere
            f'{summary_recomm}(B:{summary_buy},S:{summary_sell},N:{summary_neutral})',
            f'{oscillators_recomm}(B:{oscillators_buy},S:{oscillators_sell},N:{oscillators_neutral})',
            f'{moving_averages_recomm}(B:{moving_averages_buy},S:{moving_averages_sell},N:{moving_averages_neutral})',
            f'{lev}'
        ]
        counter_s +=1
        print(df_signals)

        # now for each signal, get oc...and errors
        # ORDERScREATING DOCS===================================================================
        # orderBy/sorting takes place in the concat now
        # thisSymbol = signal.get("ticker").replace("PERP", "") why the fuck was this here?
        ocResponses_docs = db.collection("ordersCreated") \
                .where('aa_signalID', '==', signal.id) \
                .get()
        # ORDERScREATING HEADERS-----------------------------------------------------
        df_ocs = pd.DataFrame(columns=[
            # 'signalID',   
            'comingFrom', 
            'spacetime',

            'orderType',   
            'ordStatus',  
            'side',  

            # new
            'actionTimeNs',
            'transactTimeNs',

            'orderQty',
            'cumQty',
            # 'cumValue',
            # 'cumValueT',
            'avgPrice',

            'leavesValueEv',
            'priceEp',
            'stopLossEp',

            'stopPxEp',
            'stopDirection',
            'closedPnlEv',


            # old:
            # 'docID',
            'orderID'
            ]) 
        # ORDERScREATING ROWS--------------------------------------------------------
        counter_oc = 1
        for ocResponse_doc in ocResponses_docs:
            ocResponse_dict = ocResponse_doc.to_dict()

            # used outside of here or called more than once
            this_aa_comingFrom   = ocResponse_dict.get('aa_comingFrom')
            this_aa_spacetimeUTC = ocResponse_dict.get('aa_spacetimeUTC')[:21]
            this_cumQty        = ocResponse_dict['info'].get('cumQty')
            this_cumValueEV    = ocResponse_dict['info'].get('cumValueEv')
            this_leavesValueEv = ocResponse_dict['info'].get('leavesValueEv')
            this_orderQty      = ocResponse_dict['info'].get('orderQty')

            df_ocs.loc[counter_oc] = [
                # ocResponse_dict.get('aa_signalID')[-4:],
                this_aa_comingFrom,
                this_aa_spacetimeUTC,

                ocResponse_dict['info'].get('orderType'),
                ocResponse_dict['info'].get('ordStatus'),
                ocResponse_dict['info'].get('side'),

                # new from Market (Created, Filled) and Limit (Created, New, Filled, Canceled) 
                fn_timeMicro(ocResponse_dict['info'].get('actionTimeNs')),
                fn_timeMicro(ocResponse_dict['info'].get('transactTimeNs'), "monthToSeconds"),


                this_orderQty,
                this_cumQty,
                # fn_decimalize(ocResponse_dict['info'].get('cumValueEv'   ), 4, True),
                # avgPrice = (cumValueEv/cumQty)/contractSize
                fn_decimalize(float(this_cumValueEV)/int(this_cumQty)/fn_contractSize(phemexSymbol),      4, True) if this_cumQty   != "0" else "x",
                # fn_decimalize(ocResponse_dict['info'].get('leavesValueEv'), 4, True),
                fn_decimalize(float(this_leavesValueEv)/int(this_orderQty)/fn_contractSize(phemexSymbol), 4, True) if this_orderQty != "0" else "x",
                fn_decimalize(ocResponse_dict['info'].get('priceEp'      ), 4, True),
                fn_decimalize(ocResponse_dict['info'].get('stopLossEp'   ), 4, True),    
                 

                # from Stop (Untriggered, Filled, Deactivated)
                fn_decimalize(ocResponse_dict['info'].get('stopPxEp'     ), 4, True),
                ocResponse_dict['info'].get('stopDirection'),
                # from Limit and Stop, actually
                fn_decimalize(ocResponse_dict['info'].get('closedPnlEv'), 2, True),


                # old
                # ocResponse_doc.id[:4],
                ocResponse_dict.get('id')[:50]
            ]
            counter_oc +=1

            # # **********************************************
            # # if you need to print-to-file the json
            # thisName = signal.id + "__" + this_aa_comingFrom
            # fn_jsonResultsToFile(thisName, ocResponse_dict)
            # # **********************************************

        # print(df_ocs)

        # ...and errors
        # ERRORS DOCS===========================================================================
        # orderBy/sorting takes place in the concat now
        error_docs = db.collection("errors") \
            .where('signalID', '==', signal.id) \
            .get()

        # ERRORS HEADERS-------------------------------------------------------------
        df_errors = pd.DataFrame(columns=[
            'signalID'       ,
            'comingFrom'     ,
            'spacetime',
            'errorMessage'   ,         
            'docID'  
            ])
        # ERRORS ROWS----------------------------------------------------------------
        counter_error = 1
        for error_doc in error_docs:
            error_dict = error_doc.to_dict()
            # format  the timestamp to match OC's
            this_serverTimestamp = re.sub('[:\.\s]', '_', str(error_dict.get('serverTimestamp'))[2:26].replace(":","",1).replace("-",""))
            df_errors.loc[counter_error] = [
                error_dict.get('signalID'    )[-4:], #gotta change this now that there's a subAcctName suffix
                error_dict.get('comingFrom'  ),
                this_serverTimestamp,
                error_dict.get('errorMessage')[:70],
                error_doc.id[:5]
            ]
            counter_error +=1
        # print(df_errors)

        # concat df_ocs and df_errors===========================================================
        df_ocsAndErrors = pd.merge(df_ocs, df_errors, how="outer").sort_values("spacetime", ascending=False)

        # colsInOrder = ['signalID','comingFrom','spacetime','orderType','ordStatus',
        #                 'status','side','type','price','docID','errorMessage',
        #                 'orderID']
        colsInOrder = [ 'comingFrom','spacetime',
                        'orderType','ordStatus', 'side',
                        'actionTimeNs', 'transactTimeNs', 
                        'orderQty', 'cumQty', 'avgPrice', 
                        'leavesValueEv', 'priceEp', 'stopLossEp',
                        'stopPxEp', 'closedPnlEv', #'stopDirection', 
                        'errorMessage','orderID']

        df_ocsAndErrors = df_ocsAndErrors[colsInOrder]

        print(df_ocsAndErrors)

        print("~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~")

        print(f'howManyReturned was: {howManyReturned}\n'
              f'counter_s: {counter_s} counter_oc: {counter_oc}')
