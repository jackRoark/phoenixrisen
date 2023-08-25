import os
import urllib.parse as up
import psycopg2

up.uses_netloc.append("postgres")
url = up.urlparse(os.environ["postgres://qzpsahis:88TuZB52nnpNkLF-AZ6dGrmmWJkzBCGk@batyr.db.elephantsql.com/qzpsahis"])
print(url.path[1:])
quit()
conn = psycopg2.connect(database=url.path[1:],
user=url.username,
password=url.password,
host=url.hostname,
port=url.port
)

print(conn)

from https://www.elephantsql.com/docs/python.html
didn't get it to work but didn't need it