select  
    tb_temp.strat,
    tb_temp.coin,
    tb_temp.pnl_0 max_pnl,
    tb_max.max_pnl0
from 
    public.tb_temp2 tb_temp
INNER JOIN(
    SELECT 
        coin,
        MAX(pnl_0) AS max_pnl0
    FROM
        tb_temp2
    GROUP BY
        coin
    -- ORDER BY 
    --     coin
) AS tb_max
ON
    tb_temp.pnl_0 = tb_max.max_pnl0
ORDER BY 
    tb_temp.coin
LIMIT 1000