from flask import Flask, render_template
app = Flask(__name__)
import fns_n_1_project as fns

def fn_getWinLoss(windowName):    
    exec(source)
    user = {'username': 'Miguel'}
    return user


@app.route('/<windowName>')
@app.route('/<windowName>/')
@app.route('/<windowName>/<n_1>')
def fn_displayTemplate_winLossSum(windowName, n_1=7):

    tableNames4 = fns.fn_get4tableNames(windowName, n_1)
    # vars = {
    #     'tb_ta'       : tableNames4.tb_ta,
    #     'tb_aps'      : tableNames4.tb_aps,
    #     'tb_ta_right' : tableNames4.tb_ta_right,
    #     'tb_temp'     : tableNames4.tb_temp
    # }
    return render_template('W_L.html', vars=tableNames4)

@app.route('/quad/<windowName>/<n_1>')
def fn_displayTemplate_quadTrioPnl(windowName, n_1=7):
    dict_quadTrioPnl = fns.fn_quad_trio_pnl(windowName, n_1)
    # first confirm fns work out of here, then come back and do this one
    return render_template('quad_trio_pnl.html', dict_quadTrioPnl=dict_quadTrioPnl)

app.run(debug=True, port=5001)
