import time

from pathlib import Path
import sys
sys.path.append(str(Path(__file__).resolve().parents[2] / 'commonToAll'))
from myFunctions import * 
thisFolderPath = str(Path(__file__).resolve().parents[0]) 
thisFilePath   = thisFolderPath + '\\' + 'log_26.txt'

while 1 == 1:
    now_utc_iso =  fn_epochIso('now_iso')
    print("checked", now_utc_iso)
    # time.sleep(60*11)
    entry = 7432
    mark = 7411
    blurb = f'\ndeleted because entry was {entry} and mark was {mark} and age was {now_utc_iso}'
    with open(thisFilePath, 'a') as f_log26:
        f_log26.write(blurb)
    time.sleep(4)