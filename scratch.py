import redis

def test_redis():
    try:
        r = redis.Redis(host='localhost', port=6379, db=0)
        # Test writing a value
        r.set('test_key', 'hello redis')
        # Test reading the value back
        value = r.get('test_key')
        if value:
            print(f"Redis connection successful, got value: {value.decode()}")
        else:
            print("Redis connection successful, but no value retrieved")
    except Exception as e:
        print(f"Error connecting to Redis: {e}")

if __name__ == "__main__":
    test_redis()
