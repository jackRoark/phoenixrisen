-- which strats (grouped) have the highest returns
-- (with TP of 5 only)
SELECT
    "sn_stratToUse" AS stratToUse,
    -- "sn_atrMultiplierTP",	"sn_atrMultiplierSL",
    -- "vc_symbol",
    -- SUBSTRING("sn_stratToUse", 3, 3) AS sub,
    -- SUM("Total Trades") as numocctt ,
    -- COUNT("sn_stratToUse") as numocc ,
    -- SUM("Total Trades")/COUNT("sn_stratToUse") as perc,
    AVG("Total Return [%]") return_avg,
    SUM("Total Return [%]") return_sum
FROM
    "tb_aps_231202_240121_aroonHTs_v2"
WHERE 1=1
    -- AND "Total Return [%]" > 7 
    -- AND "Total Return [%]" < -5
    AND "sn_atrMultiplierTP" = 5
    -- AND "sn_stratToUse" = 'm_1440_long'
GROUP BY
    "sn_stratToUse"
ORDER BY
--     -- SUBSTRING("sn_stratToUse", 3, 3),
--     stratToUse, 
--     vc_symbol 
    return_sum DESC