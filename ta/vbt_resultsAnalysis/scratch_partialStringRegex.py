
# --     substring(strat from ' ''(.+)USDT'), pnl0 DESC
strat = "('trio_short_rrr', 2, 5, 'ACHUSDT')"
import re

tp = re.findall('\',\s([0-9])', strat)[0]
print(tp)

sl = re.findall('([0-9]),\s\'', strat)[0]
print(sl)

strat_to_use = re.findall('')

see also D:\_\gitRepos\phoenixRisen\ta\vbt_resultsAnalysis\scratch_regex.pgsql
https://note.nkmk.me/en/python-str-extract/#extract-part-of-the-pattern-with-parentheses