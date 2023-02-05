SELECT DISTINCT "sn_stratToUse"                     FROM "tb_aps_220531_230203";
SELECT COUNT(*) count_aps, min("Start"), max("End") FROM "tb_aps_220531_230203";
SELECT *                                            FROM "tb_ta_220531_230203_trioOnly" LIMIT 5;
SELECT COUNT(*) count_ta, min("Entry Timestamp"), max("Exit Timestamp")
                                                    FROM "tb_ta_220531_230203_trioOnly"

--  1   
CREATE TABLE tb_aps_220531_230203
    AS TABLE "tb_aps_220531_230203_trioOnly"
    WITH NO DATA;
-- 2
INSERT INTO tb_aps_220531_230203
    SELECT * FROM "tb_aps_220531_230203_trioOnly"
-- 3    
INSERT INTO tb_aps_220531_230203
    SELECT * FROM "tb_aps_220531_230203_quadOnly"