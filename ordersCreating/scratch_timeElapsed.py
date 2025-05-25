tags: timer stopwatch how long it takes

import time
t=time.perf_counter()
# print(f"Start: {t}")
time.sleep(2)
print(f"""
Start: {t}
End: {time.perf_counter()}
Took: {time.perf_counter() - t}""")

see also time_block in placeOrderLoop from:
https://chatgpt.com/g/g-cKXjWStaE-python/c/683261de-d62c-8002-8fa8-96efb86e52eb