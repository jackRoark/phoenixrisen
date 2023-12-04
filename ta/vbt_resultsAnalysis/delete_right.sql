-- Select rows from a Table or View '[TableOrViewName]' in schema '[dbo]'
-- SELECT * FROM tb_temp_6_1_529_maxlast_wins
-- ORDER BY substring(strat from ' ''(.+)USDT') 

SELECT * FROM tb_temp_8_1_923_maxlast_wins LIMIT 1000;
SELECT * FROM tb_temp_5_1_923_maxlast_wins LIMIT 1000;
SELECT * FROM tb_temp_6_1_923_maxlast_wins LIMIT 1000;

SELECT * FROM tb_ta_230913_231003_usdt_right LIMIT 1000;

SELECT * FROM tb_aps_230804_230923_aroon LIMIT 7;
SELECT * FROM tb_ta_230804_230923_aroon  LIMIT 7;


SELECT COUNT(DISTINCT vc_symbol)                              FROM  tb_aps_230804_230923_aroon;
SELECT COUNT(DISTINCT substring("Column" from ' ''(.+USDT)')) FROM  tb_ta_230804_230923_aroon ;

SELECT COUNT(*) FROM  tb_aps_230804_230923_aroon;
 SELECT COUNT(*) FROM tb_ta_230804_230923_aroon ;
SELECT COUNT(*) FROM  tb_aps_230715_230903_aroon;
SELECT COUNT(*) FROM  tb_aps_230725_230913_aroon;
SELECT COUNT(*) FROM  tb_aps_230804_230923_aroon;
SELECT COUNT(*) FROM  tb_aps_230814_231003_aroon;
SELECT COUNT(*) FROM  tb_ta_230715_230903_aroon;
SELECT COUNT(*) FROM  tb_ta_230725_230913_aroon;
SELECT COUNT(*) FROM  tb_ta_230804_230923_aroon;
SELECT COUNT(*) FROM  tb_ta_230814_231003_aroon;


SELECT DISTINCT vc_symbol                           FROM  tb_aps_230804_230923_aroon;
SELECT DISTINCT substring("Column" from ' ''(.+USDT)') FROM  tb_ta_230804_230923_aroon ;

SELECT DISTINCT t0903.vc_symbol
FROM  
    tb_aps_230715_230903_aroon t0903
 
-- INNER JOIN
--     tb_aps_230804_2d30923_aroon t0923
-- ON
--     t0903.vc_symbol = t0923.vc_symbol --174
-- INNER JOIN
--     tb_aps_230814_231003_aroon t1003
-- ON
--     t0923.vc_symbol = t1003.vc_symbol --173
-- INNER JOIN
--     tb_aps_230824_231013_aroon t1013
-- ON
--     t1003.vc_symbol = t1013.vc_symbol --173, 16 secs
-- INNER JOIN
--     tb_aps_230903_231023_aroon t1023
-- ON
--     t1013.vc_symbol = t1023.vc_symbol
INNER JOIN
    tb_aps_230913_231102_aroon t1102
ON
    t0903.vc_symbol = t1102.vc_symbol