-- view averages of mean_max_min.pgsql
-- while viewing this graph
-- vvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv trio only vvvvvvvvvvvv    

SELECT
    ROUND("Total Return [%]"::DECIMAL, 2) tt 
    -- COUNT("Total Return [%]") as "numOcc"
FROM 
    "tb_aps_220811_230102_inSample"
WHERE
    -- Left("sn_stratToUse", 5) = 'quad_'
    -- AND
  vc_coin <> 'AR'
GROUP BY 
    "Total Return [%]"
ORDER BY
    -- "numOcc" DESC
    "Total Return [%]" desc

-- chart type: bar
-- data direction: vertical
-- use column names as labels: checked 



-- abort