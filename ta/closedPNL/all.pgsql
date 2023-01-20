-- cummulative winrate after each trade
-----------------------------------------------
-- don't forget the sub-acct suffix!
-----------------------------------------------
SELECT
    vc_symbol                                                          as coin,
    ts_opened,
    in_totalsize                                                       as contracts,
    to_char((dp_pnlrealised)                                 , '0D99') as pnl,
    to_char(SUM(dp_pnlrealised) OVER (ORDER BY ts_opened ASC), '0D99') as pnl_Cum,
    to_char((dp_roi)                                         , '0D99') as roi,
    to_char(SUM(dp_roi)         OVER (ORDER BY ts_opened ASC), '0D99') as roi_Cum

    , 
    
    -- COUNT(dp_roi)                                                                     as total,
            case when dp_roi > 0 then 1 else 0 end                              as won_bool,
            case when dp_roi < 0 then 1 else 0 end                              as lost_bool,


        -- the positives
        SUM(case when dp_roi > 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC) as wins_cum,
    
        -- the negatives
        SUM(case when dp_roi < 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC) as losses_cum,
    
        -- both_sum
        SUM(case when dp_roi < 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC)
        +
        SUM(case when dp_roi > 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC)  as both_cum, 

        -- --both_count
        -- COUNT(dp_roi) as both_count,
        --winrate
        -- SUM(case when dp_roi > 0 then 1 else 0 end)/COUNT(dp_roi) as winrate
        -- WE DON'T wanna use COUNT(dp_roi) here because we need cum


        -- winrate CUMULATIVE (wins_cum/both_sum)  -------------------------------------------
        ROUND(

            -- the positives
            SUM(case when dp_roi > 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC)
        
            / --divided by

            -- both_sum
            (
            SUM(case when dp_roi < 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC)
            +
            SUM(case when dp_roi > 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC)
            )
        
        ::float 
        * 100 
        ) as winrate_cum

    -- COUNT(dp_roi)                                                                     as total,
    --         SUM(case when dp_roi > 0 then 1 else 0 end)                               as wins,
    --         SUM(case when dp_roi < 0 then 1 else 0 end)                               as losses,            
    -- to_char(SUM(case when dp_roi > 0 then 1 else 0 end)/COUNT(dp_roi)::float, '0D99') as winrate,

FROM
    tb_txsClosedPNL_eins
WHERE
     ts_opened > '2022-12-17 21:50:00'
AND
    vc_symbol = '100PEOPLEUSD'
    -- vc_symbol = 'SUSHIUSD'
ORDER by
	-- vc_symbol,
    -- dp_pnlrealised DESC
    ts_opened DESC
   
   
-- SELECT
--     ts_opened,
--         -- winrate CUMULATIVE (wins_cum/both_sum)  -------------------------------------------
--         ROUND(

--             -- the positives
--             SUM(case when dp_roi > 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC)
        
--             / --divided by

--             -- both_sum
--             (
--             SUM(case when dp_roi < 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC)
--             +
--             SUM(case when dp_roi > 0 then 1 else 0 end) OVER (ORDER BY ts_opened ASC)
--             )
        
--         ::float 
--         * 100 
--         ) as winrate_cum

-- FROM
--     tb_txsClosedPNL_eins
-- WHERE
--      ts_opened > '2022-12-17 21:50:00'
-- AND
--     vc_symbol = '100PEOPLEUSD'
--     -- vc_symbol = 'SUSHIUSD'
-- ORDER by
-- 	-- vc_symbol,
--     -- dp_pnlrealised DESC
--     ts_opened DESC