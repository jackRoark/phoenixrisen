-- this is step 8 of onenote:upsert closedPNL
-----------------------------------------------
-- don't forget the sub-acct suffix!
-----------------------------------------------
INSERT INTO tb_txsClosedPNL_eins (
-- insert here..............^^^^^^^^^^
    ts_opened ,    
    ts_closed     ,
    vc_symbol     ,
    dp_priceOpen  ,
    dp_priceClose ,
    in_totalSize  ,
    dp_pnlClosed  ,
    dp_feeTrading ,
    dp_feeFunding ,
    dp_pnlRealised,
    dp_ROI        
)SELECT
        ts_opened     ,
        ts_closed     ,
        REPLACE(vc_symbol, ' USD-Margin', ''),
        dp_priceOpen  ,
        dp_priceClose ,
        CAST(REPLACE(in_totalSize, ' Cont', '') as int),-- <--- this now includes text. ie: '29 Cont'
        CAST(REPLACE(dp_pnlClosed,   'USD', '') as double precision),
        CAST(REPLACE(dp_feeTrading,  'USD', '') as double precision),
        CAST(REPLACE(dp_feeFunding,  'USD', '') as double precision),
        CAST(REPLACE(dp_pnlRealised, 'USD', '') as double precision),
        TRUNC(CAST( REPLACE(dp_ROI, '%', '') as DECIMAL) /100.00, 4) 

    FROM tb_txsClosedPNL_TEMP_eins 
-- insert here................^^^^^^^^^^
    
ON CONFLICT DO NOTHING
;

select * from tb_txsClosedPNL_eins order by ts_closed DESC