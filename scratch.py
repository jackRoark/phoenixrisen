'Market' if Type == '1' else 
'Limit' if Type == '2'  else 
'Stop' if Type == '3'   else 
'StopLimit' if Type == 4   else 
'MarketIfTouched'   if Type == 5   else 
'LimitIfTouched'   if Type == 6   else 
'ProtectedMarket'   if Type == 7   else 
'MarketAsLimit'   if Type == 8   else 
'StopAsLimit'   if Type == 9   else 
'MarketIfTouchedAsLimit'   if Type == 10   else 
'Bracket'   if Type == 11   else 
'BoTpLimit'   if Type == 12   else 
'BoSlLimit'   if Type == 13   else 
'BoSlMarket'   if Type == 14 else 
'error in Type/orderType'

execStatus = 'Aborted' if execStatus == 2 else 'MakerFill' if execStatus == 6 else 'TakerFill' if execStatus == 7 else 'Expired' if execStatus == 8 else 'Canceled' if execStatus == 1 else 'CreateRejected' if execStatus == 19 else 'error_execStatus'

orderType = 'Market' if orderType =='1' else 'Limit' if orderType =='2' else 'Stop' if orderType =='3' else 'StopLimit' if orderType =='4' else 'MarketIfTouched' if orderType =='5' else 'LimitIfTouched' if orderType =='6' else 'error_orderType'

ordStatus = 'Created' if ordStatus == '0' else 'Untriggered' if ordStatus == '1' else 'Deactivated' if ordStatus == '2' else 'Triggered' if ordStatus == '3' else 'Rejected' if ordStatus == '4' else 'New' if ordStatus == '5' else 'PartiallyFilled' if ordStatus == '6' else 'Filled' if ordStatus == '7' else 'Canceled' if ordStatus == '8' else 'error_orderStatus' 