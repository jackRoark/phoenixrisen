
-----------------------------------------------
-- don't forget the sub-acct suffix!
-----------------------------------------------SELECT 
    vc_symbol,
    ts_opened, ts_closed,
    TRUNC(dp_roi::numeric * 100, 2) as "% PNL", 

    TRUNC(
                (
                            (
                            SELECT 
                                SUM(dp_roi)
                            FROM
                                tb_txsClosedPNL_eins
                            WHERE
                                vc_coin = '100PEOPLEUSD'
                            AND
                                ts_opened > '2022-12-17 21:21:00'
                ) * 100)::numeric
   , 2 ) as "total % ROI"
FROM
    tb_txsClosedPNL_eins
WHERE
    vc_coin = '100PEOPLEUSD'
AND
    ts_opened > '2022-12-17 21:21:00'
ORDER BY
    dp_roi

