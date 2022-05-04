
    # above went through as LIMIT!

    # when stoplimit w/<current:
    # TE_RISING_TRIGGER_DIRECTLY
    # Details: Conditional order would be triggered immediately

# stopLimitOrder = exchange.create_order(symbol, 'StopLimit', 'buy', amount, 20000, {'stopPx': 70000, "triggerType": "ByLastPrice"})



I now have a 

2.565 TP ≥ 2.565 (LP) LimitIfTouched

2.555 SL ≤ 2.555 (LP) StopLimit --> filled, nothing happened to the other because the position had 2 open

new SL:
2.550 SL ≤ 2.550 (LP) StopLimit --> TP was hit and this stayed "Untriggered"


price is  11,000
    Trader A {buy limit order} hopes that the price goes down to EUR {10,000}
        Trader B, {sell limit order} to sell 2 BTC at EUR {10,000}.
            Trader A is MAKER
            Trader B is TAKER
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
do tests here
algo:
limit buy below current, then  --> should be maker --> MAKER
limit sell above current

UNI
testing entry, stoplimit, trigger > limit --> should be maker
    100 trigger--> create a limit order for 90
    90  limit

    tp, LimitIfTouched, triggerred

DOT 
market bracket
tp    = 14.700---MarketIfTouched 14.663, filled at 14.665
entry = 14.600---filled at 14.634
sl    = 14.500---trigger 14.584, but Deactivated
(the sl and tp qty were PositionSize, so whichever one doesn't get used will be Deactivated)

TRX
limit bracket
tp    = 0.0705==={MarketIfTouched}-->triggered at 0.0705, filled at 0.0704 (maker)
entry = 0.0702---{Limit}-->filled at 0.0700 (maker)
    current 0.0700
sl    = 0.0695---{Stop}-->Deactivated
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
now testing reduceOnly/closeOnTrigger* to see if it deactivates
    *cancel other orders in the same direction(side) when necessary
ENJ

long_ENTRY_breakout trigger = 1.0671-->triggered, then went up to 1.0701-->canceled it. shoulda done LIMIT
long_ENTRY_breakout limit   = 1.0670
    current 1.0666
long_SL trigger = 1.0587
long_SL limit   = 1.0587

