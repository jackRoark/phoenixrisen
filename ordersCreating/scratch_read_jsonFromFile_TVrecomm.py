import json

with open('D:\\_\\gitRepos\\phoenixRisen\\jsonReturned\\tv_recomm_220610_1227.json') as f:
    jsonFileData = f.read()

json_phemex = json.loads(jsonFileData)

# jsonString = json.dumps(json_phemex, indent=4)
# print(jsonString)


summary_recomm          = json_phemex['tvRecomm']['summary'].get('RECOMMENDATION')
summary_buy             = json_phemex['tvRecomm']['summary'].get('BUY')
summary_sell            = json_phemex['tvRecomm']['summary'].get('SELL')
summary_neutral         = json_phemex['tvRecomm']['summary'].get('NEUTRAL')
    
oscillators_recomm      = json_phemex['tvRecomm']['oscillators'].get('RECOMMENDATION')
oscillators_buy         = json_phemex['tvRecomm']['oscillators'].get('BUY')
oscillators_sell        = json_phemex['tvRecomm']['oscillators'].get('SELL')
oscillators_neutral     = json_phemex['tvRecomm']['oscillators'].get('NEUTRAL')

moving_averages_recomm  = json_phemex['tvRecomm']['moving_averages'].get('RECOMMENDATION')
moving_averages_buy     = json_phemex['tvRecomm']['moving_averages'].get('BUY')
moving_averages_sell    = json_phemex['tvRecomm']['moving_averages'].get('SELL')
moving_averages_neutral = json_phemex['tvRecomm']['moving_averages'].get('NEUTRAL')


# print(
#     f'sum:{summary_recomm}\n'\
#     f'B:{summary_buy}\n'\
#     f'S:{summary_sell}\n'\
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
#     )


print(
    f'sum:{summary_recomm}(B:{summary_buy},S:{summary_sell},N:{summary_neutral})\n'\
    f'\n'\
    f'osc:{oscillators_recomm}(B:{oscillators_buy},S:{oscillators_sell},N:{oscillators_neutral})\n'\
    f'\n'\
    f'ma:{moving_averages_recomm}(B:{moving_averages_buy},S:{moving_averages_sell},N:{moving_averages_neutral})\n'\
    f'\n'\
    f'\n'\
    )