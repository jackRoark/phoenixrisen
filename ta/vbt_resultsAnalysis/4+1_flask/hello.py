from flask import Flask
app = Flask(__name__)


@app.route('/index2')
def hello_world():
    return 'hello.py'

@app.route('/')
def index():
    return "index_hello"

@app.route('/index')
def index2():
    return "index2_hello"

@app.route('/<window_name>')
def get_asfd_from_window_name(window_name):
    return window_name + "asdf"


app.run(debug=True, port=5002)

# {% if dict_quadTrioPnl['quad_long_rggg__sumPnl'] > 50 %}
#     <span class="positive">{{dict_quadTrioPnl['quad_long_rggg__sumPnl']}}</span>
# {% else %}
#     {{dict_quadTrioPnl['quad_long_rggg__sumPnl']}}
# {% endif %}

