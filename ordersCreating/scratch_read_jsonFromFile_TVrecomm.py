import json

with open('D:\\_\\gitRepos\\phoenixRisen\\jsonReturned\\thisSellResponse.json') as f:
    jsonFileData = f.read()

json_phemex = json.loads(jsonFileData)

jsonString = json.dumps(json_phemex, indent=4)
print(jsonString)


execStatus = json_phemex['info']['execStatus']
ordStatus  = json_phemex['info']['ordStatus']



print(
    f'execStatus:{execStatus}\n'\
    f'B:{ordStatus}\n'\
    # f'S:{summary_sell}\n'\
#     f'N:{summary_neutral}\n'\
#     f'\n'\
#     f'osc:{oscillators_recomm}\n'\
#     f'B:{oscillators_buy}\n'\
#     f'S:{oscillators_sell}\n'\
#     f'N:{oscillators_neutral}\n'\
#     f'\n'\
#     f'ma:{moving_averages_recomm}\n'\
#     f'B:{moving_averages_buy}\n'\
#     f'S:{moving_averages_sell}\n'\
#     f'N:{moving_averages_neutral}\n'\
#     f'\n'\
#     f'\n'\
    )


# print(
#     f'sum:{summary_recomm}(B:{summary_buy},S:{summary_sell},N:{summary_neutral})\n'\
#     f'\n'\
#     f'osc:{oscillators_recomm}(B:{oscillators_buy},S:{oscillators_sell},N:{oscillators_neutral})\n'\
#     f'\n'\
#     f'ma:{moving_averages_recomm}(B:{moving_averages_buy},S:{moving_averages_sell},N:{moving_averages_neutral})\n'\
#     f'\n'\
#     f'\n'\
#     )