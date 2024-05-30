# works with: 
# D:\_\gitRepos\phoenixRisen>d:/_/gitRepos/phoenixRisen/ta/venv_vectorbt/Scripts/python.exe d:/_/gitRepos/phoenixRisen/ordersCreating/gcf_eins/main_test4+1.py


# tv_strat        =       jsonFromTV.get("thisTimeBarClose")
tv_strat        =       'quad_short_rrrr'
# coin = tv_ticker.replace("USDT.P", "")
coin = 'SSV'

thisCoin  = coin
thisStrat = tv_strat

# remember the path is relative to where you're calling this script from in the terminal
# exec(open('ordersCreating\gcf_aotp_test\inc_tp_sl_subAcct.py').read())
exec(open("D:\_\gitRepos\phoenixRisen\ordersCreating\gcf_aotp_test\inc_tp_sl_subAcct.py").read())
thisTP           = records_tp_sl_subAcct[0][0]
thisSL           = records_tp_sl_subAcct[0][1]
thisSubAcct      = records_tp_sl_subAcct[0][2]

print(f'thisTP     :::{thisTP     }')
print(f'thisSL     :::{thisSL     }')
print(f'thisSubAcct:::{thisSubAcct}')


coinStratIsAvail = thisTP == thisSL == thisSubAcct
print(type(coinStratIsAvail))
print(coinStratIsAvail)
print(__file__)
import os
cwd = os.getcwd()
print(cwd)

def open_file_with_getcwd(file_name):
   script_dir = os.path.dirname(os.path.abspath(__file__))
   cwd = os.getcwd()