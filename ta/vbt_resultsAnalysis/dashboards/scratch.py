import numpy as np
import pandas as pd

# Here is a simple example... hope it helps:

import random
df = pd.DataFrame([random.randint(1,1000) for i in range(0,100)], columns=['sec'])
print(df.shape)
df['bin']=pd.cut(df['sec'], bins = 30).astype(str)
df2 = df.groupby('bin').bin.count()
# Fixed to show distribution of bin
print(df2.shape)
df2.plot(kind='bar')