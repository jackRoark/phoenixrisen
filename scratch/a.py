

print(__file__)
global d_var

a_var = 'a_var'
from d import *

# print('a content')

def f_a():
    print('a func')

print(c_var)
# print(f_b())
print(f_c())
from c import *
# print(f_d())

# global a_var

# print(a_var)
# print(b_var)
# print(c_var)
# print(d_var)