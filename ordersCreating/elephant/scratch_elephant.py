
#region: psycopg2 constants-----------------------------------------------------
import psycopg2

# postgres://qzpsahis:88TuZB52nnpNkLF-AZ6dGrmmWJkzBCGk@batyr.db.elephantsql.com/qzpsahis

connection = psycopg2.connect(
    user     = 'qzpsahis',
    password = '88TuZB52nnpNkLF-AZ6dGrmmWJkzBCGk',
    host     = 'batyr.db.elephantsql.com',
    port     = '5432',
    database = 'qzpsahis'
)
# connection.commit()
cursor = connection.cursor()
f = open("D:\_\gitRepos\phoenixRisen\ordersCreating\elephant\sqlFile__DROP_TABLE_tb_aotp_all.pgsql")
pgsql_sqlFromFile = f.read()
f.close()

cursor.execute(pgsql_sqlFromFile)
# records = cursor.fetchall() 
# recordsm  = cursor.fetchmany()
# records0  = cursor.fetchone()
# print(records[0][0])
# print(records)
# cursor.close()
# connection.close()
print(cursor.rowcount)