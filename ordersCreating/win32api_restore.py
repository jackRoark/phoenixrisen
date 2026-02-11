# ==============================================================================
# https://chat.deepseek.com/share/0yn00e7685gbwr95n1
# use 
# win32api.py to get current handles for "longList", "Phemex"  
# and 
# win32api_restore.py reposiiton
# https://claude.ai/chat/432b5a94-f4c7-4e19-a874-9a118c7a5889
# https://chat.deepseek.com/a/chat/s/9c8adc72-63cf-448f-bfc2-48e62ba65750
# https://copilot.microsoft.com/shares/LUvxR1KrvRE5ey5aB77mm
# ==============================================================================
import win32gui
import win32process
import json
import traceback
import pywintypes

def restore_window_direct(hwnd, rect):
    """Restore specific window by handle and rectangle"""
    if win32gui.IsWindow(hwnd):
        # Restore/unminimize the window first
        win32gui.ShowWindow(hwnd, 9) # win32con.SW_RESTORE = 9
        
        left, top, right, bottom = rect
        win32gui.MoveWindow(hwnd, left, top, right-left, bottom-top, True)
        return True
    return False

windows_to_size_back = [
    (1903358, [-28, -11, 3846, 1167]  , 'phemex admin web console (phemex.com/futures)'),
    (1968642, [-1687, -15, 3021, 1048], 'longList (tv layout)'),
    
    (45421658,[-12, -1080, 956, -723] , 'log_fn_addTPs.txt'),
    (16977322,[-12, -795, 956, -423]  , 'cmd - websocket kline'),
    (2169776 ,[-10, -446, 3408, 558]  , 'python - websocket orders'),
    
    (23401116,[949, -1080, 1909, -438], 'log_raw.txt '),
    ]

results = []
skipped = 0
restored = 0
failed = 0
for handle, rect, title in windows_to_size_back:
    try:
        success = restore_window_direct(handle, rect)
        if success:
            restored += 1
            results.append({"title": title, "success": True, "reason": None})
            print(f"Window {title}: ✓")
        else:
            failed += 1
            results.append({"title": title, "success": False, "reason": "IsWindow returned False"})
            print(f"Window {title}: ✗ (IsWindow returned False)")
    except pywintypes.error as e:
        if e.winerror == 5:  # Access is denied
            skipped += 1
            print(f"⛔ Skipped {title}: Access denied")
            continue
        else:
            failed += 1
            results.append({"title": title, "success": False, "reason": str(e)})
            print(f"⚠️ pywintypes error with {title}: {e}")
            
    except Exception as e:
        failed += 1
        results.append({"title": title, "success": False, "reason": str(e)})
        print(f"⚠️ Unexpected error with {title}: {e}")
        traceback.print_exc()

print("\nSummaryvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvvv")
print(f"Restored: {restored}")
print(f"Skipped (access denied): {skipped}")
print(f"Failed: {failed}")
print(f"Total attempted: {len(results)}")