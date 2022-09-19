SELECT 
    dp_roi , 
        (
            SELECT sum(dp_roi) as sum_roi
            FROM tb_txsClosedPNL
            WHERE 
                ts_opened > '2022-06-01' AND 
                vc_symbol = '1000000NFTUSD'
            -- GROUP BY vc_symbol

        ),
        (
            SELECT COUNT(dp_roi) as wins
            FROM tb_txsClosedPNL
            WHERE 
                ts_opened > '2022-06-01' AND 
                vc_symbol = '1000000NFTUSD' AND
                dp_roi > 0

        ),
        (
            SELECT COUNT(dp_roi) as total
            FROM tb_txsClosedPNL
            WHERE 
                ts_opened > '2022-06-01'  AND 
                vc_symbol = '1000000NFTUSD' 

        )
FROM   
    tb_txsClosedPNL
WHERE
    ts_opened > '2022-06-01'
AND
    vc_symbol = '1000000NFTUSD'
-- AND
--     -- abs(dp_roi) > 1
--     dp_roi > 0
-- GROUP BY
    
ORDER BY
    dp_roi

    /*
    
    SELECT * FROM tb_txsClosedPNL LIMIT 2
    */