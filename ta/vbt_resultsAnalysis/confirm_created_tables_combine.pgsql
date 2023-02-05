-- see selectTableNames.pgsql
SELECT DISTINCT "sn_stratToUse"                     FROM "tb_aps_220913_230123";
SELECT COUNT(*) count_aps, min("Start"), max("End") FROM "tb_aps_220913_230123";
SELECT *                                            FROM "tb_ta_220913_230123" LIMIT 5;
SELECT COUNT(*) count_ta, min("Entry Timestamp"), max("Exit Timestamp")
                                                    FROM "tb_ta_220913_230123"

/*-- SO 14065408 two tables into one
--  1   
CREATE TABLE tb_ta_220531_230203
    AS TABLE "tb_ta_220531_230203_trioOnly"
    WITH NO DATA;
-- 2
INSERT INTO tb_ta_220531_230203
    SELECT * FROM "tb_ta_220531_230203_trioOnly"
    -- ON CONFLICT DO NOTHING
    ;
-- 3    
INSERT INTO tb_ta_220531_230203
    SELECT * FROM "tb_ta_220531_230203_quadOnly"
    -- ON CONFLICT DO NOTHING
    ;
-- 4
DROP TABLE "tb_ta_220531_230203_trioOnly" ;
DROP TABLE "tb_ta_220531_230203_quadOnly" 
-- 5
repeat for tb_ta_
*/
