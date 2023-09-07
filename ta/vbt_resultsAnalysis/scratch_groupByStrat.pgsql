
SELECT 
          substring(strat from '''(.*)'',' ), 
    
    COUNT(substring(strat from '''(.*)'',' )) AS numOcc
FROM
    -- left wins```````````````````````````````````````````````EINS``````````***
    -- tb_temp_5_1_804_maxlast_wins        
    -- tb_temp_6_1_804_maxlast_wins        tb_628
    -- tb_temp_7_1_804_maxlast_wins        tb_628
    -- tb_temp_8_1_804_maxlast_wins        tb_628

    tb_temp_5_1_814_maxlast_wins        tb_628
    -- tb_temp_6_1_814_maxlast_wins        tb_628
    -- tb_temp_7_1_814_maxlast_wins        tb_628 
    -- tb_temp_8_1_814_maxlast_wins        tb_628   
GROUP BY
    substring(strat from '''(.*)'',' )
ORDER BY
    -- substring(strat from '''(.*)'',' )
    numOcc DESC