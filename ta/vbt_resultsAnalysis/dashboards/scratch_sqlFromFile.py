
f = open("ta/ohlcv/groupDate.pgsql")
psSql_selectStartDate = f.read()
f.close()
sql_getStartDate0 = psSql_selectStartDate
cursor.execute(sql_getStartDate0)
dt_startDate0  = cursor.fetchone()[0]
str_startDate0 = str(dt_startDate0)                                   


or exec()?