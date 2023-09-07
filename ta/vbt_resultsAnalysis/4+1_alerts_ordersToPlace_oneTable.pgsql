CREATE TABLE --DROP TABLE
tb_aotp_all_v2 (
    id serial PRIMARY KEY,
    coin varchar,
    stratToUse varchar,
    TP varchar,
    SL varchar, 
    vc_sub_account VARCHAR DEFAULT 'noneyet',
    b_positionisopen BOOLEAN DEFAULT FALSE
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
    tb_temp_7_1_725_maxlast_wins        tb_628
LEFT JOIN
    tb_aps_230605_230725_usdt tbaps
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
    -- AND "Total Trades" >= 15 
ORDER BY
    coin;
--==============================================================================eins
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
    );
--==============================================================================zwei
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'zwei' WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin); 
--==============================================================================drei
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'drei'     WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'fier'     WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'five'     WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'sechs'    WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'sieben'   WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'acht'     WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'neun'     WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'zhen'     WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'elf'      WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'twelve'   WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'dreizhen' WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'fierzhen' WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'fifteen'  WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'sechzehn' WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'siebzhen' WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'achtzen'  WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'neunzehn' WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
UPDATE tb_aotp_all_v2 SET vc_sub_account = 'zwanzig'  WHERE id IN (SELECT DISTINCT ON (coin) id FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet' ORDER BY coin);
--=============================================================================review
SELECT COUNT(*) FROM tb_aotp_all_v2 WHERE vc_sub_account = 'noneyet';
SELECT COUNT(*) FROM tb_aotp_all_v2 WHERE vc_sub_account != 'noneyet';

SELECT 
    coin, COUNT(coin) AS NumOccurrences
FROM
    tb_aotp_all_v2    
GROUP BY 
    coin
ORDER BY
    NumOccurrences DESC;

