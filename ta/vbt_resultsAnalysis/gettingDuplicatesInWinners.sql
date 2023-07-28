SELECT DISTINCT strat--* 
FROM tb_temp_8_1_628_maxlast;

SELECT  * 
FROM tb_temp_6_1_628_maxlast
-- WHERE strat = '(''quad_long_gggg'', 2, 5, ''MANAUSDT'')'
;

SELECT strat, COUNT(strat) as numocc
from tb_temp_6_1_628_maxlast
GROUP BY strat
HAVING ( COUNT(strat) > 0 ) 
ORDER BY numocc DESC;

SELECT coin, COUNT(coin) as numocc
from tb_temp_8_1_628_maxlast
GROUP BY coin
HAVING ( COUNT(coin) > 0 ) 
ORDER BY numocc DESC