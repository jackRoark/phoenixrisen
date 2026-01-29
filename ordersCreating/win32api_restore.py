# https://chat.deepseek.com/share/0yn00e7685gbwr95n1
# use 
# win32api.py to get current handles for "longList", "Phemex"  
# and 
# win32api_restore.py reposiiton
import win32gui
import win32process
# def restore_windows_all(saved_windows_list):
#     """Restore all windows from a list of dicts"""
#     results = []
#     for window_data in saved_windows_list:
#         success = restore_window_minimal(window_data)
#         results.append({
#             'pid': window_data['pid'],
#             'success': success
#         })
#     return results

# # Usage
# saved_list = [
#     {"pid": 12080, "rect": [-1680, -1080, 3840, 1200]},
#     {"pid": 9876, "rect": [0, 0, 1920, 1080]}
# ]

# restore_windows_all(saved_list)


#     {
#         "handle": 1903358,
#         "pid": 33992,
#         "class": "Chrome_WidgetWin_1",
#         "title": "\u25b2 1.831 - LIT/USDT | Real-Time Chart & Trading Tools | Phemex Futures Trading - Personal - Microsoft\u200b Edge",
#         "rect": [
#             -24,
#             1,
#             3846,
#             1167
#         ]
#     }


# Direct version without dict
def restore_window_direct(hwnd, rect):
    """Restore specific window by handle and rectangle"""
    if win32gui.IsWindow(hwnd):
        left, top, right, bottom = rect
        win32gui.MoveWindow(hwnd, left, top, right-left, bottom-top, True)
        return True
    return False

# hwnd: int (window handle is an integer)
# rect: list of 4 integers [left, top, right, bottom]
# rect is [left, top, right, bottom] 


hwnd = 1903358               # phemex (admin web console phemex.com/futures)
rect = [-28, -11, 3846, 1167]  # phemex (admin web console phemex.com/futures)
restore_window_direct(hwnd, rect)             

hwnd = 4527248                  # longList (tv layout)
rect = [-1687, -15, 3021, 1048] # longList (tv layout)
restore_window_direct(hwnd, rect)
