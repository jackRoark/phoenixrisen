-- Select rows from a Table or View '[TableOrViewName]' in schema '[dbo]'
SELECT 
    -- DISTINCT substring(tb_628.strat from '''(.*)'','    )
    -- substring(strat from ' ''(.+)USDT') as coin,
    substring(strat from '''(.*)'','    ) as st,
    MAX(pnl_5+pnl_4+pnl_2+pnl_1+pnl_0) as strat_king ,
    COUNT(substring(strat from '''(.*)'','    )), 
    MAX(pnl_5+pnl_4+pnl_2+pnl_1+pnl_0) / COUNT(substring(strat from '''(.*)'','    )) aver
FROM 
    tb_temp_5_1_501_maxlast_wins         
-- WHERE
--     strat LIKE '%quad_short_rrrr%'
GROUP BY
    substring(strat from '''(.*)'','    ) 
ORDER BY
    -- strat_king
    aver DESC
    -- tb_temp_6_1_804_maxlast_wins        tb_628
    -- tb_temp_7_1_804_maxlast_wins        tb_628
    -- tb_temp_8_1_804_maxlast_wins        tb_628

    -- tb_temp_5_1_814_maxlast_wins        tb_628
    -- tb_temp_6_1_814_maxlast_wins        tb_628
    -- tb_temp_7_1_814_maxlast_wins        tb_628
    -- tb_temp_5_1_814_maxlast_wins        tb_628

    -- tb_temp_6_1_628_maxlast_wins --(1114 row(s) affected)
    -- tb_temp_6_1_511_maxlast_wins --(698 row(s) affected)
    -- tb_temp_6_1_501_maxlast_wins --(698 row(s) affected)
    -- tb_temp_6_1_705_maxlast_wins --(239 row(s) affected)
    -- tb_temp_6_1_715_maxlast_wins --(239 row(s) affected)
    -- tb_temp_8_1_824_maxlast_wins --(xxxxxx row(s) affected)
    -- tb_temp_6_1_814_maxlast_wins --
    
    -- tb_temp_7_1_511_maxlast_wins --(320 row(s) affected)
    -- tb_temp_7_1_610_maxlast_wins --(718 row(s) affected)
    -- tb_temp_7_1_705_maxlast_wins --(239 row(s) affected)
    -- tb_temp_7_1_715_maxlast_wins --(674  row(s) affected)
    -- tb_temp_7_1_804_maxlast_wins --(xxxxxxxxx  row(s) affected)
    -- tb_temp_7_1_814_maxlast_wins --/

    -- tb_temp_8_1_511_maxlast_wins --
    -- tb_temp_8_1_610_maxlast_wins --
    -- tb_temp_8_1_705_maxlast_wins --(cccc row(s) affected)
    -- tb_temp_8_1_725_maxlast_wins         tb_628
    -- tb_temp_8_1_804_maxlast_wins --(cccc row(s) affected)
    -- tb_temp_8_1_814_maxlast_wins --

    -- tb_temp_9_1_511_maxlast_wins --(88 row(s) affected)
    -- tb_temp_9_1_705_maxlast_wins --(239 row(s) affected)

-- ORDER BY substring(strat from ' ''(.+)USDT') --or simply use "coin" since it's in there
-- ORDER BY coin 

-- tb_temp_11_1_628_maxlast_wins
-- tb_temp_12_1_628_maxlast_wins
-- tb_temp_4_1_628_maxlast_wins
-- tb_temp_5_1_628_maxlast_wins
-- tb_temp_6_1_628_maxlast_wins
-- tb_temp_7_1_628_maxlast_wins


--  ALTER TABLE  tb_temp_10_1_628_maxlast_either_wins
--  RENAME TO    tb_temp_10_1_628_maxlast_wins;
--  ALTER TABLE  tb_temp_9_1_628_maxlast_either_wins
--  RENAME TO     tb_temp_9_1_628_maxlast_wins;
--  ALTER TABLE tb_temp_8_1_628_maxlast_either_wins
--  RENAME TO    tb_temp_8_1_628_maxlast_wins;
