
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
tp    = 0.0705==={MarketIfTouched}-->triggered at 0.0705, filled at 0.0704 (taker)
entry = 0.0702---{Limit}-->filled at 0.0700 (taker)
    current 0.0700
sl    = 0.0695---{Stop}-->Deactivated
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
now testing reduceOnly^/closeOnTrigger* to see if it deactivates
    *cancel other orders in the same direction(side) when necessary
    ^closing the previous position by issuing the exact same order but in the opposite direction with reduceOnly 
     option to prevent an unwanted exposure increase 
and PostOnly

ENJ
long_ENTRY_breakout trigger = 1.0671-->triggered, then went up to 1.0701-->canceled it. shoulda done LIMIT
long_ENTRY_breakout limit   = 1.0670
    current 1.0666
long_SL trigger = 1.0587
long_SL limit   = 1.0587

ATOM
long_ENTRY_dip, {LimitIfTouched}trigger:17.992,limit:17.991--should be maker--filled at 17.986 (taker)
17993 price when order placed
17992 trigger
    17986 price dipped, trigger happened, limit placed but since higher than current, got filled as taker
17991 limit 
17986 filled
ok, so far so good, now let's try this again with PostOnly, put let's close this first with Limit:
current: 18.034
long_TP (type="Limit") limit= 18.035-->filled at 18.035
and might as well go ahead and try "timeInForce": "PostOnly" --> did get maker, but it's hard to tell if it was because of this
ok, so back to:
ok, so far so good, now let's try this again with PostOnly:
ATOM_220504_0304.json:
current: 17.974
long_ENTRY_dip {LimitIfTouched}trigger:17.973,limit:17.972("timeInForce": "PostOnly")
dipped to 17.953, got triggered but couldn't place limit order of 17.972 because it's higher than 17.953 (and it would 
    close at market) so it was Canceled
# ~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~~
ok so fuck PostOnly. now see if I need reduceOnly. first try without it:
breakout with tp=limit:
SUSHI (SUSHI_220504_0338.json)
current 2.395
long_ENTRY_breakout {StopLimit}trigger:2.396,limit:2.396-->triggered, then few minutes later filled
now TP and SL withOUT reduceOnly:
current 2.401
long_TP_limit {Limit} limit   = 2.402-->filled when price jumped 
didn't get a chance to enter SL
~~~~
trying again:
current 2.415
long_ENTRY_breakout 2.416/2.416 tiggered, few seconds later, filled
now hurry: TP and SL:
current 2.410
long_SL 2.409-->Untriggered, stayed that way after TP was hit. -->canceling it
long_TP_limit 2.411-->triggered, filled two seconds later
~~~~
(btw, all of the above have been maker!)
first canceled Untriggered SL----> it turned into Deactivated?!? after I canceled? and why was the SL jsonreturned no- 
    where to be found
now with reduceOnly:
SOL
current 87.432
long_ENTRY_breakout 510, triggered, now it's 575, NOT filled-->canceled
long_SL 87.400/400, forgot reduceOnly, canceling. done. again:
long_SL 87.400/400, 'reduceOnly': True Untriggered
long_TP_limit , 'reduceOnly': True TE_REDUCE_ONLY_ABORT
entry again (leaving above sl there):
long_ENTRY_limit 87.713, filled at 87.706
long_TP_limit 87.884/884, 'reduceOnly': True -->filled at 920
but the SL is still there, Untriggered
gonna query it to confirm it's reduce only
yep: SOL_220504_0428.json
canceling it..see if it turns into Deactivated-->it did
~~~~
close on trigger:
AAVE
entry:
    current: 147.68
    long_ENTRY_breakout  147.69/147.69
    long_ENTRY_breakout  147.72/147.72 did a second by accident
tp closeOnTrigger
    long_TP_limit 147.78 WITH closeOnTrigger filled
    long_TP_limit 147.78 WITH closeOnTrigger filled
sl 147.55 closeOnTrigger --remained Untriggered
gonna close remaining positions
cancelAllOrders  conditionalOrdersOnly nice
~~~~
here we goooooooooo
on signal, send sl price (entry is market):
entry+sl:
    long_EntrySL_market
...and tp price:
tp:
    long_TP_limit
-->when the TP hit, even though it wasn't connected, the SL Deactivated!
~~~~
and now we move to shorts:
short_EntrySLm_TPl all set 
as well as long_EntrySLm_TPl

pprrrthh