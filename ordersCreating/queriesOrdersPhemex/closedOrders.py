# fetchClosedOrders ************************************************************
#region
# not to be confused with CLosed Positions which doesn't exist
# gets 20 individual order responses with one of the following statuses:
# Filled Deactivated Canceled Rejected
# has cumValueEv priceEp closedPnlEv but I don't know if I'm gonna need this 
# yet-->yes, but getting it at signals_aa.py
# https://github.com/phemex/phemex-api-docs/blob/master/Public-Contract-API-en.md#queryorder
# from positions.py
# misnomer because includes untriggered
from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
sys.path.append(str(Path(__file__).resolve().parents[2] / 'ordersCreating/gcf_aroon_v3'))
from fns_ccxt import * # includes fn_getExchangeForThisSubAcct, fns_misc
import pandas as pd
pd.set_option('display.max_rows', 1001)
pd.set_option('display.max_columns', 1002)
pd.set_option('display.width', 1003)
pd.set_option('display.max_colwidth', 150)
import json

#endregion
thisSubAcct = 'gift' # |||||||||||||||||||||||||||||||||||||||||||||||||||||||||
coin        = 'PENDLEUSDT' # ||||||||||||||||||||||||||||||||||||||||||||||||||||||||||
#region: foo
exchange    = fn_getExchangeForThisSubAcct(thisSubAcct)
symbol_phemex = fn_phemexSymbolFromTVsymbol(coin)


# omit symbol param for all coins
allOrOne = f"'symbol': {symbol_phemex},"
allOrOne2 = f'{symbol_phemex},'
if coin == 'all':
    allOrOne = ''
    allOrOne2 = ''

#endregion
params_fetchedClosedOrders = {
                              'symbol': symbol_phemex, # comment out for all 1of2 #||||||||||||||||||||||||||||||||    
                              'currency': 'USDT', 
                              'ordStatus': '', #1 see below for number # New(5), PartiallyFilled(6), Untriggered(1), Filled(7), Canceled(8) 
                              'ordType'  : '', #3 see below for number  # Market(1),Limit(2),Stop(3),StopLimit(4),MarketIfTouched(5),LimitIfTouched(6),ProtectedMarket(7),MarketAsLimit(8),
                                                                       # StopAsLimit(9),MarketIfTouchedAsLimit(10),Bracket(11),BoTpLimit(12),BoSlLimit(13),BoSlMarket(14)
                              'start': fn_epochIso('2025-04-23 16:11:00'), #   
                              'end'  : fn_epochIso('2025-04-23 16:43:00'), 
                              'offset': 0, 'limit': '200', 'withCount':'true' } # currency*, start*, end*, offset*, limit*
#region: ast.literal_eval
# test_ = f"{{'symbol': '{symbol_phemex}',}}"
# test2 = json.loads(test_)
# print('type::', type(test_))
# print('type::', type(test2))
# import ast
# test3 = ast.literal_eval(test_)
# print(type(test3))
# quit()
#endregion
json_orderHistory = exchange.fetchClosedOrders(
                                                symbol_phemex,  # comment out for all 2of2 #||||||||||||||||||||||||||||||||
                                                params=params_fetchedClosedOrders)
#region:  csv-------------------------------------------------------------------
# printed2 = fn_jsonResultsToFile('fetchClosedOrders_ZEC', json_orderHistory, inboundIsJSON=True, appendDateSuffix=True, sort_keys=False)
# print("open this file for json returned: ", printed2)
# ------- json------------------------------------------------------------------
# df_trades = pd.DataFrame(json_orderHistory)
# df_trades.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/fetchClosedOrders_2025-02-25.csv')
#endregion

print('len all from server before loop filter::', len(json_orderHistory))
counter = 1
list_orderHistoryVars = []
for order in json_orderHistory:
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

    actionBy      = order['info'].get('actionBy')
    tradeType     = order['info'].get('tradeType')
#region: number representations

    side = ('Buy  the' if side == '1' else 
            'Sell the' if side == '2' else 
            'error_side')
    posSide_blurb = ('Long (merged)'    if posSide == '1' else 
                     'Short (merged)'   if posSide == '2' else 
                     'Merged (onewway)' if posSide == '3' else 
                     'error_posSide')
    ordType = ('Market'         if ordType =='1' else
              'Limit'           if ordType =='2' else
              'Stop'            if ordType =='3' else
              'StopLimit'       if ordType =='4' else
              'MarketIfTouched' if ordType =='5' else
              'LimitIfTouched'  if ordType =='6' else
              'ProtectedMarket' if ordType =='7' else
              'MarketAsLimit '  if ordType =='8' else
              'StopAsLimit '    if ordType =='9' else
              'MarketIfTouchedAsLimit' if ordType =='10' else
              'Bracket'                if ordType =='11' else
              'BoTpLimit'              if ordType =='12' else
              'BoSlLimit'              if ordType =='13' else
              'BoSlMarket'             if ordType =='14' else
              'error_ordType::' + ordType)
    execStatus = ('Aborted'        if execStatus == '2' else
                  'MakerFill'      if execStatus == '6' else
                  'TakerFill'      if execStatus == '7' else
                  'Expired'        if execStatus == '8' else
                  'Canceled'       if execStatus == '11' else
                  'CreateRejected' if execStatus == '19' else
                  'error_execStatus::' + execStatus) 
    ordStatus = ('Created'         if ordStatus == '0' else
                 'Untriggered'     if ordStatus == '1' else
                 'Deactivated'     if ordStatus == '2' else
                 'Triggered'       if ordStatus == '3' else
                 'Rejected'        if ordStatus == '4' else
                 'New'             if ordStatus == '5' else
                 'PartiallyFilled' if ordStatus == '6' else
                 'Filled'          if ordStatus == '7' else
                 'Canceled'        if ordStatus == '8' else
                 'error_orderStatus') 
    tradeType = ('(no trade)'         if tradeType == '0' else
                 'Trade'     if tradeType == '1' else
                #  'Deactivated'     if tradeType == '2' else
                #  'Triggered'       if tradeType == '3' else
                 'Funding'        if tradeType == '4' else
                #  'New'             if tradeType == '5' else
                 'LiqTrade' if tradeType == '6' else
                 'AdlTrade'          if tradeType == '7' else
                #  'Canceled'        if tradeType == '8' else
                 'error_tradeType::' + tradeType) 
    
#endregion
    createdAt_milli = float(order['info'].get('createdAt'))
    createdAt_sec   = int(createdAt_milli / 1e3)
    nowEpoch_sec    = fn_epochIso('now_epoch')
    age_min = int((nowEpoch_sec - createdAt_sec) / 60)

    tpOrSl   = 'sl'
    thisType = 'nuthinYet'
    if tpOrSl == 'tp':
        thisType = '5' # 'MarketIfTouched'
    elif tpOrSl == 'sl':
        thisType = '3' # 'Stop'
    else:
        thisType = 'error_type'

    if (1==1
        #  and  ordStatus == 'Untriggered' # still conditional
       # and  ordStatus == 'Filled'      # a position now
        #  and  Size == '0'                # PositionSize (the sl and tp)
        #  and  Type == thisType
        ):
        list_orderHistoryVars.append(
            {
                'symbol'        : symbol        , 
                'Time'          : Time          ,
                'updatedAt'     : updatedAt     , 
                'Size'          : Size          ,

                'side'          : side          ,
                'posSide_blurb' : posSide_blurb ,

                'Order_Price'   : Order_Price   , 
                'execPriceRp'   : execPriceRp   ,
                'Value'         : Value         ,
                'Trigger_Price' : Trigger_Price ,

                'Type'          : ordType       ,

                'Status'        : ordStatus     ,
                'execStatus '   : execStatus    ,

                # 'ID'      : ID     , 
                'age_min' : age_min, # for ordersCreating\aroonV3_followUp\conditionalPositions_loopCheck.py
                'posSide' : posSide, # for ordersCreating\aroonV3_followUp\scratch_fn_updateSL.py

                'actionBy'  : actionBy, 
                'tradeType' : tradeType
            }
        )
#region: if len > 10, print head, tail, etc
## if len(list_orderHistoryVars) > 10:
##     df_orderHistory = pd.DataFrame(list_orderHistoryVars).sort_values(by='Time', ascending=[True])
##     print(df_orderHistory.head(5))
##     print(df_orderHistory.tail(5))
##     df_orderHistory.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/orderHistory240401.csv')
## elif len(list_orderHistoryVars) > 0:
##     df_orderHistory = pd.DataFrame(list_orderHistoryVars).sort_values(by='Time', ascending=[True])
##     print(df_orderHistory)
##     df_orderHistory.to_csv('D:/_/gitRepos/phoenixRisen/ta/f_write/orderHistory240401.csv')
## else:
##     print('zero')
#endregion

if len(list_orderHistoryVars) != 0:
    # df_orderHistory = pd.DataFrame(list_orderHistoryVars).sort_values(by=['symbol', 'Time', 'updatedAt'], ascending=[True, True, True])
    df_orderHistory = pd.DataFrame(list_orderHistoryVars).sort_values(by=['symbol', 'updatedAt'], ascending=[True, True])
    # df_orderHistory = df_orderHistory.sort_values(by=['symbol', 'createdAt'], ascending=[True, True])

    # shorten Time: convert to str, then slice
    # 2024-11-27 20:39:05.226000+00:00
    df_orderHistory['Time'] = df_orderHistory['Time'].astype(str).str[2:19:1]
    df_orderHistory['updatedAt'] = df_orderHistory['updatedAt'].astype(str).str[2:19:1]

    print(df_orderHistory)
else:
    print('empty');quit()
#region: foo

for i in range(len(df_orderHistory)):
    symbol    = df_orderHistory.iloc[i]['symbol'].replace('u10', '10')
    type      = df_orderHistory.iloc[i]['Type']
    time      = str(df_orderHistory.iloc[i]['Time'])
    updatedAt = str(df_orderHistory.iloc[i]['updatedAt'])
    
    size        = df_orderHistory.iloc[i]['Size']
    orderPrice  = df_orderHistory.iloc[i]['Order_Price']
    execPriceRp = df_orderHistory.iloc[i]['execPriceRp']
    status      = df_orderHistory.iloc[i]['Status']

    side        = df_orderHistory.iloc[i]['side']
    posSide     = df_orderHistory.iloc[i]['posSide']
    
    posSide_blurb = ('Long (merged)'    if posSide == '1' else 
                     'Short (merged)'   if posSide == '2' else 
                     'Merged (onewway)' if posSide == '3' else 
                     'error_posSide')
    
    if (type == 'Market' or type == 'Stop') and status == 'Filled':# why did I include "or type == 'Stop'"? here
        print(
            f'\n{symbol}\n'
            f'{     time[0:14:1]} {type} {execPriceRp} [{size}] {side} {posSide_blurb} ({status}) one'
        )
    elif type == 'Limit':
        print(
            f'{updatedAt[0:14:1]}  {type} {orderPrice} [{size}] {side} {posSide_blurb} ({status}) two'
        )
    elif type == 'Stop':
        print(
            f'{updatedAt[0:14:1]}  {type} {orderPrice} [{size}] {side} {posSide_blurb} ({status}) three'
        )
    else:
        print('error Type trade::', type, 'four')

#endregion