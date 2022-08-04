from psycopg2.extras import execute_values
conn = psycopg2.connect(database="tsdb", 
                        host="host", 
                        user="tsdbadmin", 
                        password="passwd",
                        port="66666")
columns = ["time", "symbol", "price", "day_volume"]
current_batch = []
MAX_BATCH_SIZE = 100
def _on_event(self, event):
    if event["event"] == "price":
        # data record
        timestamp = datetime.utcfromtimestamp(event["timestamp"])
        data = (timestamp, event["symbol"], event["price"], event.get("day_volume"))

        # add new data record to batch
        current_batch.append(data)
            
        # ingest data if max batch size is reached then reset the batch
        if len(current_batch) == MAX_BATCH_SIZE:
            cursor = conn.cursor()
            sql = f"""
            INSERT INTO {DB_TABLE} ({','.join(columns)}) 
            VALUES %s;"""
            execute_values(cursor, sql, data)
            conn.commit()
            current_batch = []