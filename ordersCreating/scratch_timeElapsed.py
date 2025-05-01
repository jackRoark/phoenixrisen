import time
t=time.perf_counter()
# print(f"Start: {t}")
time.sleep(2)
print(f"""
Start: {t}
End: {time.perf_counter()}
Took: {time.perf_counter() - t}""")
