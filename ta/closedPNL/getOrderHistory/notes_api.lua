/orders/activeList          GET	1	Query open orders by symbol
/orders/active	            GET	1	Query open order by orderID
/accounts/accountPositions	GET	1	Query account & position by currency
/accounts/positions         GET	25	Query positions with un-realized-pnl



    
symbol	    String	   which symbol to query	
start	    Integer	   start time range, Epoch millis，available only from the last 2 month	
end	        Integer	   end time range, Epoch millis	
offset	    Integer	   offset to resultset	
limit	    Integer	   limit of resultset, max 200	
ordStatus	String	   order status list filter	
                        New, PartiallyFilled, Untriggered, Filled, Canceled
symbol, start, end, offset, limit, ordStatus

--exchange/order/v2/tradingList (fetchMyTrades) vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
symbol	    String	No	which symbol needs to query	Trading symbols
currency*	String	Yes	which currency needs to query	
execType	Integer	No	order status code list filter	
                New(5), PartiallyFilled(6), Untriggered(1), Filled(7), Canceled(8)
offset*	    Integer	Yes	offset to resultset	
limit*	    Integer	Yes	limit of resultset, max 200	
withCount	boolean	No	if true, result info will contains count info.	true,false
symbol, currency*, execType, offset*, limit*, withCount
--exchange/order/v2/orderList (fetchClosedOrders) vvvvvvvvvvvvvvvvvvvvvvvvvvvvvv
symbol	    String	No	which symbol needs to query	Trading symbols
currency*	String	Yes	which currency needs to query	
ordStatus	Integer	No	order status code list filter	
                New(5), PartiallyFilled(6), Untriggered(1), Filled(7), Canceled(8)
ordType	    Integer	No	order type code list filter	
                Market(1), Limit(2), Stop(3), StopLimit(4), MarketIfTouched(5), LimitIfTouched(6), 
                ProtectedMarket(7), MarketAsLimit(8), StopAsLimit(9), MarketIfTouchedAsLimit(10), 
                Bracket(11), BoTpLimit(12), BoSlLimit(13), BoSlMarket(14)
start*	    Integer	Yes	start time range, Epoch millis，available only from the last 2 month	
end*	        Integer	Yes	end time range, Epoch millis	
offset*	    Integer	Yes	offset to resultset	
limit*	    Integer	Yes	limit of resultset, max 200	
withCount	boolean	No	if true, result info will contains count info.	true,false
symbol, currency*, ordStatus, ordType, start*, end*, offset*, limit*, withCount
--------------------------------------------------------------------------------
fetchCanceledOrders   (symbol = undefined, since = undefined, limit = undefined, params = {})
----------------------------
fetchClosedOrder      (id, symbol = undefined, params = {})
fetchClosedOrders     (symbol = undefined, since = undefined, limit = undefined, params = {})
----------------------------
fetchOpenOrder        (id, symbol = undefined, params = {})
fetchOpenOrders       (symbol = undefined, since = undefined, limit = undefined, params = {})
----------------------------
fetchOrder            (id, symbol = undefined, params = {})
fetchOrders           (symbol = undefined, since = undefined, limit = undefined, params = {})
----------------------------
fetchTrades           () (public)
fetchMyTrades         () (private)

cancelOrder           () – used for canceling a single order
cancelOrders          () - used for canceling multiple orders
cancelAllOrders       () - used for canceling all orders

fetchPosition         () // for a single market
fetchPositions        () // for all positions
fetchAccountPositions () // TODO

================================================================================
None fetchOpenOrder        (id, symbol = undefined, params = {})
True fetchOpenOrders       (symbol = undefined, since = undefined, limit = undefined, params = {})
------------------------------------------
None fetchClosedOrder      (id, symbol = undefined, params = {})
True fetchClosedOrders     (symbol = undefined, since = undefined, limit = undefined, params = {})
------------------------------------------
True fetchOrder            (id, symbol = undefined, params = {})
True fetchOrders           (symbol = undefined, since = undefined, limit = undefined, params = {})
------------------------------------------
True fetchMyTrades         () (private)
------------------------------------------
None fetchPosition         () // for a single market
True fetchPositions        () // for all positions
no   fetchAccountPositions () // TODO
================================================================================
exchange.has['fetchOpenOrder       '] None
exchange.has['fetchOpenOrders      '] True
                                      - 
exchange.has['fetchClosedOrder     '] None
exchange.has['fetchClosedOrders    '] True
                                      - 
exchange.has['fetchOrder           '] True
exchange.has['fetchOrders          '] True
                                      - 
exchange.has['fetchMyTrades        '] True
                                      - 
exchange.has['fetchPosition        '] None
exchange.has['fetchPositions       '] True
exchange.has['fetchPositions       '] no