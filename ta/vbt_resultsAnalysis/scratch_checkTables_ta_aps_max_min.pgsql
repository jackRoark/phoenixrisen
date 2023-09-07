SELECT COUNT (*) FROM  tb_ta_230429_230618_usdt;
SELECT COUNT (*) FROM tb_aps_230429_230618_usdt;
SELECT COUNT (*) FROM  tb_ta_230509_230628_usdt;
SELECT COUNT (*) FROM tb_aps_230509_230628_usdt;
SELECT COUNT (*) FROM  tb_ta_230519_230708_usdt;
SELECT COUNT (*) FROM tb_aps_230519_230708_usdt;


SELECT * FROM  tb_ta_230429_230618_usdt ORDER BY index  LIMIT 5;
SELECT * FROM tb_aps_230429_230618_usdt ORDER BY index  LIMIT 5;
SELECT * FROM  tb_ta_230509_230628_usdt ORDER BY index  LIMIT 5;
SELECT * FROM tb_aps_230509_230628_usdt ORDER BY index  LIMIT 5;
SELECT * FROM  tb_ta_230519_230708_usdt ORDER BY index  LIMIT 5;
SELECT * FROM tb_aps_230519_230708_usdt ORDER BY index  LIMIT 5;

SELECT min("Entry Timestamp"), max("Entry Timestamp") FROM  tb_ta_230201_230309_usdt;
SELECT min("Entry Timestamp"), max("Entry Timestamp") FROM  tb_ta_230429_230618_usdt;
SELECT min("Entry Timestamp"), max("Entry Timestamp") FROM  tb_ta_230509_230628_usdt;
SELECT min("Entry Timestamp"), max("Entry Timestamp") FROM  tb_ta_230519_230708_usdt;
SELECT min("Start"), max("End") FROM  tb_aps_230201_230309_usdt;
SELECT min("Start"), max("End") FROM  tb_aps_230429_230618_usdt;
SELECT min("Start"), max("End") FROM  tb_aps_230509_230628_usdt;
SELECT min("Start"), max("End") FROM  tb_aps_230625_230814_usdt;

see also D:\_\gitRepos\phoenixRisen\ta\vbt_resultsAnalysis\confirm_created_tables_combine.pgsql

set session my.vars.id = 'EXTRACT(EPOCH FROM TIMESTAMP ''2023-07-08 23:55:00.00-00'')';

select current_setting('my.vars.id')::timestamp;

EXTRACT(EPOCH FROM TIMESTAMP '2023-04-29 00:00:00.00-00')
EXTRACT(EPOCH FROM TIMESTAMP '2023-06-18 23:55:00.00-00')

EXTRACT(EPOCH FROM TIMESTAMP '2023-05-09 00:00:00.00-00')
EXTRACT(EPOCH FROM TIMESTAMP '2023-06-28 23:55:00.00-00')

EXTRACT(EPOCH FROM TIMESTAMP '2023-05-19 00:00:00.00-00')
EXTRACT(EPOCH FROM TIMESTAMP '2023-07-08 23:55:00.00-00')


SELECT 
    coin, COUNT(coin) AS NumOccurrences
FROM
    tb_aotp_all_v2    
GROUP BY 
    coin
ORDER BY
    NumOccurrences DESC;
    
SELECT 
    vc_sub_account, COUNT(vc_sub_account) AS NumOccurrences
FROM
    tb_aotp_all_v2    
GROUP BY 
    vc_sub_account
ORDER BY
    NumOccurrences DESC;