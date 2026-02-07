# https://chat.deepseek.com/share/0yn00e7685gbwr95n1
# use 
# win32api.py to get current handles for "longList", "Phemex"  
# and 
# win32api_restore.py reposiiton
import win32gui
import win32process
from tabulate import tabulate
import json

def save_windows():
    windows = []
    def enum_handler(hwnd, ctx):
        if win32gui.IsWindowVisible(hwnd):
            _, pid = win32process.GetWindowThreadProcessId(hwnd)
            title = win32gui.GetWindowText(hwnd)
            class_name = win32gui.GetClassName(hwnd)
            rect = win32gui.GetWindowRect(hwnd)
            if any(x in title for x in ("python - ", "cmd - ", "log_")):
                windows.append({
                    'handle': hwnd,
                    'pid': pid,
                    'class': class_name,
                    'title': title,
                    'rect': rect
                })
    win32gui.EnumWindows(enum_handler, None)
    return windows

# Save to JSON for later restoration


list_windows = save_windows()

# print(save_windows())
print(json.dumps(list_windows, indent=4))


    # {
    #     "handle": 65966,
    #     "pid": 12080,
    #     "rect": [
    #         -1680,
    #         -1080,
    #         3840,
    #         1200
    #     ]
    # }

# just adds col with count    
for i, row in enumerate(list_windows): row["#"] = i

print(tabulate(list_windows, headers="keys"))
quit()

# import pandas as pd
# df = pd.DataFrame(list_windows)
# print(df.to_string(index=False))

def save_better():
    import win32gui
    import win32process
    import psutil  # pip install psutil
    
    hwnd = 12345  # Example
    _, pid = win32process.GetWindowThreadProcessId(hwnd)
    title = win32gui.GetWindowText(hwnd)
    class_name = win32gui.GetClassName(hwnd)
    
    # Get executable path (more stable than just PID)
    try:
        process = psutil.Process(pid)
        exe_path = process.exe()
        cmdline = process.cmdline()
    except:
        exe_path = ""
        cmdline = []
    
    return {
        "pid": pid,
        "title": title,
        "class": class_name,
        "exe": exe_path,
        "rect": win32gui.GetWindowRect(hwnd)
    }