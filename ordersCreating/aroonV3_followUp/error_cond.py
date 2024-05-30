  
                       Time     symbol   Size     side        posSide Trigger_Price  Type       Status  ageMin_now canceledQ
0   2024-05-29 04:20:08.186    NEOUSDT    1.9  Buy the  Long (merged)        15.519  Stop  Untriggered          18       yes    
1   2024-05-29 04:20:09.234   HBARUSDT    279  Buy the  Long (merged)       0.10567  Stop  Untriggered          18       yes    
2   2024-05-29 04:20:14.162  ALICEUSDT      9  Buy the  Long (merged)         1.301  Stop  Untriggered          18       yes    
3   2024-05-29 04:20:14.374    VETUSDT    819  Buy the  Long (merged)       0.03609  Stop  Untriggered          18       yes    
4   2024-05-29 04:20:14.838    HFTUSDT     96  Buy the  Long (merged)        0.3065  Stop  Untriggered          18       yes    
5   2024-05-29 04:20:15.430   BANDUSDT   16.7  Buy the  Long (merged)        1.7699  Stop  Untriggered          18       yes    
6   2024-05-29 04:20:23.569   IOSTUSDT   1309  Buy the  Long (merged)      0.009031  Stop  Untriggered          18       yes    
7   2024-05-29 04:20:23.601   PROMUSDT    2.6  Buy the  Long (merged)        10.977  Stop  Untriggered          18       yes    
8   2024-05-29 04:20:24.073    EOSUSDT   35.8  Buy the  Long (merged)         0.824  Stop  Untriggered          18       yes    
9   2024-05-29 04:20:24.785    AMBUSDT   1257  Buy the  Long (merged)      0.009404  Stop  Untriggered          18       yes    
10  2024-05-29 04:30:11.494   COMPUSDT  0.441  Buy the  Long (merged)         63.09  Stop  Untriggered           8       no     
11  2024-05-29 04:30:13.098    APTUSDT    2.9  Buy the  Long (merged)          9.49  Stop  Untriggered           8       no     
12  2024-05-29 04:30:14.886    SFPUSDT     13  Buy the  Long (merged)        0.8264  Stop  Untriggered           8       no     
13  2024-05-29 04:30:18.985    ETHUSDT   0.01  Buy the  Long (merged)       3895.68  Stop  Untriggered           8       no     
14  2024-05-29 04:30:19.549   CELOUSDT   31.6  Buy the  Long (merged)         0.881  Stop  Untriggered           8       no     
15  2024-05-29 04:30:19.889   KAVAUSDT   20.1  Buy the  Long (merged)        0.6911  Stop  Untriggered           8       no     
Traceback (most recent call last):
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\connectionpool.py", line 703, in urlopen    httplib_response = self._make_request(
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\connectionpool.py", line 449, in _make_request
    six.raise_from(e, None)
  File "<string>", line 3, in raise_from
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\connectionpool.py", line 444, in _make_request
    httplib_response = conn.getresponse()
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\http\client.py", line 1377, in getresponse
    response.begin()
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\http\client.py", line 320, in begin
    version, status, reason = self._read_status()
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\http\client.py", line 281, in _read_status
    line = str(self.fp.readline(_MAXLINE + 1), "iso-8859-1")
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\socket.py", line 704, in readinto
    return self._sock.recv_into(b)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\ssl.py", line 1242, in recv_into
    return self.read(nbytes, buffer)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\ssl.py", line 1100, in read
    return self._sslobj.read(len, buffer)
ConnectionResetError: [WinError 10054] An existing connection was forcibly closed by the remote host

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\requests\adapters.py", line 489, in send        
    resp = conn.urlopen(
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\connectionpool.py", line 787, in urlopen    retries = retries.increment(
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\util\retry.py", line 550, in increment  
    raise six.reraise(type(error), error, _stacktrace)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\packages\six.py", line 769, in reraise  
    raise value.with_traceback(tb)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\connectionpool.py", line 703, in urlopen    httplib_response = self._make_request(
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\connectionpool.py", line 449, in _make_request
    six.raise_from(e, None)
  File "<string>", line 3, in raise_from
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\urllib3\connectionpool.py", line 444, in _make_request
    httplib_response = conn.getresponse()
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\http\client.py", line 1377, in getresponse
    response.begin()
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\http\client.py", line 320, in begin
    version, status, reason = self._read_status()
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\http\client.py", line 281, in _read_status
    line = str(self.fp.readline(_MAXLINE + 1), "iso-8859-1")
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\socket.py", line 704, in readinto
    return self._sock.recv_into(b)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\ssl.py", line 1242, in recv_into
    return self.read(nbytes, buffer)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\ssl.py", line 1100, in read
    return self._sslobj.read(len, buffer)
urllib3.exceptions.ProtocolError: ('Connection aborted.', ConnectionResetError(10054, 'An existing connection was forcibly closed by the remote host', None, 10054, None))

During handling of the above exception, another exception occurred:

Traceback (most recent call last):
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\ccxt\base\exchange.py", line 604, in fetch      
    response = self.session.request(
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\requests\sessions.py", line 587, in request     
    resp = self.send(prep, **send_kwargs)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\requests\sessions.py", line 701, in send        
    r = adapter.send(request, **kwargs)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\requests\adapters.py", line 547, in send        
    raise ConnectionError(err, request=request)
requests.exceptions.ConnectionError: ('Connection aborted.', ConnectionResetError(10054, 'An existing connection was forcibly closed by the remote host', None, 10054, None))

The above exception was the direct cause of the following exception:

Traceback (most recent call last):
  File "d:\_\gitRepos\phoenixRisen\ordersCreating\aroonV3_followUp\conditionalPositions_loopCheck.py", line 40, in <module>
    list_closedOrders = exchange.fetchClosedOrders(
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\ccxt\phemex.py", line 2856, in fetch_closed_orders
    response = self.privateGetExchangeOrderV2OrderList(self.extend(request, params))
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\ccxt\base\types.py", line 35, in unbound_method
    return _self.request(self.path, self.api, self.method, params, config=self.config)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\ccxt\base\exchange.py", line 3601, in request
    return self.fetch2(path, api, method, params, headers, body, config)
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\ccxt\base\exchange.py", line 3598, in fetch2
    return self.fetch(request['url'], request['method'], request['headers'], request['body'])
  File "C:\Users\newye\AppData\Local\Programs\Python\Python39\lib\site-packages\ccxt\base\exchange.py", line 657, in fetch
    raise NetworkError(details) from e
ccxt.base.errors.NetworkError: phemex GET https://api.phemex.com/exchange/order/v2/orderList?currency=USDT&ordStatus=&ordType=&start=1716854400000&offset=0&limit=200&withCount=true

C:\Users\newye>






