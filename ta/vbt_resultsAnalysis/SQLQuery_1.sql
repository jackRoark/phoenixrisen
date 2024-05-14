-- tb_ta_: ('revs_long', 10, 1.5, '1INCHUSDT')
SELECT
    substring("Column" from '''(.*)'','     ) strat,
    substring("Column" from ' ''(.+)USDT'   )   coin,
    -- SUM("Return") _return, 
    SUM("PnL") pnl

FROM
    "tb_ta_231202_240121_aroonHTs_v2"
WHERE 1=1
--     "Total Return [%]" > 7 
    -- "Total Return [%]" < -5
    AND
        substring("Column" from ' ''(.+USDT)'   ) = 'WOOUSDT'
GROUP BY
    strat,
    coin
ORDER BY
    -- SUBSTRING("sn_stratToUse", 3, 3),
    -- strat, coin
    pnl DESC

-- you don't need to do this here by transaction if yoiu already 
-- have tb_aps!