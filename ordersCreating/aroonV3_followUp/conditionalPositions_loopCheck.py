# fetchClosedOrders ************************************************************
#region
# from trades.py, closedOrders.py
# this should've been called conditionalOrders_... , not ...Positions..
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[1] / 'gcf_placeOrderLoop'))
thisFolderPath = str(Path(__file__).resolve().parents[0]) 
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 1002)
pd.set_option('display.width', 1003)
pd.set_option('display.max_colwidth', 150)
import time

#endregion

while 1 == 1:

    tuples_tpSlSubaccts = [
        # (1, 1, 'zwei'),
        # (2, 1, 'drei'),
        (3, 1, 'sieben')
        ]

    for tup in tuples_tpSlSubaccts:

        thisSubAcct   = tup[2]
        # thisStartDate = '2024-06-05 00:00:00'
        thisStartDate = fn_epochIso('250814_1106')
        ageMin_max    = 11

        thisFileName = 'log_26_' + thisSubAcct + '_' + str(thisStartDate)[:10] + '.txt'
        thisFilePath = thisFolderPath + '\\' + thisFileName

        exchange = fn_getExchangeForThisSubAcct(thisSubAcct)

        params_fetchedClosedOrders = {
                                    #   'symbol': symbol_phemex, # comment out for all 1of2 #|||
                                    'currency': 'USDT', 
                                    'ordStatus': '', # see below for number  
                                    'ordType'  : '', # see below for number
                                    'start': fn_epochIso(thisStartDate), 
                                    #   'end'  : fn_epochIso('2024-03-25 12:59:59'), 
                                    'offset': 0, 'limit': 200, 'withCount':'true'
                                    } # currency*, start*, end*, offset*, limit*

        list_closedOrders = exchange.fetchClosedOrders(
                                                        # symbol_phemex,  # comment out for all 2of2 #|||
                                                        params=params_fetchedClosedOrders)
        # if len(list_closedOrders) == 0:print('empty');quit()
        # printed = fn_jsonResultsToFile('fetchClosedOrders', list_closedOrders, inboundIsJSON=True, appendDateSuffix=False, sort_keys=False)
        # print("open this file for json returned: ", printed)

        list_conditionalOrders = []
        #region: all, for debug
        ## for infoKey in list_closedOrders:
        ##     list_conditionalOrders.append(
        ##         infoKey['info']
        ##     )
        ## df_conditionalOrders = pd.DataFrame(list_conditionalOrders)
        ## print(df_conditionalOrders)
        ## quit()
        #endregion
        for order in list_closedOrders:
            ordStatus_number =       order['info'].get('ordStatus') # this can be filtered in the params, client-side
            orderQtyRq_int   = float(order['info'].get('orderQtyRq'))
            if (ordStatus_number == '1' # 'Untriggered' -->no longer needed with condition below?--->move to params
                and
                orderQtyRq_int > 0      # qty of coin to order, meaning it's not an open position yet, otherwise it would be
                ):                      # replaced by SL and TP with each size=0 ('PositionSize')
                symbol        = order['info'].get("symbol")
                Time          = fn_epochIso(order['info'].get('createdAt'))
                updatedAt     = fn_epochIso(order['info'].get('updatedAt'))
                Size          = order['info'].get("orderQtyRq")
                
                side          = order['info'].get("side")
                posSide       = order['info'].get("posSide")

                Order_Price   = order['info'].get("priceRp")
                execPriceRp   = order['info'].get("execPriceRp")
                Value         = order['info'].get('orderValueRv')
                Trigger_Price = order['info'].get('stopPxRp')

                ordType       = order['info'].get('ordType')
                Type          = order['info'].get('ordType')
                ordStatus     = order['info'].get('ordStatus')
                execStatus    = order['info'].get('execStatus')
                ID            = order['info'].get('orderId')

        #region: number representations
                side = ('Buy the'  if side == '1' else 
                        'Sell the' if side == '2' else 
                        'error_side')    
                posSide_cancel = ('Long' if posSide == '1' else # moved above posSide so
                                'Short' if posSide == '2' else 
                                'Merged' if posSide == '3' else 
                                'error_posSide_cancel')
                posSide = ('Long (merged)'    if posSide == '1' else 
                        'Short (merged)'   if posSide == '2' else 
                        'Merged (onewway)' if posSide == '3' else 
                        'error_posSide')
                ordType = ('Market'          if ordType =='1' else
                        'Limit'           if ordType =='2' else
                        'Stop'            if ordType =='3' else
                        'StopLimit'       if ordType =='4' else
                        'MarketIfTouched' if ordType =='5' else
                        'LimitIfTouched'  if ordType =='6' else
                        'error_ordType')        
                execStatus = ('Aborted'        if execStatus == '2' else
                            'MakerFill'      if execStatus == '6' else
                            'TakerFill'      if execStatus == '7' else
                            'Expired'        if execStatus == '8' else
                            'Canceled'       if execStatus == '11' else
                            'CreateRejected' if execStatus == '19' else
                            'error_execStatus::' + execStatus)         
                ordStatus = ('Created'        if ordStatus == '0' else
                            'Untriggered'     if ordStatus == '1' else
                            'Deactivated'     if ordStatus == '2' else
                            'Triggered'       if ordStatus == '3' else
                            'Rejected'        if ordStatus == '4' else
                            'New'             if ordStatus == '5' else
                            'PartiallyFilled' if ordStatus == '6' else
                            'Filled'          if ordStatus == '7' else
                            'Canceled'        if ordStatus == '8' else
                            'error_orderStatus') 
        #endregion
                
                # cancel the order if not hit by bar3-----------------------------------------------------------------------
                # get age````````````````````````````````
                createdAt_milli = float(order['info'].get('createdAt'))
                createdAt_sec   = int(createdAt_milli / 1e3)
                nowEpoch_sec    = fn_epochIso('now_epoch')
                ageMin_now = int((nowEpoch_sec - createdAt_sec) / 60)
                # cancel order``````````````````````````
                canceledQ = 'no '
                # if ageMin_now > ageMin_max:
                #     # Deactivate/Cancel
                #     params = {'posSide': posSide_cancel}
                #     response_cancelOrder = exchange.cancelOrder(ID, symbol, params)
                #     # print('response_cancelOrder::', response_cancelOrder)
                #     canceledQ = 'yes'
                # log ``````````````````````````````````
                now_utc_iso =  str(fn_epochIso('now_iso'))[:23]
                blurb = f'\n{now_utc_iso} canceledQ::{canceledQ} ageMin_now::{ageMin_now} ageMin_max::{ageMin_max} {symbol} '
                with open(thisFilePath, 'a') as f_log26:
                    f_log26.write(blurb)

                list_conditionalOrders.append(
                    {
                        'symbol'        : symbol        ,
                        'Time'          : str(Time)[:23]          ,
                        'updatedAt'     : updatedAt     ,
                        'Size'          : Size          ,

                        'side'          : side          ,
                        'posSide'       : posSide       ,

                        'Order_Price'   : Order_Price   ,
                        'execPriceRp'   : execPriceRp   ,
                        'Value'         : Value         ,
                        'Trigger_Price' : Trigger_Price ,

                        'Type'          : ordType       ,

                        'Status'        : ordStatus     ,
                        'execStatus '   : execStatus    ,

                        'ID'            : ID            ,

                        'ageMin_now'   : ageMin_now , 
                        'canceledQ' : canceledQ
                    }
                )
            else:
                # print(f'ordStatus_number was {ordStatus_number} instead of "1" (Untriggered)')
                pass

        if len(list_conditionalOrders) != 0:
            df_conditionalOrders = pd.DataFrame(list_conditionalOrders).sort_values(by='Time', ascending=[True])
            df_conditionalOrders = df_conditionalOrders[['Time', 'symbol', 'Size', 'side', 'posSide', 'Trigger_Price', 'Type', 'Status','ageMin_now', 'canceledQ']]
            print(df_conditionalOrders)
        else:
                print(str(fn_epochIso('now_iso'))[:23], thisSubAcct, 'empty')#;quit()

    print('sleeping...')
    time.sleep(5.5*60)
