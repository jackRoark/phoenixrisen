CREATE TABLE --DROP TABLE
tb_aotp_all_v2 (
    id serial PRIMARY KEY,
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar, 
    vc_sub_account VARCHAR DEFAULT 'noneyet',
    b_positionIsOpen BOOLEAN DEFAULT FALSE
);
INSERT INTO tb_aotp_all_v2 (
    -- id,
    coin,
    stratToUse,
    TP,
    SL)
SELECT 
    -- DEFAULT,
    substring(tb_628.strat from ' ''(.+)USDT')  AS coin,
    tbaps."sn_stratToUse"                AS stratToUse,
    tbaps."sn_atrMultiplierTP"           AS TP,
    tbaps."sn_atrMultiplierSL"           AS SL
FROM
    tb_temp_7_1_610_maxlast_wins        tb_628
LEFT JOIN
    tb_aps_230411_23610_usdt tbaps
ON --match the 4 parts of the strat
    substring(tb_628.strat from ''',\s([0-9])')  = tbaps."sn_atrMultiplierTP"::text
AND
    substring(tb_628.strat from '([0-9]), ''')   = tbaps."sn_atrMultiplierSL"::text
AND
    substring(tb_628.strat from '''(.*)'','    ) = tbaps."sn_stratToUse"
AND
    substring(tb_628.strat from ' ''(.+USDT)')   = tbaps."vc_symbol" --85-11, 117-11 =74/106
WHERE
    1=1 
    AND  tbaps."sn_atrMultiplierTP" >= 3 
    AND  tbaps."sn_atrMultiplierSL" <= 6
    AND "Total Trades" >= 15 
ORDER BY
    coin;

-- from SO 6256610----------------------------------
WITH subquery AS (
    SELECT address_id, customer, address, partn
    FROM  /* big hairy SQL */ ...
)
UPDATE dummy
SET customer = subquery.customer,
    address  = subquery.address,
    partn    = subquery.partn
FROM subquery
WHERE dummy.address_id = subquery.address_id;
---------------------------------------------------

-- WITH tbb AS (
--     SELECT 
--         DISTINCT ON (coin)
--         id
--     FROM
--         tb_aotp_all_v2
--     WHERE
--         vc_sub_account = 'noneyet'
--     ORDER BY
--         coin
-- )
UPDATE
    tb_aotp_all_v2
SET
    vc_sub_account = 'eins'
WHERE
    id IN (
        
    SELECT 
        DISTINCT ON (coin)
        id
    FROM
        tb_aotp_all_v2
    WHERE
        vc_sub_account = 'noneyet'
    ORDER BY
        coin
    )
    















INSERT INTO tb_aotp_eins (
    fid,
    coin,
    stratToUse,
    TP,
    SL)

UPDATE tb_aotp_all

SELECT 
    DISTINCT ON (coin)
    id,
    coin,
    stratToUse,
    TP,
    SL
FROM
    tb_aotp_all
-- GROUP BY
--     coin
ORDER BY
    coin;