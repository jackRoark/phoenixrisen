SELECT COUNT(*) FROM tb_temp_9_1_628_maxlast_either_wins;
SELECT COUNT(*) FROM tb_temp_10_1_716_maxlast_wins;

SELECT  * 
FROM tb_temp_8_1_628_maxlast_either_wins --wins
;
SELECT DISTINCT * 
FROM tb_temp_8_1_628_maxlast_EITHER_losses
;
SELECT strat, COUNT(strat) as numocc
from tb_temp_9_1_628_maxlast_either_wins
GROUP BY strat
HAVING ( COUNT(strat) > 0 ) 
ORDER BY numocc DESC;

SELECT coin, COUNT(coin) as numocc
from tb_temp_9_1_628_maxlast_either_wins
GROUP BY coin
HAVING ( COUNT(coin) > 0 ) 
ORDER BY numocc DESC