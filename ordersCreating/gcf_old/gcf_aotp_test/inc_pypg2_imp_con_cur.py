import psycopg2

# postgres://qzpsahis:88TuZB52nnpNkLF-AZ6dGrmmWJkzBCGk@batyr.db.elephantsql.com/qzpsahis
global connection
connection = psycopg2.connect(
    user     = 'qzpsahis',
    password = '88TuZB52nnpNkLF-AZ6dGrmmWJkzBCGk',
    host     = 'batyr.db.elephantsql.com',
    port     = '5432',
    database = 'qzpsahis'
)
global cursor
cursor = connection.cursor()
aVarFromInc = 'asdf'