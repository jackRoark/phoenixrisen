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
    ROUND(SUM(case when dp_roi > 0 then 1 else 0 end) / COUNT(dp_roi)::numeric * 100, 2) as winrate,
    ROUND(SUM(case when dp_roi > 0 then 1 else 0 end) / COUNT(dp_roi)::numeric * 100, 2)-100 as negrate,
    min(ts_opened) min__ts_opened , max(ts_closed) min__ts_closed
    -- max(ts_opened) max__ts_opened
FROM
    tb_txsClosedPNL
WHERE
    (
        ts_opened > '2022-07-28'
        AND 
        ts_opened < '2022-09-07T14:25:47.495Z'
    )OR(
        ts_opened > '2022-09-10'
    )
    -- AND
    -- vc_symbol <> 'AVAXUSD'
GROUP BY    
    vc_symbol
    -- ,
    -- ts_opened, ts_closed
    -- ,
    -- dp_roi     
-- HAVING --for aggregates, remember?
--     COUNT(dp_roi) > 10
ORDER BY
    -- total_ROI     DESC
    -- avg_total_roi     DESC
    -- count_positive
    winrate DESC
    -- ,
    -- count_all DESC
    -- vc_symbol
    -- sum_negatives
    -- negrate ASC
    -- max__ts_opened DESC
-- 1    OMGUSD	1.93	0.00	1.93	0.32	0.00	0.32	6	0	6	100.00	0.00	2022-07-30T22:26:02.000Z
-- 2	OGNUSD	2.38	-1.19	1.18	0.26	-0.13	0.13	6	3	9	66.67	-33.33	2022-07-31T22:15:32.000Z
-- 3	BITUSD	2.36	-0.71	1.64	0.79	-0.24	0.54	2	1	3	66.67	-33.33	2022-07-29T23:25:16.000Z
-- 4	IMXUSD	2.77	-1.86	0.90	0.25	-0.17	0.08	7	4	11	63.64	-36.36	2022-07-31T18:50:10.000Z
