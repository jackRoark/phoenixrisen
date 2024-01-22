-- USELESS -- it returns all strats
-- which strats (grouped) have the highest returns
-- (with TP of 5 only)
-- and
-- which COINS (grouped) have the highest returns
-- (with TP of 5 only)

-- both : get all the strats for the winning coins of the former
WITH cte_symbols AS(
        SELECT
            "vc_symbol" ,
            "sn_stratToUse",
            SUM("Total Return [%]") return_sum, 
            -- SUM("Win Rate [%]")     >= 30 

        FROM
            "tb_aps_231202_240121_aroonHTs_v2"
        WHERE 1=1
            -- AND "Total Return [%]" > 7 
            -- AND "Total Return [%]" < -5
            AND "sn_atrMultiplierTP" = 5   -- ||||
        GROUP BY
            "sn_stratToUse", "vc_symbol"
        HAVING
            SUM("Total Return [%]") > 0
)
SELECT DISTINCT
    "sn_stratToUse" AS stratToUse
    -- SUBSTRING("sn_stratToUse", 3, 3) AS sub,
    -- SUM("Total Trades") as numocctt ,
    -- COUNT("sn_stratToUse") as numocc ,
    -- SUM("Total Trades")/COUNT("sn_stratToUse") as perc_tt_strat,
    -- AVG("Total Return [%]"),
    -- SUM("Total Return [%]") return_sum
FROM
    -- "tb_aps_231202_240121_aroonHTs_v2"
    cte_symbols
-- WHERE

GROUP BY
    "sn_stratToUse"
-- ORDER BY
--     -- SUBSTRING("sn_stratToUse", 3, 3),
--     -- stratToUse, 
--     return_sum DESC
