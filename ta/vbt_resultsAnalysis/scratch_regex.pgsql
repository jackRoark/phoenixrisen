SELECT strat, substring(strat from ' ''(.+USDT)') 
-- index,"sn_stratToUse","sn_atrMultiplierTP","sn_atrMultiplierSL",vc_symbol,"Start","End"--,Period,Start Value Value--,Total Return [%],Benchmark Return [%],Max Gross Exposure [%],Total Fees Paid,Max Drawdown [%],Max Drawdown Duration,Total Trades,Total Closed Trades,Total Open Trades,Open Trade PnL,Win Rate [%],Best Trade [%],Worst Trade [%],Avg Winning Trade [%],Avg Losing Trade [%],Avg Winning Trade Duration,Avg Losing Trade Duration,Profit Factor,Expectancy,Sharpe Ratio,Calmar Ratio,Omega Ratio,Sortino Ratio
-- FROM tb_temp_6_1_628_maxlast
FROM tb_temp_7_1_716
-- FROM tb_aps_230509_230628_usdt
LIMIT 10

-- ORDER BY 
--     substring(strat from ' ''(.+)USDT'), pnl0 DESC

-- tp = re.findall('\',\s([0-9])', strat)[0]
-- print(tp)

-- sl = re.findall('([0-9]),\s\'', strat)[0]
-- print(sl)

-- strat_to_use = re.findall('')


SELECT 
    DISTINCT strat, 
    substring(strat from ''',\s([0-9])') AS tp, 
    substring(strat from '([0-9]), ''') AS sl,
    substring(strat from '''(.*)'','    ) AS strat_to_use
FROM
    tb_temp_6_1_628_maxlast
LIMIT 10

see also D:\_\gitRepos\phoenixRisen\ta\vbt_resultsAnalysis\scratch_partialStringRegex.py
https://www.postgresql.org/docs/15/functions-matching.html#FUNCTIONS-POSIX-REGEXP