
print(__file__)

from c import *
# import c

print('d content')


def f_d():
    print('d func')
# print(f_c())

global d_var
d_var = 'd_var'


print(a_var)
# print(b_var)
# print(c_var)
# print(d_var)