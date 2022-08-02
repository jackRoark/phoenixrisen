import datetime
coins = ['ada', 'bin', 'chz', 'dodo']
str_startDate = '1/1/22'
str_endDate   = '2/1/22'
# from string parse time
dt_startDate = datetime.datetime.strptime(str_startDate, "%m/%d/%y")
dt_endDate   = datetime.datetime.strptime(str_endDate, "%m/%d/%y")

for coin in coins:
    print(coin)

    # dateadd
    dt_nextDate = dt_startDate + datetime.timedelta(days=250)
    # from dt get string
    str_nextDate = datetime.datetime.strftime(dt_nextDate, "%y/%m/%d")

    print(f'')

    while startDate < date_1:

        print()
        # startDate = startDate + date

        date_1 = datetime.datetime.strptime(startDate, "%m/%d/%y")

        startDate = date_1 + datetime.timedelta(days=10)
        print(startDate)sdds