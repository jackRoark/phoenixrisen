
print(__file__)

from d import *
from c import *

print('a content')

def f_a():
    print('a func')
print(f_a())
print(f_b())
print(f_c())
print(f_d())

global a_var
a_var = 'a_var'

print(a_var)
print(b_var)
print(c_var)
print(d_var)