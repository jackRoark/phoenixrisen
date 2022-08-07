import datetime
coins = ['ada', 'bin', 'chz', 'dodo', 'xmr']



str_startDate0 = '1/1/21 00:00:00'

for coin in coins:

    str_startDate = str_startDate0
    str_endDate   = '1/2/21'
    # from string parse time
    dt_startDate = datetime.datetime.strptime(str_startDate, "%m/%d/%y %H:%M:%S")
    dt_endDate    = datetime.datetime.strptime(str_endDate,   "%m/%d/%y")


    print(coin, '==========================================================')

    while dt_startDate < dt_endDate:

        print(f'{coin}:::::::str_startDate:::{str_startDate}:::::::dt_endDate:::{str_endDate}')

        # dateadd
        dt_startDate = dt_startDate + datetime.timedelta(minutes=15)
        # from dt get string
        str_startDate = datetime.datetime.strftime(dt_startDate, "%m/%d/%y %H:%M:%S")
