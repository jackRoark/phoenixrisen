dict_asdf = {'quad_long_gggg__sumPnl': 13.608646525579402, 'quad_long_rggg__sumPnl': 1.0483447205101442, 'quad_short_grrr_sumPnl': 5.278369266437679, 'quad_short_rrrr_sumPnl': 63.41630856080833, 'trio_long_ggg___sumPnl': 31.31278719796603, 'trio_long_rgg___sumPnl': 21.848916074845263, 'trio_short_grr__sumPnl': 51.530174326652016, 'trio_short_rrr__sumPnl': 126.08813695026257, 'quad_long_gggg__numOcc': 88, 'quad_long_rggg__numOcc': 1, 'quad_short_grrr_numOcc': 14, 'quad_short_rrrr_numOcc': 113, 'trio_long_ggg___numOcc': 128, 'trio_long_rgg___numOcc': 104, 'trio_short_grr__numOcc': 104, 'trio_short_rrr__numOcc': 122, 'quad_long_gggg__each': 0.15464371051794776, 'quad_long_rggg__each': 1.0483447205101442, 'quad_short_grrr_each': 0.3770263761741199, 'quad_short_rrrr_each': 0.5612062704496312, 'trio_long_ggg___each': 0.24463114998410962, 'trio_long_rgg___each': 0.21008573148889675, 'trio_short_grr__each': 0.49548244544857706, 'trio_short_rrr__each': 1.0335093192644473
}

for key, value in dict_asdf.items():
    if key[-6:] == 'sumPnl' or key[-4:] == 'each': # and value > 50
        print(f''' 
              key::{key} value:::{value:.2f}
             {"%.2f" %  value}             
            ''')
        key:  {"%.2f" %  value} # didn't work like below bottom one-liner
        dict_asdf[key] = "%.2f" %  value


for key, value in dict_asdf.items():
    if key[-6:] == 'sumPnl' or key[-4:] == 'each': # and value > 50
        dict_asdf[key] = "%.2f" %  value #turns it into a string
        dict_asdf[key] = round(value, 2)

for strat, value in dict_asdf.items():
    print(strat, value)

my_dictionary = {k: round(v, 2) for k, v in dict_asdf.items()}
print(my_dictionary)

my_dictionary = {key:  {"%.2f" %  value} for key, value in dict_asdf.items()}
print(my_dictionary)