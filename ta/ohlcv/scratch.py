# list_ttEs = [0,0]
# print(len(list_ttEs))
# print(list_ttEs[0])
# if list_ttEs[0] == 0 and list_ttEs[1] == 0:
#     print('both are 0')
# else:
#     print('no')

ttE = [0,0]
if ttE == 0 or len(ttE) == 0:        
    str_tt_E = '--tt is any or see tt_GTE'
elif isinstance(ttE, int):
    str_tt_E = f'AND "Total Trades" = {ttE}'
elif isinstance(ttE, list):
    str_tt_E = ''
    for i, tt in enumerate(ttE):
        if i != 0:
            str_tt_E = str_tt_E + 'OR'
        str_tt_E = str_tt_E + f' "Total Trades" = {tt} '
        # print(str_tt_E)
    str_tt_E = f'AND ({str_tt_E})'    
print(str_tt_E)
