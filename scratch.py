import numpy as np
worth = np.array([.01, .05, .10, .25])

values = [worth*i for i in range(1,4)]
for i in range(1,5,2):
    print(i)
# print(range(1,6))
# print(len(values))
print(np.arange(3))

import pandas as pd
coins = ['penny', 'nickle', 'dime', 'quarter']
worth = [0.01, 0.05, 0.10, 0.25]
df = pd.DataFrame(worth, columns=['1x'], index=coins)
print(df)
df['2x'] = df['1x'] * 2 
df['3x'] = df['1x'] * 3 
print(df)
df['4x'] = df['1x'] * 4 
df['5x'] = df['1x'] * 5 
from matplotlib import ticker
import matplotlib.pyplot as plt

df.plot()

plt.ylabel('Monetary Value')
plt.gca().yaxis.set_major_formatter(ticker.FormatStrFormatter('$%.2f'))
plt.gca().xaxis.set_tick_params(rotation=0)
# plt.show()
print(df)