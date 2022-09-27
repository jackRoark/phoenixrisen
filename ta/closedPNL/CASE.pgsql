/* for each coin, get the 
total of its positive PNL values
total of its negative PNL values
total PNL
how many positive PNL values
how many negative PNL values

*/
SELECT 
    vc_symbol,
    -- ts_opened, ts_closed,
    -- dp_roi ,
    ROUND(SUM(case when dp_roi > 0 then dp_roi else 0 end)::numeric, 2) as sum_positives,
    ROUND(SUM(case when dp_roi < 0 then dp_roi else 0 end)::numeric, 2) as sum_negatives,
    trunc(SUM(dp_roi)::decimal, 2)                                      as total_ROI,
    ROUND(avg(case when dp_roi > 0 then dp_roi else 0 end)::numeric, 2) as avg_positives,
    ROUND(avg(case when dp_roi < 0 then dp_roi else 0 end)::numeric, 2) as avg_negatives,
    trunc(avg(dp_roi)::decimal, 2)                                      as avg_total_ROI,
    SUM(case when dp_roi > 0 then 1 else 0 end)                         as count_positive,
    SUM(case when dp_roi < 0 then 1 else 0 end)                         as count_negative,
    COUNT(dp_roi)                                                       as count_all ,
    ROUND(SUM(case when dp_roi > 0 then 1 else 0 end) / COUNT(dp_roi)::numeric 
    ROUND(SUM(case w
    ROUND(SUM(case when dp_roi > 0 then 1 else 0 end) / COUNT(dp_roi)::numeric * 100, 2)-100 as negrate
    -- min(ts_opened) min__ts_opened , max(ts_closed) min__ts_closed
    max(ts_opened) max__ts_openedd
FROM
    tb_txsClosedPNL
WHERE
   (
        ts_opened > '2022-07-01'
        AND 
        ts_opened < '2022-09-07T14:25:47.495Z'
    )OR(
        ts_opened > '2022-09-10'
    )
    -- AND   vc_-- symbol <> 'AVAXUSD'
GROUP BY    
    vc_symbol
    -- ,
    -- ts_opened, ts_closed
    -- ,
    -- dp_roi     
-- HAVING --for aggregates, remember?
--     COUNT(dp_roi) > 10
ORDER BY
    -- -- al_ROI     DESC
    -- avg_total_roi     DESC
    -- count_positive
   --  rate DES,
 
    ,  --  nt_all DESC
    -- vc_symbol
    -- sum_negatives
    -- negrate ASC
   min_-- max__ts_opened DESC36.36	2022-07-31T18:50:10.000Z
36.36	2022-07-31T18:50:10.000Z
C4	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
63.64	-36.36	2022-07-31T18:50:10.000Z
64	-36.36	2022-07-31T18:50:10.000Z
.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
64	-36.36	2022-07-31T18:50:10.000Z5
	6.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
	63.64	-36.36	2022-07-31T18:50:10.000Z
63.64	-36.36	2022-07-31T18:50:10.000Z
