import psycopg2

# connection_SQLAlchemy = f'postgresql+psycopg2://{config_ta.DB_USER}:{config_ta.DB_PASS}@{config_ta.DB_HOST}:{config_ta.DB_PORT}/{config_ta.DB_NAME}?options=-csearch_path%3Ddbo,public'
global connection
connection = psycopg2.connect(
    user     = 'postgres',
    password = 'p7432ttP',
    host     = '127.0.0.1',
    port     = '5432',
    database = 'postgres'
)
global cursor
cursor = connection.cursor()
print(f'connection from inc_pypg2:::{connection}')
print(f'cursor from inc_pypg2:::{cursor}')