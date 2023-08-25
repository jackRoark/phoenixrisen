-- from strat_9_w,strat_10_w.pgsql.sql
-- =============================================================================first get all
CREATE TABLE --DROP TABLE
tb_aotp_all (
    id serial PRIMARY KEY,
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar
);
INSERT INTO tb_aotp_all (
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
--==============================================================================eins
CREATE TABLE --DROP TABLE
    tb_aotp_eins (
    fid int, -- serial PRIMARY KEY
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar
);
INSERT INTO tb_aotp_eins (
    fid,
    coin,
    stratToUse,
    TP,
    SL)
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
--==============================================================================zwei
CREATE TABLE --DROP TABLE
    tb_aotp_zwei (
    fid int,
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar
);
INSERT INTO tb_aotp_zwei (
    fid,
    coin,
    stratToUse,
    TP,
    SL)
SELECT 
    DISTINCT ON (coin)
    id,
    coin,
    stratToUse,
    TP,
    SL
FROM
    tb_aotp_all
WHERE 
    id NOT IN( SELECT fid FROM tb_aotp_eins )
ORDER BY
    coin;
--==============================================================================drei
CREATE TABLE --DROP TABLE
    tb_aotp_drei (
    fid int,
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar
);
INSERT INTO tb_aotp_drei (
    fid,
    coin,
    stratToUse,
    TP,
    SL)
SELECT 
    DISTINCT ON (coin)
    id,
    coin,
    stratToUse,
    TP,
    SL
FROM
    tb_aotp_all
WHERE 
    id NOT IN( SELECT fid FROM tb_aotp_eins ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_zwei ) 
ORDER BY
    coin;
--==============================================================================fier
CREATE TABLE --DROP TABLE
    tb_aotp_fier (
    fid int,
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar
);
INSERT INTO tb_aotp_fier (
    fid,
    coin,
    stratToUse,
    TP,
    SL)
SELECT 
    DISTINCT ON (coin)
    id,
    coin,
    stratToUse,
    TP,
    SL
FROM
    tb_aotp_all
WHERE 
    id NOT IN( SELECT fid FROM tb_aotp_eins ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_zwei ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_drei )
ORDER BY
    coin;
--==============================================================================five
CREATE TABLE --DROP TABLE
    tb_aotp_five (
    fid int,
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar
);
INSERT INTO tb_aotp_five (
    fid,
    coin,
    stratToUse,
    TP,
    SL)
SELECT 
    DISTINCT ON (coin)
    id,
    coin,
    stratToUse,
    TP,
    SL
FROM
    tb_aotp_all
WHERE 
    id NOT IN( SELECT fid FROM tb_aotp_eins ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_zwei ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_drei ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_fier )
ORDER BY
    coin;
--==============================================================================sechs
CREATE TABLE --DROP TABLE
    tb_aotp_sechs (
    fid int,
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar
);
INSERT INTO tb_aotp_sechs (
    fid,
    coin,
    stratToUse,
    TP,
    SL)
SELECT 
    DISTINCT ON (coin)
    id,
    coin,
    stratToUse,
    TP,
    SL
FROM
    tb_aotp_all
WHERE 
    id NOT IN( SELECT fid FROM tb_aotp_eins ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_zwei ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_drei ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_fier ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_five )
ORDER BY
    coin;
--==============================================================================sieben
SELECT *-- COUNT(*) 
FROM
    tb_aotp_all
WHERE 
    id NOT IN( SELECT fid FROM tb_aotp_eins ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_zwei ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_drei ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_fier ) AND 
    id NOT IN( SELECT fid FROM tb_aotp_five ) 

