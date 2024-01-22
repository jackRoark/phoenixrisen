-- which strats have the highest returns
SELECT
    "sn_stratToUse" AS stratToUse,
    -- SUBSTRING("sn_stratToUse", 3, 3) AS sub,
    SUM("Total Trades") as numocctt ,
    COUNT("sn_stratToUse") as numocc ,
    SUM("Total Trades")/COUNT("sn_stratToUse") as perc,
    AVG("Total Return [%]"),
    SUM("Total Return [%]")
FROM
    "tb_aps_231202_240121_aroonHTs_v2"
-- WHERE
--     "Total Return [%]" > 7 
    -- "Total Return [%]" < -5
GROUP BY
    "sn_stratToUse"
ORDER BY
    -- SUBSTRING("sn_stratToUse", 3, 3),
    stratToUse, 
    numocc DESC

-- SELECT
--     "vc_symbol",
--     "sn_stratToUse",
--     "sn_atrMultiplierTP",
--     "Total Trades",
--     "Total Return [%]"
-- FROM
--     "tb_aps_231102_231219_aroonHTs_v2"
-- WHERE
--     -- "Total Return [%]" > 7 
--     -- AND 
--     "sn_stratToUse" = 'm_360_short'