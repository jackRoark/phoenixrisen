quit()
const ccxt = require ('ccxt')
const exchange = new ccxt.binance({
    enableRateLimit: true,
});
const symbol = 'ETH/BTC'
(async () => {
    await exchange.loadMarkets ()
    while (true) {
        const before = exchange.milliseconds ()
        console.log ('Fetching the orderbook on', exchange.iso8601 (before))
        const orderBook = await exchange.fetchOrderBook(symbol, 10);
        const after = exchange.milliseconds ()
        console.log ('Fetched the orderbook on', exchange.iso8601 (after))
        const difference = after - before
        const remaining = exchange.rateLimit - difference
        console.log ('Remaining wait-time is', remaining, 'milliseconds')
    }
}) ()